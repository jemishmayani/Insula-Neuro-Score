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

  /* ---------------- hub and the lists (v0.28: plain lists, one family per page) ---------------- */
  function famRow(f) { var n = f.drugs.filter(function (id) { return DATA.drugById[id]; }).length; return row("#/drugs/f/" + f.id, "pill", f.title, n + " drug" + (n === 1 ? "" : "s")); }
  function rootBody() {
    var toolIds = Object.keys(TOOLS);
    return searchBlock() + '<div id="page-body">' +
      UI.Section({ id: "drug-ref", title: "Reference", body: '<ul class="card-list hub-list">' +
        row("#/drugs/protocols", "guide", PROTOCOLS, DATA.topics.length + " protocols · " + toolIds.length + " calculators") +
        row("#/drugs/monographs", "pill", MONOGRAPHS, DATA.drugs.length + " drugs in " + DATA.families.length + " families") + "</ul>" }) +
      UI.Section({ id: "drug-tools", title: "Calculators", body: '<ul class="card-list">' + toolIds.map(toolCard).join("") + "</ul>" }) +
      note("Educational reference drawn from the cited guidelines and product information. Not a prescription: follow your hospital protocol. Content pending pharmacist review; checked against sources on " + DATA.version + ".") + "</div>";
  }
  function protocolsBody() {
    return searchBlock() + '<div id="page-body">' +
      topicGroups().map(function (g) { return '<h3 class="sub-h group-h">' + esc(g.title) + '</h3><ul class="card-list">' + g.topics.map(card).join("") + "</ul>"; }).join("") +
      '<h3 class="sub-h group-h">Calculators</h3><ul class="card-list">' + Object.keys(TOOLS).map(toolCard).join("") + "</ul>" +
      '<p class="drug-cross">Looking for a single drug? ' + '<a class="xref" href="#/drugs/monographs" data-nav>' + MONOGRAPHS + "</a></p></div>";
  }
  function monographsBody() {
    return searchBlock() + '<div id="page-body"><h3 class="sub-h group-h">' + DATA.families.length + ' families</h3><ul class="card-list" id="mono-families">' + DATA.families.map(famRow).join("") + "</ul>" +
      '<p class="drug-cross">Dosing by clinical situation: <a class="xref" href="#/drugs/protocols" data-nav>' + PROTOCOLS + "</a></p></div>";
  }
  function familyBody(f) {
    var ds = f.drugs.map(function (id) { return DATA.drugById[id]; }).filter(Boolean).sort(function (a, b) { return a.name.localeCompare(b.name); });
    return searchBlock() + '<div id="page-body"><h3 class="sub-h group-h">' + ds.length + " drug" + (ds.length === 1 ? "" : "s") + '</h3><ul class="card-list" id="mono-list">' + ds.map(drugCard).join("") + "</ul>" +
      '<p class="drug-cross">Other families: <a class="xref" href="#/drugs/monographs" data-nav>' + MONOGRAPHS + "</a></p></div>";
  }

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
  /* Ranked matches for the app-wide search (shared scale with scores: 0 exact name, 1 name starts with, 2 a word starts with,
     3 name contains, 4 synonym or keyword, 5 class or group, 6 tag, 7 summary, 8 anywhere in the text).
     Two-letter queries match names, synonyms and keywords only, so "na" does not list every page that mentions sodium. */
  var SHORT_DROP = { 3: 1, 5: 1, 6: 1, 7: 1, 8: 1 };   // two-letter queries keep exact, starts-with and keyword matches only
  function wordStart(s, q) { return s.indexOf(" " + q) >= 0 || s.indexOf("-" + q) >= 0 || s.indexOf("(" + q) >= 0; }
  function nameRank(s, q) { return s === q ? 0 : s.indexOf(q) === 0 ? 1 : wordStart(s, q) ? 2 : s.indexOf(q) >= 0 ? 3 : 99; }
  function listRank(list, q) {
    var r = 99; (list || []).forEach(function (x) { x = String(x).toLowerCase(); r = Math.min(r, x === q ? 0 : x.indexOf(q) === 0 ? 4 : x.indexOf(q) >= 0 ? 6 : 99); });
    return r;
  }
  function rankDrugs(q) {
    q = String(q || "").trim().toLowerCase(); if (!q || !DATA) return [];
    var short = q.length < 3, out = [];
    DATA.drugs.forEach(function (m) {
      var r = nameRank(m.name.toLowerCase(), q), sy = listRank(m.synonyms, q);
      if (sy === 0) r = Math.min(r, 0); else if (sy === 4) r = Math.min(r, 1); else if (sy === 6) r = Math.min(r, 6);
      if (r === 99 && String(m["class"] || "").toLowerCase().indexOf(q) >= 0) r = 5;
      if (r === 99 && listRank(m.tags, q) < 99) r = 6;
      if (r === 99 && !short && drugHay(m).indexOf(q) >= 0) r = 8;
      if (r < 99 && !(short && SHORT_DROP[r])) out.push({ item: m, r: r });
    });
    return out.sort(function (a, b) { return a.r - b.r || a.item.name.localeCompare(b.item.name); });
  }
  function rankTopics(q) {
    q = String(q || "").trim().toLowerCase(); if (!q || !DATA) return [];
    var short = q.length < 3, out = [];
    DATA.topics.forEach(function (t) {
      var r = nameRank(t.title.toLowerCase(), q), kw = listRank(t.keywords, q);
      if (kw < 99) r = Math.min(r, kw === 6 ? 6 : 4);
      if (r === 99 && String(t.group || "").toLowerCase().indexOf(q) >= 0) r = 5;
      if (r === 99 && !short && String(t.summary || "").toLowerCase().indexOf(q) >= 0) r = 7;
      if (r === 99 && !short && hay(t).indexOf(q) >= 0) r = 8;
      if (r < 99 && !(short && SHORT_DROP[r])) out.push({ item: t, r: r });
    });
    Object.keys(TOOLS).forEach(function (id) {
      var t = TOOLS[id], r = nameRank(t.title.toLowerCase(), q);
      if (r === 99 && !short && t.sub.toLowerCase().indexOf(q) >= 0) r = 7;
      if (r < 99 && !(short && SHORT_DROP[r])) out.push({ item: { toolId: id, title: t.title }, r: r });
    });
    return out.sort(function (a, b) { return a.r - b.r || a.item.title.localeCompare(b.item.title); });
  }
  function rowFor(x) { return x.toolId ? toolCard(x.toolId) : card(x); }   // a protocol topic has its own "tool" field, so calculators use toolId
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
  function blk(title, body, cls, id) { return '<section class="blk' + (cls ? " " + cls : "") + '"' + (id ? ' id="' + id + '"' : "") + ">" + (title ? '<h3 class="blk-h">' + esc(title) + "</h3>" : "") + body + "</section>"; }
  function pending(txt) { return '<span class="rv"><span class="rv-dot" aria-hidden="true"></span>' + esc(txt) + "</span>"; }
  function topicBody(t) {
    resetLinks();
    var order = refs(t);
    var drugs = (t.drugs || []).map(function (id) { return DATA.drugById[id]; }).filter(Boolean);
    var tabs = [{ id: "points", label: "Key points", body: blk(null, '<ul class="drug-points">' + t.points.map(function (p) { return "<li>" + lk(p.text) + cite(p.src, order) + checkNote(p.check) + "</li>"; }).join("") + "</ul>") +
        (drugs.length ? blk("Drugs in this protocol", '<div class="drug-chips">' + drugs.map(function (m) { return chip("#/drugs/d/" + m.id, m.name); }).join("") + "</div>") : "") }];
    if (t.tables.length || t.tool) tabs.push({ id: "doses", label: "Doses", body: t.tables.map(function (tb) { return blk(null, table(tb, order)); }).join("") +
      (t.tool ? blk(TOOLS[t.tool].title, toolHTML(t.tool, true) + '<p class="drug-cross"><a class="xref" href="#/drugs/c/' + esc(t.tool) + '" data-nav>Open the calculator on its own page</a></p>') : "") });
    if (t.cautions.length) tabs.push({ id: "cautions", label: "Cautions", body: blk(null, '<ul class="drug-cautions caution">' + t.cautions.map(function (c) { return "<li>" + lk(c) + "</li>"; }).join("") + "</ul>") });
    tabs.push({ id: "sources", label: "Sources", body: blk(null, '<ol class="drug-sources">' + order.map(function (s) { return "<li>" + esc(DATA.sources[s]) + "</li>"; }).join("") + "</ol>") + note(DATA.disclaimer + " Not a prescription.") });
    return '<div class="drug-topic proto">' + UI.PageHead({ cls: "mono-hero", kicker: "Protocol · " + t.group, title: t.title, sub: t.summary,
        meta: pending("Pending pharmacist review") + (drugs.length ? "<span>" + drugs.length + " drug" + (drugs.length === 1 ? "" : "s") + "</span>" : "") + "<span>" + order.length + " source" + (order.length === 1 ? "" : "s") + "</span>",
        tabs: { key: "proto", label: "Protocol sections", items: tabs } }) + UI.TabPanels({ key: "proto", items: tabs }) + "</div>";
  }
  function toolPage(id) {
    var t = TOOLS[id]; if (!t) return null;
    var topic = DATA.topics.filter(function (x) { return x.tool === id; })[0];
    return '<div class="drug-topic proto">' + UI.PageHead({ cls: "mono-hero", kicker: "Calculator", title: t.title, sub: t.sub }) +
      blk(null, toolHTML(id, true)) +
      blk("Related", (topic ? '<p class="drug-cross">Protocol: <a class="xref" href="#/drugs/t/' + esc(topic.id) + '" data-nav>' + esc(topic.title) + "</a></p>" : "") +
        (t.drugs ? '<div class="drug-chips">' + t.drugs.map(function (d) { var m = DATA.drugById[d]; return m ? chip("#/drugs/d/" + d, m.name) : ""; }).join("") + "</div>" : "")) +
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
    var box = input.closest(".mono-sec"); if (!box) return;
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
  function sec(key, icon, title, body) { return blk(title, body, "mono-sec", "sec-" + key); }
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
  /* The mechanism (m.moa) is the plain-language version of Pharmacodynamics, so the More tab shows only the fuller list.
     Administration leaves out timing rows (onset, peak, half-life) that Pharmacokinetics already gives; the Overview tiles still use them. */
  function rowKey(r) { return String(r[0]).toLowerCase().replace(/ effect$/, ""); }
  function adminOnly(m) { var pk = (m.pk || []).map(rowKey); return (m.admin || []).filter(function (r) { return pk.indexOf(rowKey(r)) < 0; }); }
  function drugBody(m) {
    resetLinks();
    var full = !!m.moa, fam = DATA.familyById[m.family];
    var status = m.status === "verified" ? '<span class="status-pill is-ok">Verified' + (m.reviewedOn ? " " + esc(m.reviewedOn) : "") + "</span>" : '<span class="status-pill"><span class="rv-dot" aria-hidden="true"></span>Pending review</span>';
    var protoLine = topicChips(m) ? '<p class="drug-cross guide-line"><span class="mono-label">Guideline</span> ' + m.topics.map(function (id) { var t = DATA.byId[id]; return t ? '<a class="xref" href="#/drugs/t/' + esc(id) + '" data-nav>' + esc(topicShort(t)) + "</a>" : ""; }).join(" · ") + "</p>" : "";
    var dosing = full ? sub("Adult: loading and maintenance, with maximums and rates") + doseRows(m.adult) + sub("Paediatric: weight-based reference (adult caps apply)") + doseRows(m.paeds)
                      : sub("Adult dosing by condition") + pairs(m.dosing, "is-dose", m.id);
    var safety = sub("Contraindications and cautions") + list(m.contra, m.id) +
      (m.renal ? sub("Kidney impairment (CrCl / eGFR)") + pairs(m.renal, "is-dose", m.id) : "") + (m.hepatic ? sub("Liver impairment") + pairs(m.hepatic, "is-dose", m.id) : "") +
      (m.neuro_ae ? sub("Neurological adverse effects") + list(m.neuro_ae, m.id) + sub("Other adverse effects") : sub("Adverse effects")) + list(m.adverse, m.id);
    var monitor = sub(full ? "Bedside monitoring targets" : "What to monitor") + list(full ? m.targets : m.monitor, m.id) +
      (m.pitfalls ? sub("Practical pitfalls") + list(m.pitfalls, m.id) : "") + (m.special && m.special.length ? sub("General considerations") + list(m.special, m.id) : "");
    /* Without a written summary the Overview opens with the first pharmacodynamics point, so More does not repeat it. */
    var pdMore = full ? m.pd : m.pd.slice(1);
    var tabs = [
      { id: "overview", label: "Overview", body: blk(null, '<p class="mono-summary">' + esc(full ? m.summary : m.pd[0]) + "</p>" + glance(m)) + sec("ind", "guide", "Indications", indications(m)) },
      { id: "dosing", label: "Dosing", body: sec("dose", "pill", "Dosing", protoLine + dosing) + (m.calc && m.calc.length ? sec("calc", "calculate", "Weight-based dose", helperBody(m)) : "") },
      { id: "safety", label: "Safety", body: sec("safety", "warning", "Safety and organ adjustment", safety) + sec("inter", "list", "Interactions", list(m.interactions, m.id)) +
          sec("monitor", "eye", "Monitoring and practical points", monitor) },
      { id: "more", label: "More", body: sec("pharm", "bulb", "Mechanism and pharmacology", (pdMore.length ? sub("Pharmacodynamics") + list(pdMore, m.id) : "") + sub("Pharmacokinetics") + pairs(m.pk, "", m.id)) +
          (full ? sec("admin", "pill", "Administration and compatibility", pairs(adminOnly(m), "", m.id)) : "") + sec("related", "compass", "Related", related(m)) +
          note(DATA.disclaimer + " Not a prescription. " + (m.status === "verified" ? "Reviewed." : "Pending pharmacist and clinician review.")) +
          refsBlock((m.cites || []).concat(m.refs).filter(function (x, i, a) { return a.indexOf(x) === i; })) }
    ];
    var head = UI.PageHead({ cls: "mono-hero", kicker: "Drug" + (fam ? " · " + fam.title : ""), title: m.name, sub: m["class"] + (m.synonyms && m.synonyms.length ? " · also " + m.synonyms.slice(0, 3).join(", ") : ""),
      meta: status + (m.tags || []).slice(0, 3).map(function (t) { return '<span class="tag">' + esc(t) + "</span>"; }).join(""), extra: alertChips(m), tabs: { key: "drug", label: "Drug sections", items: tabs } });
    return '<div class="drug-topic mono' + (full ? " drug-full" : "") + '">' + head + UI.TabPanels({ key: "drug", items: tabs }) + "</div>";
  }

  var NAMES = { score: {}, consent: {} };
  function scoreName(id) { return NAMES.score[id] || id.toUpperCase(); }
  function consentName(id) { return NAMES.consent[id] || id.replace(/-/g, " "); }
  function setNames(kind, map) { NAMES[kind] = map || {}; }

  global.Drugs = { rankDrugs: rankDrugs, rankTopics: rankTopics, rowFor: rowFor, toolCard: toolCard, setNames: setNames, drugBody: drugBody, matchDrugs: matchDrugs, drugCard: drugCard, load: load, match: match, card: card,
    data: function () { return DATA; }, rootBody: rootBody, protocolsBody: protocolsBody, monographsBody: monographsBody, toolPage: toolPage,
    topicBody: topicBody, familyBody: familyBody, renderSearch: renderSearch, toolCount: function () { return Object.keys(TOOLS).length; }, titles: { protocols: PROTOCOLS, monographs: MONOGRAPHS }, _lk: lk };
})(window);
