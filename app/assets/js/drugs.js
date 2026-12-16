/* =========================================================================
   Insula Neuro Score — Drugs
   Two parts:
     1. Clinical protocols & calculators  (#/drugs/protocols, #/drugs/t/<id>, #/drugs/c/<tool>)
        guideline-based dosing protocols with their sources, and three unit-arithmetic calculators
     2. Drug monographs                   (#/drugs/monographs, #/drugs/d/<id>)
        one page per drug: indications (all specialties), dosing, weight-based calculator, pharmacology,
        administration, safety, interactions, monitoring, related pages, references
   Drug names in protocol and monograph text link to the monograph; monographs link back to protocols.
   Safety alerts appear as small indicators that open the full text on tap.
   Not a prescription: the weight typed into a calculator is never stored.
   Content: content/drugs.json (built from content_src/drugs/ by build_drugs.py).
   ========================================================================= */
(function (global) {
  "use strict";
  var UI = global.UI, esc = UI.esc;
  var DATA = null, LOADING = null;
  var PROTOCOLS = "Clinical protocols & calculators", MONOGRAPHS = "Drug monographs";

  function load(loadJSON) {
    if (DATA) return Promise.resolve(DATA);
    if (!LOADING) LOADING = loadJSON("content/drugs.json").then(function (d) {
      if (!d || !Array.isArray(d.topics) || !Array.isArray(d.drugs)) throw new Error("Drug reference format is invalid");
      d.byId = {}; d.topics.forEach(function (t) { d.byId[t.id] = t; });
      d.drugById = {}; d.drugs.forEach(function (m) { d.drugById[m.id] = m; });
      d.families = d.families || []; d.familyById = {}; d.families.forEach(function (f) { d.familyById[f.id] = f; });
      DATA = d; buildLinker(); return d;
    }).catch(function (e) { LOADING = null; throw e; });
    return LOADING;
  }

  /* ---------------- cross-linking: drug names in text → monograph ---------------- */
  var LINK_RE = null, TERM = {}, LINKED = {};
  function reEsc(x) { return x.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }
  function buildLinker() {
    var terms = [];
    DATA.drugs.forEach(function (m) { (m.terms || [m.name.toLowerCase()]).forEach(function (t) { TERM[t === t.toUpperCase() ? t : t.toLowerCase()] = m.id; terms.push(t); }); });
    terms.sort(function (a, b) { return b.length - a.length; });
    LINK_RE = new RegExp("(^|[^A-Za-z0-9-])(" + terms.map(reEsc).join("|") + ")(?![A-Za-z0-9])", "gi");
  }
  /** escape text and link the first mention of each drug on the page (not the page's own drug) */
  function lk(text, self) {
    text = String(text == null ? "" : text);
    if (!LINK_RE) return esc(text);
    var out = "", last = 0, m; LINK_RE.lastIndex = 0;
    while ((m = LINK_RE.exec(text))) {
      var word = m[2], id = TERM[word] || TERM[word.toLowerCase()];
      if (TERM[word.toUpperCase()] && word !== word.toUpperCase() && !TERM[word.toLowerCase()]) id = null;   // abbreviations match exactly
      var at = m.index + m[1].length;
      if (!id || id === self || LINKED[id]) continue;
      LINKED[id] = true;
      out += esc(text.slice(last, at)) + '<a class="xref" href="#/drugs/d/' + esc(id) + '" data-nav>' + esc(word) + "</a>";
      last = at + word.length;
    }
    return out + esc(text.slice(last));
  }
  function resetLinks() { LINKED = {}; }

  /* ---------------- shared pieces ---------------- */
  var ALERT_LABEL = { high_alert: "High-alert medicine", lasa: "Look-alike name", route: "Wrong-route danger", boxed: "Boxed warning", pregnancy: "Pregnancy risk", dose_unit: "Dose-unit confusion" };
  function alertChips(m) {
    if (!m.alerts || !m.alerts.length) return "";
    return '<div class="alert-chips" aria-label="Safety alerts">' + m.alerts.map(function (a) {
      return UI.AlertChip({ label: ALERT_LABEL[a.type] || "Alert", title: (ALERT_LABEL[a.type] || "Alert") + ": " + m.name, items: [{ text: a.text }] });
    }).join("") + "</div>";
  }
  function alertMark(m) {
    return m.alerts && m.alerts.length ? '<span class="alert-mark" title="Has safety alerts" aria-label="Has safety alerts">' + UI.icon("warning") + "</span>" : "";
  }
  function row(href, icon, title, sub, extra) {
    return '<li class="score-card"><a class="open" href="' + href + '" data-nav><span class="row-icon" aria-hidden="true">' + UI.icon(icon) +
      '</span><span class="text"><span class="title">' + esc(title) + (extra || "") + '</span><span class="sub">' + esc(sub) + "</span></span>" + UI.icon("chevron", "chev") + "</a></li>";
  }
  function card(t) { return row("#/drugs/t/" + t.id, "guide", t.title, t.summary); }
  function drugCard(m) { return row("#/drugs/d/" + m.id, "pill", m.name, m["class"] + (m.synonyms && m.synonyms.length ? " · " + m.synonyms.slice(0, 2).join(", ") : ""), alertMark(m)); }
  function toolCard(id) { var t = TOOLS[id]; return row("#/drugs/c/" + id, "calculate", t.title, t.sub); }
  function chip(href, label) { return '<a class="chip-link" href="' + href + '" data-nav>' + esc(label) + "</a>"; }
  function topicShort(t) { return t.title.split(":")[0]; }
  function note(txt) { return '<p class="drug-note">' + esc(txt) + "</p>"; }
  function searchBlock() {
    return UI.SearchBar({ id: "drug-search", placeholder: "Search drugs, protocols, indications", label: "Search drugs and protocols" }) + '<div id="drug-results" aria-live="polite"></div>';
  }
  function topicGroups() {
    var order = [], by = {};
    DATA.topics.forEach(function (t) { if (!by[t.group]) { by[t.group] = []; order.push(t.group); } by[t.group].push(t); });
    return order.map(function (g) { return { title: g, topics: by[g] }; });
  }

  /* ---------------- hub and the two lists ---------------- */
  function hubCard(href, icon, title, text, count) {
    return '<a class="hub-card" href="' + href + '" data-nav><span class="hub-icon" aria-hidden="true">' + UI.icon(icon) + '</span><span class="hub-text"><span class="hub-title">' + esc(title) +
      '</span><span class="hub-sub">' + esc(text) + '</span><span class="hub-count">' + esc(count) + "</span></span>" + UI.icon("chevron", "chev") + "</a>";
  }
  function rootBody() {
    var toolIds = Object.keys(TOOLS);
    return searchBlock() + '<div id="page-body"><div class="hub-grid">' +
      hubCard("#/drugs/protocols", "guide", PROTOCOLS, "Guideline-based dosing protocols (steroids, status epilepticus, osmotherapy, reversal, stroke and more) with bedside calculators.", DATA.topics.length + " protocols · " + toolIds.length + " calculators") +
      hubCard("#/drugs/monographs", "pill", MONOGRAPHS, "One page per drug: indications across specialties, dosing, pharmacology, administration, safety and monitoring.", DATA.drugs.length + " drugs") +
      '</div><h3 class="sub-h group-h">Calculators</h3><ul class="card-list">' + toolIds.map(toolCard).join("") + "</ul>" +
      note("Educational reference drawn from the cited guidelines and product information. Not a prescription: follow your hospital protocol. Content pending pharmacist review; checked against sources on " + DATA.version + ".") + "</div>";
  }
  function protocolsBody() {
    return searchBlock() + '<div id="page-body"><p class="lede">Guideline-based dosing protocols. Drug names link to their monographs.</p>' +
      topicGroups().map(function (g) { return '<h3 class="sub-h group-h">' + esc(g.title) + '</h3><ul class="card-list">' + g.topics.map(card).join("") + "</ul>"; }).join("") +
      '<h3 class="sub-h group-h">Calculators</h3><ul class="card-list">' + Object.keys(TOOLS).map(toolCard).join("") + "</ul>" +
      '<p class="drug-cross">Looking for a single drug? ' + '<a class="xref" href="#/drugs/monographs" data-nav>' + MONOGRAPHS + "</a></p></div>";
  }
  var FILTER = "all";   // in memory only
  function monographList() {
    var fams = FILTER === "all" ? DATA.families : DATA.families.filter(function (f) { return f.id === FILTER; });
    return fams.map(function (f) {
      var ds = f.drugs.map(function (id) { return DATA.drugById[id]; }).filter(Boolean).sort(function (a, b) { return a.name.localeCompare(b.name); });
      return '<h3 class="sub-h group-h">' + esc(f.title) + '</h3><ul class="card-list">' + ds.map(drugCard).join("") + "</ul>";
    }).join("");
  }
  function monographsBody() {
    var chips = [{ id: "all", title: "All" }].concat(DATA.families.map(function (f) { return { id: f.id, title: f.title.split(",")[0].split(" and ")[0] }; }));
    return searchBlock() + '<div id="page-body"><div class="filter-chips" role="group" aria-label="Filter by drug family">' +
      chips.map(function (c) { return '<button type="button" class="filter-chip" data-drug-filter="' + esc(c.id) + '" aria-pressed="' + (FILTER === c.id) + '">' + esc(c.title) + "</button>"; }).join("") +
      '</div><div id="mono-list">' + monographList() + "</div>" +
      '<p class="drug-cross">Dosing by clinical situation: <a class="xref" href="#/drugs/protocols" data-nav>' + PROTOCOLS + "</a></p></div>";
  }
  document.addEventListener("click", function (ev) {
    var b = ev.target.closest && ev.target.closest("[data-drug-filter]"); if (!b || !DATA) return;
    FILTER = b.getAttribute("data-drug-filter");
    document.querySelectorAll("[data-drug-filter]").forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
    var l = document.getElementById("mono-list"); if (l) l.innerHTML = monographList();
  });

  /* ---------------- search ---------------- */
  function hay(t) {
    if (!t._hay) t._hay = [t.title, t.summary, t.group].concat(t.keywords).concat(t.points.map(function (p) { return p.text; }))
      .concat(t.tables.map(function (tb) { return tb.rows.map(function (r) { return r.join(" "); }).join(" "); })).join(" | ").toLowerCase();
    return t._hay;
  }
  function match(q) { q = String(q || "").trim().toLowerCase(); return q && DATA ? DATA.topics.filter(function (t) { return hay(t).indexOf(q) >= 0; }) : []; }
  function indText(m) { return (m.indications || []).map(function (g) { return g.area + " " + g.items.map(function (x) { return x.text; }).join(" "); }).join(" "); }
  function drugHay(m) { if (!m._hay) m._hay = [m.name, m["class"], indText(m)].concat(m.synonyms || [], m.tags || [], m.pd || [], m.moa || []).join(" | ").toLowerCase(); return m._hay; }
  function matchDrugs(q) {
    q = String(q || "").trim().toLowerCase(); if (!q || !DATA) return [];
    var name = [], other = [];
    DATA.drugs.forEach(function (m) { if ((m.name + " " + (m.synonyms || []).join(" ")).toLowerCase().indexOf(q) >= 0) name.push(m); else if (drugHay(m).indexOf(q) >= 0) other.push(m); });
    return name.concat(other);
  }
  function matchTools(q) { q = String(q || "").trim().toLowerCase(); return q ? Object.keys(TOOLS).filter(function (id) { return (TOOLS[id].title + " " + TOOLS[id].sub).toLowerCase().indexOf(q) >= 0; }) : []; }
  function renderSearch(q) {
    var res = document.getElementById("drug-results"), body = document.getElementById("page-body"), clear = document.querySelector(".searchbar .clear");
    if (clear) clear.hidden = !q;
    if (!res) return;
    q = (q || "").trim().toLowerCase();
    if (!q) { res.innerHTML = ""; if (body) body.hidden = false; return; }
    var hits = match(q), meds = matchDrugs(q), tools = matchTools(q);
    if (body) body.hidden = true;
    res.innerHTML = hits.length || meds.length || tools.length ?
      (meds.length ? '<h3 class="sub-h group-h">' + MONOGRAPHS + '</h3><ul class="card-list">' + meds.map(drugCard).join("") + "</ul>" : "") +
      (hits.length || tools.length ? '<h3 class="sub-h group-h">' + PROTOCOLS + '</h3><ul class="card-list">' + hits.map(card).join("") + tools.map(toolCard).join("") + "</ul>" : "") :
      UI.EmptyState({ title: "Nothing found", message: "Try a drug name (mannitol, Keppra), a condition (status epilepticus) or a calculator (steroid)." });
  }

  /* ---------------- protocol pages ---------------- */
  function refs(t) {
    var order = [];
    function add(list) { (list || []).forEach(function (s) { if (order.indexOf(s) < 0) order.push(s); }); }
    t.points.forEach(function (p) { add(p.src); }); t.tables.forEach(function (tb) { add(tb.src); }); add(t.src);
    return order;
  }
  function cite(list, order) { return '<sup class="drug-ref">' + list.map(function (s) { return "[" + (order.indexOf(s) + 1) + "]"; }).join("") + "</sup>"; }
  function checkNote(txt) { return txt ? '<span class="drug-check">Verify: ' + esc(txt) + "</span>" : ""; }
  function table(tb, order) {
    return '<figure class="drug-table' + (tb.cols.length >= 4 ? " is-stack" : "") + '"><figcaption>' + esc(tb.title) + cite(tb.src, order) + '</figcaption><div class="table-scroll"><table><thead><tr>' +
      tb.cols.map(function (c) { return '<th scope="col">' + esc(c) + "</th>"; }).join("") + "</tr></thead><tbody>" +
      tb.rows.map(function (r) { return "<tr>" + r.map(function (c, i) { return i ? '<td data-label="' + esc(tb.cols[i]) + '">' + esc(c) + "</td>" : '<th scope="row">' + lk(c) + "</th>"; }).join("") + "</tr>"; }).join("") +
      "</tbody></table></div>" + (tb.note ? '<p class="field-help">' + esc(tb.note) + "</p>" : "") + checkNote(tb.check) + "</figure>";
  }
  function refsBlock(order, key) {
    return UI.Collapsible({ key: key || "drug-refs", title: "References", icon: "guide", open: false, count: order.length, cls: "drug-refs",
      body: '<ol class="drug-sources">' + order.map(function (s) { return "<li>" + esc(DATA.sources[s]) + "</li>"; }).join("") + "</ol>" });
  }
  function topicBody(t) {
    resetLinks();
    var order = refs(t);
    var drugs = (t.drugs || []).map(function (id) { return DATA.drugById[id]; }).filter(Boolean);
    return '<div class="drug-topic proto">' +
      '<header class="mono-hero"><p class="mono-eyebrow">' + esc(PROTOCOLS) + " · " + esc(t.group) + '</p><h2 class="page-h">' + esc(t.title) + '</h2><p class="lede">' + esc(t.summary) + "</p>" +
      (drugs.length ? '<p class="mono-label">Drug monographs</p><div class="drug-chips">' + drugs.map(function (m) { return chip("#/drugs/d/" + m.id, m.name); }).join("") + "</div>" : "") + "</header>" +
      '<section class="mono-card"><h3 class="mono-h">' + UI.icon("guide") + ' Key points</h3><ul class="drug-points">' +
        t.points.map(function (p) { return "<li>" + lk(p.text) + cite(p.src, order) + checkNote(p.check) + "</li>"; }).join("") + "</ul></section>" +
      t.tables.map(function (tb) { return '<section class="mono-card">' + table(tb, order) + "</section>"; }).join("") +
      (t.tool ? '<section class="mono-card">' + toolHTML(t.tool) + '<p class="drug-cross"><a class="xref" href="#/drugs/c/' + esc(t.tool) + '" data-nav>Open the calculator on its own page</a></p></section>' : "") +
      (t.cautions.length ? '<section class="mono-card"><h3 class="mono-h">' + UI.icon("info") + ' Cautions</h3><ul class="drug-cautions">' + t.cautions.map(function (c) { return "<li>" + lk(c) + "</li>"; }).join("") + "</ul></section>" : "") +
      note(DATA.disclaimer + " Not a prescription.") + refsBlock(order) + "</div>";
  }
  function toolPage(id) {
    var t = TOOLS[id]; if (!t) return null;
    var topic = DATA.topics.filter(function (x) { return x.tool === id; })[0];
    return '<div class="drug-topic proto"><header class="mono-hero"><p class="mono-eyebrow">' + esc(PROTOCOLS) + " · Calculator</p><h2 class=\"page-h\">" + esc(t.title) + '</h2><p class="lede">' + esc(t.sub) + "</p></header>" +
      '<section class="mono-card">' + toolHTML(id, true) + "</section>" +
      (topic ? '<p class="drug-cross">Protocol: <a class="xref" href="#/drugs/t/' + esc(topic.id) + '" data-nav>' + esc(topic.title) + "</a></p>" : "") +
      (t.drugs ? '<p class="mono-label">Drug monographs</p><div class="drug-chips">' + t.drugs.map(function (d) { var m = DATA.drugById[d]; return m ? chip("#/drugs/d/" + d, m.name) : ""; }).join("") + "</div>" : "") +
      note("Unit arithmetic only, from standard equivalence and concentration values. Not a prescription.") + "</div>";
  }

  /* ---------------- tools: unit arithmetic only ---------------- */
  var STEROIDS = [{ id: "hc", label: "Hydrocortisone", eq: 20 }, { id: "pred", label: "Prednisolone", eq: 5 }, { id: "mp", label: "Methylprednisolone", eq: 4 }, { id: "dex", label: "Dexamethasone", eq: 0.75 }];
  var SOLUTIONS = [{ id: "nacl3", label: "3% NaCl", na: 513, osm: 1027 }, { id: "nacl5", label: "5% NaCl", na: 856, osm: 1711 }, { id: "nacl75", label: "7.5% NaCl", na: 1283, osm: 2567 },
                   { id: "nacl234", label: "23.4% NaCl", na: 4004, osm: 8008 }, { id: "man20", label: "20% mannitol", na: 0, osm: 1098 }, { id: "man10", label: "10% mannitol", na: 0, osm: 549 }];
  function fmt(n) { return n >= 100 ? String(Math.round(n)) : n >= 10 ? n.toFixed(1).replace(/\.0$/, "") : n.toFixed(2).replace(/0$/, "").replace(/\.0$/, ""); }
  function num(id) { var el = document.getElementById(id); var v = el ? parseFloat(String(el.value).replace(",", ".")) : NaN; return isFinite(v) ? v : NaN; }
  function sel(id, list, label) { return '<div class="cs-field"><label for="' + id + '">' + label + '</label><div class="select-wrap"><select id="' + id + '" data-drug-tool>' + list.map(function (o) { return '<option value="' + o.id + '">' + esc(o.label) + "</option>"; }).join("") + "</select>" + UI.icon("down", "select-chev") + "</div></div>"; }
  function inp(id, label, unit, ph) { return '<div class="cs-field"><label for="' + id + '">' + label + (unit ? " (" + unit + ")" : "") + '</label><input id="' + id + '" type="text" inputmode="decimal" autocomplete="off" data-drug-tool placeholder="' + (ph || "") + '"></div>'; }
  var TOOLS = {
    steroid: {
      title: "Steroid equivalence", sub: "Convert a daily dose between hydrocortisone, prednisolone, methylprednisolone and dexamethasone.", drugs: ["dexamethasone", "methylprednisolone", "hydrocortisone"],
      html: function () { return '<div class="drug-tool-grid">' + sel("st-from", STEROIDS, "Steroid") + inp("st-dose", "Daily dose", "mg", "e.g. 16") + "</div>"; },
      run: function () {
        var from = STEROIDS.filter(function (s) { return s.id === (document.getElementById("st-from") || {}).value; })[0], d = num("st-dose");
        if (!from || !(d > 0)) return "";
        return "<ul>" + STEROIDS.filter(function (s) { return s !== from; }).map(function (s) { return "<li><b>" + esc(s.label) + ":</b> about " + fmt(d / from.eq * s.eq) + " mg</li>"; }).join("") +
          '</ul><p class="field-help">Glucocorticoid equivalence only; mineralocorticoid effect and duration differ.</p>';
      }
    },
    osmolar: {
      title: "Osmolar load of a bolus", sub: "Osmoles and sodium in a bolus of hypertonic saline or mannitol, and equivalent volumes.", drugs: ["mannitol", "hypertonic-saline"],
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
      title: "Albumin-corrected phenytoin (estimate)", sub: "Estimate the total phenytoin level at normal albumin (Winter–Tozer and revised).", drugs: ["phenytoin", "fosphenytoin"],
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
  function toolHTML(id, alone) {
    var t = TOOLS[id]; if (!t) return "";
    return '<section class="drug-tool" data-tool="' + id + '">' + (alone ? "" : '<h3 class="mono-h">' + UI.icon("calculate") + " " + esc(t.title) + "</h3>") + t.html() + '<div class="drug-tool-out" aria-live="polite"></div></section>';
  }
  function runTool(root) {
    var box = root.querySelector(".drug-tool"); if (!box) return;
    box.querySelector(".drug-tool-out").innerHTML = TOOLS[box.getAttribute("data-tool")].run();
  }
  document.addEventListener("input", function (ev) { if (ev.target.hasAttribute && ev.target.hasAttribute("data-drug-tool")) runTool(document); });
  document.addEventListener("change", function (ev) { if (ev.target.hasAttribute && ev.target.hasAttribute("data-drug-tool")) runTool(document); });

  var CALC_GROUP = { adult: "Adult", paediatric: "Paediatric", both: "Adult and paediatric" };
  function doseRows(rows) {
    return '<div class="dose-cards">' + rows.map(function (r) {
      return '<div class="dose-card"><div class="dose-cond">' + esc(r[0]) + '</div><div class="dose-val">' + esc(r[1]) + '</div><div class="dose-lim">' + esc(r[2]) + "</div></div>";
    }).join("") + "</div>";
  }
  function helperBody(m) {
    return (
      '<div class="cs-field dose-kg"><label for="dose-kg">Weight (kg)</label><input id="dose-kg" type="text" inputmode="decimal" autocomplete="off" spellcheck="false" data-dose-kg="' + esc(m.id) + '" placeholder="e.g. 70"></div>' +
      '<p class="drug-cross">Reference arithmetic from the doses on this page, with the maximum applied. The weight is not saved anywhere and is cleared when you leave this page.</p>' +
      '<div class="dose-out" aria-live="polite">' + m.calc.map(function (c, i) {
        return '<div class="dose-rule" data-rule="' + i + '"><div class="dose-rule-h"><span>' + esc(c.label) + '</span><span class="tag">' + esc(CALC_GROUP[c.group]) + "</span></div>" +
          '<div class="dose-res">Enter a weight</div>' + (c.concLabel ? '<div class="dose-conc">Concentration used: ' + esc(c.concLabel) + ". Check your vial or bag.</div>" : "") + "</div>";
      }).join("") + "</div>");
  }
  function renderHelper(input) {
    var m = DATA && DATA.drugById[input.getAttribute("data-dose-kg")]; if (!m || !global.DoseCalc) return;
    var box = input.closest(".mono-card"); if (!box) return;
    m.calc.forEach(function (c, i) {
      var el = box.querySelector('[data-rule="' + i + '"] .dose-res'); if (!el) return;
      if (!input.value.trim()) { el.textContent = "Enter a weight"; el.className = "dose-res"; return; }
      var r = global.DoseCalc.compute(c, input.value);
      if (!r.ok) { el.textContent = r.error; el.className = "dose-res is-error"; return; }
      el.className = "dose-res";
      el.innerHTML = r.lines.map(function (l) { return "<div><span>" + esc(l.label) + "</span><b>" + esc(l.value) + " " + esc(l.unit) + "</b></div>"; }).join("") +
        (r.capped ? '<div class="dose-cap">Maximum applied (' + esc(String(c.max)) + " " + esc(c.unit) + ")</div>" : "");
    });
  }
  document.addEventListener("input", function (ev) { if (ev.target.hasAttribute && ev.target.hasAttribute("data-dose-kg")) renderHelper(ev.target); });
  /* ---------------- monograph pages ---------------- */
  function list(items, self) { return '<ul class="drug-points">' + items.map(function (x) { return "<li>" + lk(x, self) + "</li>"; }).join("") + "</ul>"; }
  function pairs(rows, cls, self) {
    return '<dl class="drug-pairs' + (cls ? " " + cls : "") + '">' + rows.map(function (r) { return "<div><dt>" + esc(r[0]) + "</dt><dd>" + lk(r[1], self) + "</dd></div>"; }).join("") + "</dl>";
  }
  function sub(t) { return '<p class="mono-label">' + esc(t) + "</p>"; }
  function pick(rows, re) { var r = (rows || []).filter(function (x) { return re.test(x[0]); })[0]; return r ? r[1] : null; }
  function glance(m) {
    var all = (m.admin || []).concat(m.pk || []);
    var tiles = [["Route", pick(all, /^routes?$/i)], ["Onset", pick(all, /onset/i)], ["Half-life", pick(all, /half-life/i)]].filter(function (x) { return x[1]; });
    if (!tiles.length) return "";
    return '<dl class="glance">' + tiles.map(function (t) { return "<div><dt>" + esc(t[0]) + "</dt><dd>" + esc(t[1]) + "</dd></div>"; }).join("") + "</dl>";
  }
  function indications(m) {
    return '<div class="ind-groups">' + (m.indications || []).map(function (g) {
      return '<div class="ind-group"><p class="mono-label">' + esc(g.area) + '</p><ul class="ind-list">' + g.items.map(function (x) {
        return "<li><span class=\"ind-text\">" + lk(x.text, m.id) + "</span>" + (x.note ? '<span class="ind-note">' + esc(x.note) + "</span>" : "") + "</li>";
      }).join("") + "</ul></div>";
    }).join("") + "</div>";
  }
  function topicChips(m) { return m.topics.map(function (id) { var t = DATA.byId[id]; return t ? chip("#/drugs/t/" + id, topicShort(t)) : ""; }).join(""); }
  function sec(key, icon, title, body, open) {
    return '<div class="mono-sec" id="sec-' + key + '">' + UI.Collapsible({ key: "mono-" + key, title: title, icon: icon, open: open !== false, cls: "mono-card", body: body }) + "</div>";
  }
  function related(m) {
    var L = m.links || {}, h = "";
    var topics = topicChips(m);
    if (topics) h += sub("Protocols") + '<div class="drug-chips">' + topics + "</div>";
    var fam = DATA.familyById[m.family];
    var sib = fam ? fam.drugs.filter(function (d) { return d !== m.id && DATA.drugById[d]; }) : [];
    if (sib.length) h += sub("Same family: " + fam.title) + '<div class="drug-chips">' + sib.map(function (d) { return chip("#/drugs/d/" + d, DATA.drugById[d].name); }).join("") + "</div>";
    if ((L.scores || []).length) h += sub("Scores") + '<div class="drug-chips">' + L.scores.map(function (id) { return chip("#/calculate/s/" + id, scoreName(id)); }).join("") + "</div>";
    if ((L.consent || []).length) h += sub("Consent procedures") + '<div class="drug-chips">' + L.consent.map(function (id) { return chip("#/consent/p/" + id, consentName(id)); }).join("") + "</div>";
    return h;
  }
  function drugBody(m) {
    resetLinks();
    var full = !!m.moa, fam = DATA.familyById[m.family];
    var status = m.status === "verified" ? '<span class="status-pill is-ok">Verified' + (m.reviewedOn ? " " + esc(m.reviewedOn) : "") + "</span>" : '<span class="status-pill">Pending review</span>';
    var hero = '<header class="mono-hero"><p class="mono-eyebrow">' + esc(MONOGRAPHS) + (fam ? " · " + esc(fam.title) : "") + "</p>" +
      '<h2 class="page-h">' + esc(m.name) + "</h2>" +
      '<p class="mono-class">' + esc(m["class"]) + "</p>" +
      (m.synonyms && m.synonyms.length ? '<p class="mono-syn">Also: ' + esc(m.synonyms.join(" · ")) + "</p>" : "") +
      '<div class="mono-meta">' + status + (m.tags || []).map(function (t) { return '<span class="tag">' + esc(t) + "</span>"; }).join("") + "</div>" +
      alertChips(m) +
      '<p class="mono-summary">' + esc(full ? m.summary : m.pd[0]) + "</p>" + glance(m) + "</header>";
    var nav = [["ind", "Indications"], ["dose", "Dosing"]].concat(m.calc && m.calc.length ? [["calc", "Calculator"]] : []).concat([["pharm", "Pharmacology"]])
      .concat(full ? [["admin", "Administration"]] : []).concat([["safety", "Safety"], ["inter", "Interactions"], ["monitor", "Monitoring"], ["related", "Related"]]);
    var jump = '<nav class="mono-jump" aria-label="On this page">' + nav.map(function (n) { return '<button type="button" class="jump-chip" data-mono-jump="sec-' + n[0] + '">' + esc(n[1]) + "</button>"; }).join("") + "</nav>";
    var protoLine = topicChips(m) ? '<p class="drug-cross">Protocol: ' + m.topics.map(function (id) { var t = DATA.byId[id]; return t ? '<a class="xref" href="#/drugs/t/' + esc(id) + '" data-nav>' + esc(topicShort(t)) + "</a>" : ""; }).join(" · ") + "</p>" : "";
    var dosing = full ? sub("Adult: loading and maintenance, with maximums and rates") + doseRows(m.adult) + sub("Paediatric: weight-based reference (adult caps apply)") + doseRows(m.paeds)
                      : sub("Adult dosing by condition") + pairs(m.dosing, "is-dose", m.id);
    var safety = sub("Contraindications and cautions") + list(m.contra, m.id) +
      (m.renal ? sub("Kidney impairment (CrCl / eGFR)") + pairs(m.renal, "is-dose", m.id) : "") + (m.hepatic ? sub("Liver impairment") + pairs(m.hepatic, "is-dose", m.id) : "") +
      (m.neuro_ae ? sub("Neurological adverse effects") + list(m.neuro_ae, m.id) + sub("Other adverse effects") : sub("Adverse effects")) + list(m.adverse, m.id) +
      (m.alerts && m.alerts.length ? sub("Safety alerts") + alertChips(m) : "");
    var monitor = sub(full ? "Bedside monitoring targets" : "What to monitor") + list(full ? m.targets : m.monitor, m.id) +
      (m.pitfalls ? sub("Practical pitfalls") + list(m.pitfalls, m.id) : "") + (m.special && m.special.length ? sub("General considerations") + list(m.special, m.id) : "");
    return '<div class="drug-topic mono' + (full ? " drug-full" : "") + '">' + hero + jump +
      sec("ind", "guide", "Indications", indications(m)) +
      sec("dose", "pill", "Dosing", protoLine + dosing) +
      (m.calc && m.calc.length ? sec("calc", "calculate", "Weight-based dose calculator", helperBody(m)) : "") +
      sec("pharm", "bulb", "Mechanism and pharmacology", (full ? sub("Mechanism of action") + "<p>" + lk(m.moa, m.id) + "</p>" : "") + sub("Pharmacodynamics") + list(m.pd, m.id) + sub("Pharmacokinetics") + pairs(m.pk, "", m.id), false) +
      (full ? sec("admin", "pill", "Administration and compatibility", pairs(m.admin, "", m.id), false) : "") +
      sec("safety", "warning", "Safety and organ adjustment", safety, false) +
      sec("inter", "list", "Drug interactions", list(m.interactions, m.id), false) +
      sec("monitor", "eye", "Monitoring and practical points", monitor, false) +
      sec("related", "compass", "Related", related(m)) +
      note(DATA.disclaimer + " Not a prescription. " + (m.status === "verified" ? "Reviewed." : "Pending pharmacist and clinician review.")) +
      refsBlock((m.cites || []).concat(m.refs).filter(function (x, i, a) { return a.indexOf(x) === i; })) + "</div>";
  }
  document.addEventListener("click", function (ev) {
    var b = ev.target.closest && ev.target.closest("[data-mono-jump]"); if (!b) return;
    var el = document.getElementById(b.getAttribute("data-mono-jump")); if (!el) return;
    var btn = el.querySelector(".cl-btn"); if (btn && btn.getAttribute("aria-expanded") === "false") btn.click();
    el.scrollIntoView({ behavior: "smooth", block: "start" });
  });

  var NAMES = { score: {}, consent: {} };
  function scoreName(id) { return NAMES.score[id] || id.toUpperCase(); }
  function consentName(id) { return NAMES.consent[id] || id.replace(/-/g, " "); }
  function setNames(kind, map) { NAMES[kind] = map || {}; }

  global.Drugs = { setNames: setNames, drugBody: drugBody, matchDrugs: matchDrugs, drugCard: drugCard, load: load, match: match, card: card,
    data: function () { return DATA; }, rootBody: rootBody, protocolsBody: protocolsBody, monographsBody: monographsBody, toolPage: toolPage,
    topicBody: topicBody, renderSearch: renderSearch, toolCount: function () { return Object.keys(TOOLS).length; }, titles: { protocols: PROTOCOLS, monographs: MONOGRAPHS }, _lk: lk };
})(window);
