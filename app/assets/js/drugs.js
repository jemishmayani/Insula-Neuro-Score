/* =========================================================================
   Insula Neuro Score — Medication reference
   Educational dosing ranges for routine neurosurgical, neurocritical-care and neurology medicines,
   each table and point tied to its source. Not a prescription: no patient-specific dosing.
   Three small tools do unit arithmetic only: steroid equivalence, osmolar load of a solution,
   and the albumin-corrected phenytoin estimate.
   Content: content/drugs.json (built from content_src/drugs.py).
   ========================================================================= */
(function (global) {
  "use strict";
  var UI = global.UI, esc = UI.esc;
  var DATA = null, LOADING = null;

  function load(loadJSON) {
    if (DATA) return Promise.resolve(DATA);
    if (!LOADING) LOADING = loadJSON("content/drugs.json").then(function (d) {
      if (!d || !Array.isArray(d.topics)) throw new Error("Medication reference format is invalid");
      d.byId = {}; d.topics.forEach(function (t) { d.byId[t.id] = t; });
      DATA = d; return d;
    }).catch(function (e) { LOADING = null; throw e; });
    return LOADING;
  }

  function disclaimer() { return '<p class="drug-note">' + esc(DATA.disclaimer) + "</p>"; }
  function card(t) {
    return '<li class="score-card"><a class="open" href="#/drugs/t/' + esc(t.id) + '" data-nav><span class="row-icon" aria-hidden="true">' + UI.icon("pill") +
      '</span><span class="text"><span class="title">' + esc(t.title) + '</span><span class="sub">' + esc(t.summary) + "</span></span>" + UI.icon("chevron", "chev") + "</a></li>";
  }
  function groups() {
    var order = [], by = {};
    DATA.topics.forEach(function (t) { if (!by[t.group]) { by[t.group] = []; order.push(t.group); } by[t.group].push(t); });
    return order.map(function (g) { return { title: g, topics: by[g] }; });
  }
  function rootBody() {
    return UI.SearchBar({ id: "drug-search", placeholder: "Search medicines and topics", label: "Search medicines and topics" }) +
      '<div id="drug-results" aria-live="polite"></div><div id="page-body">' + disclaimer() +
      groups().map(function (g) { return '<h3 class="sub-h group-h">' + esc(g.title) + '</h3><ul class="card-list">' + g.topics.map(card).join("") + "</ul>"; }).join("") +
      '<p class="lede drug-reviewed">Content checked against the cited sources on ' + esc(DATA.version) + ". Guidelines change: confirm against the current version.</p></div>";
  }
  function hay(t) {
    if (!t._hay) t._hay = [t.title, t.summary, t.group].concat(t.keywords).concat(t.points.map(function (p) { return p.text; }))
      .concat(t.tables.map(function (tb) { return tb.rows.map(function (r) { return r.join(" "); }).join(" "); })).join(" | ").toLowerCase();
    return t._hay;
  }
  function match(q) { q = String(q || "").trim().toLowerCase(); return q && DATA ? DATA.topics.filter(function (t) { return hay(t).indexOf(q) >= 0; }) : []; }
  function renderSearch(q) {
    var res = document.getElementById("drug-results"), body = document.getElementById("page-body"), clear = document.querySelector(".searchbar .clear");
    if (clear) clear.hidden = !q;
    if (!res) return;
    q = (q || "").trim().toLowerCase();
    if (!q) { res.innerHTML = ""; if (body) body.hidden = false; return; }
    var hits = match(q);
    if (body) body.hidden = true;
    res.innerHTML = hits.length ? '<ul class="card-list">' + hits.map(card).join("") + "</ul>" : UI.EmptyState({ title: "No matching topic", message: "Try a drug name such as mannitol, levetiracetam or nimodipine." });
  }

  /* numbered source references, in order of first use on the page */
  function refs(t) {
    var order = [];
    function add(list) { (list || []).forEach(function (s) { if (order.indexOf(s) < 0) order.push(s); }); }
    t.points.forEach(function (p) { add(p.src); }); t.tables.forEach(function (tb) { add(tb.src); }); add(t.src);
    return order;
  }
  function cite(list, order) { return '<sup class="drug-ref">' + list.map(function (s) { return "[" + (order.indexOf(s) + 1) + "]"; }).join("") + "</sup>"; }
  function checkNote(txt) { return txt ? '<span class="drug-check">Verify: ' + esc(txt) + "</span>" : ""; }
  function table(tb, order) {
    return '<figure class="drug-table"><figcaption>' + esc(tb.title) + cite(tb.src, order) + '</figcaption><div class="table-scroll"><table><thead><tr>' +
      tb.cols.map(function (c) { return '<th scope="col">' + esc(c) + "</th>"; }).join("") + "</tr></thead><tbody>" +
      tb.rows.map(function (r) { return "<tr>" + r.map(function (c, i) { return i ? "<td>" + esc(c) + "</td>" : '<th scope="row">' + esc(c) + "</th>"; }).join("") + "</tr>"; }).join("") +
      "</tbody></table></div>" + (tb.note ? '<p class="field-help">' + esc(tb.note) + "</p>" : "") + checkNote(tb.check) + "</figure>";
  }

  /* ---------------- tools: unit arithmetic only ---------------- */
  var STEROIDS = [{ id: "hc", label: "Hydrocortisone", eq: 20 }, { id: "pred", label: "Prednisolone / prednisone", eq: 5 }, { id: "mp", label: "Methylprednisolone", eq: 4 }, { id: "dex", label: "Dexamethasone", eq: 0.75 }];
  var SOLUTIONS = [{ id: "nacl3", label: "3% NaCl", na: 513, osm: 1027 }, { id: "nacl5", label: "5% NaCl", na: 856, osm: 1711 }, { id: "nacl75", label: "7.5% NaCl", na: 1283, osm: 2567 },
                   { id: "nacl234", label: "23.4% NaCl", na: 4004, osm: 8008 }, { id: "man20", label: "20% mannitol", na: 0, osm: 1098 }, { id: "man10", label: "10% mannitol", na: 0, osm: 549 }];
  function fmt(n) { return n >= 100 ? String(Math.round(n)) : n >= 10 ? n.toFixed(1).replace(/\.0$/, "") : n.toFixed(2).replace(/0$/, "").replace(/\.0$/, ""); }
  function num(id) { var el = document.getElementById(id); var v = el ? parseFloat(String(el.value).replace(",", ".")) : NaN; return isFinite(v) ? v : NaN; }
  function sel(id, list, label) { return '<div class="cs-field"><label for="' + id + '">' + label + '</label><div class="select-wrap"><select id="' + id + '" data-drug-tool>' + list.map(function (o) { return '<option value="' + o.id + '">' + esc(o.label) + "</option>"; }).join("") + "</select>" + UI.icon("down", "select-chev") + "</div></div>"; }
  function inp(id, label, unit, ph) { return '<div class="cs-field"><label for="' + id + '">' + label + (unit ? " (" + unit + ")" : "") + '</label><input id="' + id + '" type="text" inputmode="decimal" autocomplete="off" data-drug-tool placeholder="' + (ph || "") + '"></div>'; }
  var TOOLS = {
    steroid: {
      title: "Steroid equivalence",
      html: function () { return '<div class="drug-tool-grid">' + sel("st-from", STEROIDS, "Steroid") + inp("st-dose", "Daily dose", "mg", "e.g. 16") + "</div>"; },
      run: function () {
        var from = STEROIDS.filter(function (s) { return s.id === (document.getElementById("st-from") || {}).value; })[0], d = num("st-dose");
        if (!from || !(d > 0)) return "";
        return "<ul>" + STEROIDS.filter(function (s) { return s !== from; }).map(function (s) { return "<li><b>" + esc(s.label) + ":</b> about " + fmt(d / from.eq * s.eq) + " mg</li>"; }).join("") +
          '</ul><p class="field-help">Glucocorticoid equivalence only; mineralocorticoid effect and duration differ.</p>';
      }
    },
    osmolar: {
      title: "Osmolar load of a bolus",
      html: function () { return '<div class="drug-tool-grid">' + sel("os-sol", SOLUTIONS, "Solution") + inp("os-vol", "Volume", "mL", "e.g. 250") + "</div>"; },
      run: function () {
        var s = SOLUTIONS.filter(function (x) { return x.id === (document.getElementById("os-sol") || {}).value; })[0], v = num("os-vol");
        if (!s || !(v > 0)) return "";
        var mosm = s.osm * v / 1000, h = "<ul><li><b>Osmoles:</b> " + fmt(mosm) + " mOsm</li>" + (s.na ? "<li><b>Sodium:</b> " + fmt(s.na * v / 1000) + " mmol</li>" : "");
        h += "<li><b>Same osmolar load as:</b> " + SOLUTIONS.filter(function (x) { return x !== s; }).map(function (x) { return fmt(mosm / x.osm * 1000) + " mL " + esc(x.label); }).join(" · ") + "</li></ul>";
        return h + '<p class="field-help">Ideal values from concentration; not a dose recommendation.</p>';
      }
    },
    phenytoin: {
      title: "Albumin-corrected phenytoin (estimate)",
      html: function () { return '<div class="drug-tool-grid">' + inp("ph-level", "Measured total phenytoin", "mg/L", "e.g. 8") + inp("ph-alb", "Albumin", "g/L", "e.g. 25") + "</div>"; },
      run: function () {
        var lv = num("ph-level"), al = num("ph-alb");
        if (!(lv > 0) || !(al > 0)) return "";
        var g = al > 10 ? al / 10 : al;   // accepts g/L or g/dL
        return "<ul><li><b>Winter–Tozer (0.2):</b> " + fmt(lv / (0.2 * g + 0.1)) + " mg/L</li><li><b>Revised, trauma/elderly (0.25):</b> " + fmt(lv / (0.25 * g + 0.1)) + " mg/L</li></ul>" +
          '<p class="field-help">Estimates of the total level you would expect at normal albumin; compare with 10–20 mg/L. Measure free phenytoin when you can, and in kidney failure.</p>';
      }
    }
  };
  function toolHTML(id) {
    var t = TOOLS[id]; if (!t) return "";
    return '<section class="drug-tool" data-tool="' + id + '"><h3 class="sub-h">' + UI.icon("calculate") + " " + esc(t.title) + "</h3>" + t.html() + '<div class="drug-tool-out" aria-live="polite"></div></section>';
  }
  function runTool(root) {
    var box = root.querySelector(".drug-tool"); if (!box) return;
    box.querySelector(".drug-tool-out").innerHTML = TOOLS[box.getAttribute("data-tool")].run();
  }
  document.addEventListener("input", function (ev) { if (ev.target.hasAttribute && ev.target.hasAttribute("data-drug-tool")) runTool(document); });
  document.addEventListener("change", function (ev) { if (ev.target.hasAttribute && ev.target.hasAttribute("data-drug-tool")) runTool(document); });

  function topicBody(t) {
    var order = refs(t);
    return '<div class="drug-topic"><p class="lede">' + esc(t.summary) + "</p>" +
      '<h3 class="sub-h">Key points</h3><ul class="drug-points">' + t.points.map(function (p) { return "<li>" + esc(p.text) + cite(p.src, order) + checkNote(p.check) + "</li>"; }).join("") + "</ul>" +
      t.tables.map(function (tb) { return table(tb, order); }).join("") + toolHTML(t.tool) +
      (t.cautions.length ? '<h3 class="sub-h">Cautions</h3><ul class="drug-cautions">' + t.cautions.map(function (c) { return "<li>" + esc(c) + "</li>"; }).join("") + "</ul>" : "") +
      '<h3 class="sub-h">Sources</h3><ol class="drug-sources">' + order.map(function (s) { return "<li>" + esc(DATA.sources[s]) + "</li>"; }).join("") + "</ol></div>";
  }

  global.Drugs = { load: load, match: match, card: card, data: function () { return DATA; }, rootBody: rootBody, topicBody: topicBody, renderSearch: renderSearch };
})(window);
