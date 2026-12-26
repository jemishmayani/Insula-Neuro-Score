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
      d.clusterOf = {}; (d.clusters || []).forEach(function (c) { c.topics.forEach(function (id) { d.clusterOf[id] = c; }); });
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
      if (/^[\s-]*(V2|receptor|agonist|antagonist)/i.test(text.slice(at + word.length))) continue;   // the body's own hormone, not the medicine
      LINKED[id] = true;
      out += esc(text.slice(last, at)) + '<a class="xref" href="#/drugs/d/' + esc(id) + '" data-nav>' + esc(word) + "</a>";
      last = at + word.length;
    }
    return out + esc(text.slice(last));
  }
  function resetLinks() { LINKED = {}; }
  /* The words before a leading colon ("Before surgery: …") become a run-in head, so a list of points can be scanned. */
  function rich(text, self) {
    var html = lk(text, self), lead = /^[A-Z][^:.;]{2,42}:\s/.test(text), at = lead ? html.indexOf(": ") : -1;
    return at > 0 ? '<strong class="lead">' + html.slice(0, at) + "</strong> " + html.slice(at + 2).replace(/^[a-z]/, function (c) { return c.toUpperCase(); }) : html;
  }

  /* ---------------- shared pieces ---------------- */
  var ALERT_LABEL = { high_alert: "High-alert medicine", lasa: "Look-alike name", route: "Wrong-route danger", boxed: "Boxed warning", pregnancy: "Pregnancy risk", dose_unit: "Dose-unit confusion" };
  function alertChips(m) {
    if (!m.alerts || !m.alerts.length) return "";
    // one quiet indicator per drug, whatever the number of alerts; the full text of each opens on tap
    var one = m.alerts.length === 1, first = ALERT_LABEL[m.alerts[0].type] || "Alert";
    return '<div class="alert-chips">' + UI.AlertChip({ label: one ? first : m.alerts.length + " safety alerts", title: m.name + ": " + (one ? first.toLowerCase() : "safety alerts"),
      items: m.alerts.map(function (a) { return { label: one ? "" : ALERT_LABEL[a.type] || "Alert", text: a.text }; }) }) + "</div>";
  }
  function alertMark(m) {
    return m.alerts && m.alerts.length ? '<span class="alert-mark" title="Has safety alerts" aria-label="Has safety alerts">' + UI.icon("warning") + "</span>" : "";
  }
  function row(href, icon, title, sub, extra) {
    return '<li class="score-card"><a class="open" href="' + href + '" data-nav><span class="row-icon" aria-hidden="true">' + UI.icon(icon) +
      '</span><span class="text"><span class="title">' + esc(title) + (extra || "") + '</span><span class="sub">' + esc(sub) + "</span></span>" + UI.icon("chevron", "chev") + "</a></li>";
  }
  function cap(s) { return s ? s.charAt(0).toUpperCase() + s.slice(1) : ""; }
  function topicRest(t) { return cap(t.title.split(":").slice(1).join(":").trim()); }   // "Status epilepticus: drug doses by stage" → "Drug doses by stage"
  function card(t) { return row("#/drugs/t/" + t.id, "guide", topicShort(t), topicRest(t) || t.summary); }
  function drugCard(m) { return row("#/drugs/d/" + m.id, "pill", m.name, m["class"] + (m.synonyms && m.synonyms.length ? " · " + m.synonyms.slice(0, 2).join(", ") : ""), alertMark(m)); }
  function toolCard(id) { var t = TOOLS[id]; return row("#/drugs/c/" + id, "calculate", t.title, t.sub); }
  function chip(href, label) { return '<a class="chip-link" href="' + href + '" data-nav>' + esc(label) + "</a>"; }
  function topicShort(t) { return t.title.split(":")[0]; }
  function note(txt) { return '<p class="drug-note">' + esc(txt) + "</p>"; }
  function searchBlock(what) {
    return UI.SearchBar({ id: "drug-search", placeholder: what === "protocols" ? "Search protocols" : "Search drugs", label: "Search drugs and protocols" }) + '<div id="drug-results" aria-live="polite"></div>';
  }

  /* ---------------- protocols: urgent first, then clinical themes (v0.36) ---------------- */
  /* Same list as content_src/drugs/clusters.py (a test compares them); kept here so Home can show it before the drug data loads. */
  var URGENT = [["status", "Status epilepticus", "seizure"], ["icp-tiers", "Raised ICP", "tbi"], ["ais-reperfusion", "Ischaemic stroke", "stroke"], ["ich-management", "Brain haemorrhage", "ich"],
    ["sah-management", "Subarachnoid haemorrhage", "sah"], ["tbi-initial", "Head injury", "skull"], ["sci-acute", "Spinal cord injury", "spine"], ["reversal", "Reverse anticoagulants", "flask"]];
  function urgentGrid() {
    return '<div class="urgent-grid">' + URGENT.map(function (u) {
      return '<a class="urgent-card" href="#/drugs/t/' + u[0] + '" data-nav><span class="urgent-i" aria-hidden="true">' + UI.icon(u[2]) + "</span><span>" + esc(u[1]) + "</span></a>"; }).join("") + "</div>";
  }
  function protocolsBody() {
    var tools = Object.keys(TOOLS);
    return searchBlock("protocols") + '<div id="page-body" class="acc-page">' +
      UI.Section({ id: "urgent", title: "Urgent", body: urgentGrid() }) +
      UI.Section({ id: "themes", title: "All protocols", action: '<span class="result-n">' + DATA.topics.length + "</span>", body: UI.AccGroup(DATA.clusters.map(function (c) {
        return UI.Acc("th-" + c.id, c.title, '<ul class="card-list">' + c.topics.map(function (id) { return card(DATA.byId[id]); }).join("") + "</ul>", false, c.topics.length, null, c.glyph); }).join(""), false) }) +
      UI.Section({ id: "drug-tools", title: "Dose calculators", body: '<ul class="card-list">' + tools.map(toolCard).join("") + "</ul>" }) +
      note("Drawn from the cited guidelines and product information. Pending pharmacist review. Follow your hospital protocol.") + "</div>";
  }

  /* ---------------- drugs: by class, under six heads or A to Z ---------------- */
  var FAM_GROUPS = [["Brain and nerves", ["antiseizure", "migraine", "neurodegen", "neuropathic", "neuroimmunology", "immuno", "ms_dmt", "mnd", "mood", "delirium", "wakefulness", "wilson", "vitamins"]],
    ["Theatre and critical care", ["sedation", "opioid", "analgesic", "local", "nmb", "osmotic", "fluids", "antidote"]],
    ["Heart, stroke and clotting", ["antiplatelets", "anticoag", "thrombolytic", "haemostasis", "vascular", "vasoactive", "lipid", "diuretics"]],
    ["Antimicrobials", ["penicillins", "cephalosporins", "carbapenems", "gram_positive", "aminoglycosides", "polymyxins", "macrolides", "tetracyclines", "quinolones", "other_antibacterials", "antifungals", "antivirals", "antitb", "antiparasitic"]],
    ["Stomach, bowel, bladder and bone", ["antiemetics", "acid", "laxatives", "bladder", "bone"]],
    ["Hormones and tumours", ["steroid", "neuroendo", "neuro_onc"]]];
  function famRow(f) { var n = f.drugs.filter(function (id) { return DATA.drugById[id]; }).length;
    return '<li class="score-card is-line"><a class="open" href="#/drugs/f/' + f.id + '" data-nav><span class="text"><span class="title">' + esc(f.title) + '</span></span><span class="line-n">' + n + "</span>" + UI.icon("chevron", "chev") + "</a></li>"; }
  function drugViews(on) {
    return '<nav class="segmented view-switch" aria-label="Drug list view">' + [["#/drugs", "By type", "type"], ["#/drugs/az", "A to Z", "az"]].map(function (v) {
      return '<a href="' + v[0] + '" data-nav data-replace' + (on === v[2] ? ' aria-current="page"' : "") + ">" + v[1] + "</a>"; }).join("") + "</nav>";
  }
  function monographsBody() {
    var seen = {}, groups = FAM_GROUPS.map(function (g) { return [g[0], g[1].map(function (id) { seen[id] = 1; return DATA.familyById[id]; }).filter(Boolean)]; });
    var rest = DATA.families.filter(function (f) { return !seen[f.id]; }); if (rest.length) groups.push(["Other", rest]);
    return searchBlock("drugs") + '<div id="page-body">' + drugViews("type") + '<div id="mono-families">' + groups.map(function (g) {
      return UI.Section({ id: "fam-" + g[0].toLowerCase().replace(/[^a-z]+/g, "-"), title: g[0], body: '<ul class="card-list">' + g[1].map(famRow).join("") + "</ul>" }); }).join("") + "</div>" +
      note(DATA.drugs.length + " drugs. Pending pharmacist review. Not a prescription: follow your hospital protocol.") + "</div>";
  }
  function azBody() {
    var by = {}, L = [];
    DATA.drugs.slice().sort(function (a, b) { return a.name.localeCompare(b.name); }).forEach(function (m) { var c = m.name.charAt(0).toUpperCase(); if (!by[c]) { by[c] = []; L.push(c); } by[c].push(m); });
    return searchBlock("drugs") + '<div id="page-body">' + drugViews("az") + UI.JumpBar(L.map(function (c) { return { id: "az-" + c, html: c }; }), false).replace('class="jumpbar"', 'class="jumpbar is-az"') +
      L.map(function (c) { return '<section class="az" id="az-' + c + '"><h3 class="group-h">' + c + '</h3><ul class="card-list">' + by[c].map(drugCard).join("") + "</ul></section>"; }).join("") + "</div>";
  }
  function familyBody(f) {
    var ds = f.drugs.map(function (id) { return DATA.drugById[id]; }).filter(Boolean).sort(function (a, b) { return a.name.localeCompare(b.name); });
    return searchBlock("drugs") + '<div id="page-body"><div class="section-head"><h2 class="section-title">' + esc(f.title) + '</h2><span class="line-n">' + ds.length + '</span></div><ul class="card-list" id="mono-list">' + ds.map(drugCard).join("") + "</ul></div>";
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
    var H = { meds: meds.length ? '<h3 class="sub-h group-h">Drugs</h3><ul class="card-list">' + meds.map(drugCard).join("") + "</ul>" : "",
      protos: hits.length || tools.length ? '<h3 class="sub-h group-h">Protocols and calculators</h3><ul class="card-list">' + hits.map(card).join("") + tools.map(toolCard).join("") + "</ul>" : "" };
    var first = /^#\/drugs\/(protocols|t|c)/.test(location.hash);   // the page's own kind comes first
    res.innerHTML = H.meds || H.protos ? (first ? H.protos + H.meds : H.meds + H.protos) :
      UI.EmptyState({ title: "Nothing found", message: "Try a drug name (mannitol, Keppra), a condition (status epilepticus) or a calculator (steroid)." });
  }

  /* ---------------- protocol pages ---------------- */
  function refs(t) {
    var order = [];
    function add(list) { (list || []).forEach(function (s) { if (order.indexOf(s) < 0) order.push(s); }); }
    t.points.forEach(function (p) { add(p.src); }); t.tables.forEach(function (tb) { add(tb.src); }); add(t.src);
    return order;
  }
  function cite(list, order) { return UI.Cite(list, order, DATA.sources); }
  function checkNote(txt) { return txt ? '<details class="drug-check"><summary>Point to verify</summary><p>' + esc(txt) + "</p></details>" : ""; }
  function table(tb, order) {
    LINKED = {};   // a table is read on its own: every drug it names is a link, even when the text above linked it already
    return '<figure class="drug-table' + (tb.cols.length >= 4 ? " is-stack" : "") + '"><figcaption>' + UI.Glue(esc(tb.title), cite(tb.src, order)) + '</figcaption><div class="table-scroll"><table><thead><tr>' +
      tb.cols.map(function (c) { return '<th scope="col">' + esc(c) + "</th>"; }).join("") + "</tr></thead><tbody>" +
      tb.rows.map(function (r) { return "<tr>" + r.map(function (c, i) { return i ? '<td data-label="' + esc(tb.cols[i]) + '">' + lk(c) + "</td>" : '<th scope="row">' + lk(c) + "</th>"; }).join("") + "</tr>"; }).join("") +
      "</tbody></table></div>" + (tb.note && !/^Pending pharmacist review\.?$/.test(tb.note) ? '<p class="field-help">' + esc(tb.note) + "</p>" : "") + checkNote(tb.check) + "</figure>";
  }
  function blk(title, body, cls, id) { return '<section class="blk' + (cls ? " " + cls : "") + '"' + (id ? ' id="' + id + '"' : "") + ">" + (title ? '<h3 class="blk-h">' + esc(title) + "</h3>" : "") + body + "</section>"; }
  function pending(txt) { return '<span class="rv"><span class="rv-dot" aria-hidden="true"></span>' + esc(txt) + "</span>"; }
  function topicBody(t) {
    resetLinks();
    var order = refs(t);
    var drugs = (t.drugs || []).map(function (id) { return DATA.drugById[id]; }).filter(Boolean);
    var cl = DATA.clusterOf[t.id], sibs = cl ? cl.topics.filter(function (id) { return id !== t.id; }) : [];
    var chips = function (ids, href, name) { return ids && ids.length ? '<div class="drug-chips">' + ids.map(function (id) { return chip(href + id, name(id)); }).join("") + "</div>" : ""; };
    var secs = acc("points", "Key points", '<ul class="acc-list is-points">' + t.points.map(function (p) { return "<li>" + UI.Glue(rich(p.text), cite(p.src, order)) + checkNote(p.check) + "</li>"; }).join("") + "</ul>", true) +
      (t.tables.length || t.tool ? acc("doses", "Doses and tables", t.tables.map(function (tb) { return table(tb, order); }).join("") +
        (t.tool ? '<div class="acc-part"><p class="acc-label">' + esc(TOOLS[t.tool].title) + "</p>" + toolHTML(t.tool, true) + '<p class="drug-cross"><a class="xref" href="#/drugs/c/' + esc(t.tool) + '" data-nav>Open the calculator on its own page</a></p></div>' : ""), true) : "") +
      (t.cautions.length ? acc("cautions", "Cautions", '<ul class="acc-list is-serious">' + t.cautions.map(function (c) { return "<li>" + rich(c) + "</li>"; }).join("") + "</ul>", true) : "") +
      (drugs.length ? acc("drugs", "Drugs in this protocol", '<div class="drug-chips">' + drugs.map(function (m) { return chip("#/drugs/d/" + m.id, m.name); }).join("") + "</div>", false, drugs.length) : "") +
      acc("related", "Related pages", labelled("Scores", chips(t.scores, "#/calculate/s/", scoreName)) + labelled("Consent", chips(t.consent, "#/consent/p/", consentName)) +
        labelled("More in " + (cl ? cl.title.charAt(0).toLowerCase() + cl.title.slice(1) : "this theme"), chips(sibs, "#/drugs/t/", function (id) { return topicShort(DATA.byId[id]); })), false) +
      acc("sources", "Sources", '<ol class="drug-sources">' + order.map(function (s) { return "<li>" + esc(DATA.sources[s]) + "</li>"; }).join("") + "</ol>" + note(DATA.disclaimer + " Not a prescription."), false, order.length);
    return '<div class="drug-topic proto acc-page">' + UI.PageHead({ cls: "mono-hero", kicker: "Protocol" + (cl ? " · " + cl.title : ""), title: topicShort(t), sub: topicRest(t), extra: '<p class="phead-lede">' + esc(t.summary) + "</p>",
        meta: "" }).replace("</header>", '<div class="phead-m">' + pending("Pending pharmacist review") + "<span>" + order.length + " source" + (order.length === 1 ? "" : "s") + "</span></div></header>") + UI.AccGroup(secs) + "</div>";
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
      if (!r.ok) { el.textContent = r.error; el.className = r.overKg ? "dose-res" : "dose-res is-error"; return; }   // a children's rule above its weight limit points to the adult dose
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
  function indications(m) {
    return '<div class="ind-groups">' + (m.indications || []).map(function (g) {
      return '<div class="ind-group"><p class="mono-label">' + esc(g.area) + '</p><ul class="ind-list">' + g.items.map(function (x) {
        return "<li><span class=\"ind-text\">" + lk(x.text, m.id) + "</span>" + (x.note ? '<span class="ind-note">' + esc(x.note) + "</span>" : "") + "</li>";
      }).join("") + "</ul></div>";
    }).join("") + "</div>";
  }
  function topicChips(m) { return m.topics.map(function (id) { var t = DATA.byId[id]; return t ? chip("#/drugs/t/" + id, topicShort(t)) : ""; }).join(""); }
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
  /* ---------------- full drug page (v0.30) ----------------
     One tinted summary, then folding sections in a fixed order, like a printed drug reference: indications across all
     specialties, adult dosing by indication and route, children, kidney and liver, pregnancy and breastfeeding, how it works, side effects, interactions,
     contraindications and warnings, how to give it, monitoring, related pages and sources.
     The page text loads from content/drug-pages/<id>.json when the drug is opened. Indications and adult dosing start open. */
  var PAGES = {};
  function loadPage(id, loadJSON) {
    if (PAGES[id]) return Promise.resolve(PAGES[id]);
    return loadJSON("content/drug-pages/" + encodeURIComponent(id) + ".json").then(function (p) { PAGES[id] = p; return p; });
  }
  function page(id) { return PAGES[id] || null; }
  function bullets(items, self, cls) { return items && items.length ? '<ul class="acc-list' + (cls ? " " + cls : "") + '">' + items.map(function (x) { return "<li>" + lk(x, self) + "</li>"; }).join("") + "</ul>" : ""; }
  function doseTree(blocks, self) {
    return blocks.map(function (b) {
      return '<div class="dz"><h4 class="dz-for">' + lk(b["for"], self) + "</h4>" + b.routes.map(function (r) {
        return '<div class="dz-route"><p class="dz-r">' + esc(r.route) + "</p>" + bullets(r.lines, self) + "</div>";
      }).join("") + "</div>";
    }).join("");
  }
  function labelled(label, body) { return body ? '<div class="acc-part"><p class="acc-label">' + esc(label) + "</p>" + body + "</div>" : ""; }
  function acc(id, title, body, open, count) { return UI.Acc(id, title, body, open, count); }
  function drugBody(m) {
    resetLinks();
    var pg = PAGES[m.id], fam = DATA.familyById[m.family], self = m.id;
    var status = m.status === "verified" ? '<span class="status-pill is-ok">Verified</span>' : '<span class="status-pill"><span class="rv-dot" aria-hidden="true"></span>Pending review</span>';
    var head = UI.PageHead({ cls: "mono-hero", kicker: "Drug" + (fam ? " · " + fam.title : ""), title: m.name, sub: m["class"] + (m.synonyms && m.synonyms.length ? " · also " + m.synonyms.slice(0, 3).join(", ") : ""),
      meta: status, extra: alertChips(m) });
    if (!pg) return '<div class="drug-topic mono">' + head + UI.LoadingState({ message: "Loading…", rows: 4 }) + "</div>";
    var refs = pg.refs.concat(m.refs || []).filter(function (x, i, a) { return a.indexOf(x) === i && DATA.sources[x]; });
    var proto = topicChips(m);
    var secs = [
      acc("uses", "Indications", indications(m), true),
      acc("adult", "Adult dosage", (proto ? '<p class="acc-see">Used in: ' + m.topics.map(function (id) { var t = DATA.byId[id]; return t ? '<a class="xref" href="#/drugs/t/' + esc(id) + '" data-nav>' + esc(topicShort(t)) + "</a>" : ""; }).join(", ") + "</p>" : "") + doseTree(pg.adult, self), true),
      acc("paeds", "Children's dosage", (pg.paeds_note ? '<p class="acc-note">' + esc(pg.paeds_note) + "</p>" : "") + doseTree(pg.paeds || [], self)),
      m.calc && m.calc.length ? acc("calc", "Weight-based dose", '<div class="mono-sec">' + helperBody(m) + "</div>") : "",
      acc("organ", "Kidney and liver", labelled("Kidney impairment", bullets(pg.renal, self)) + labelled("Liver impairment", bullets(pg.hepatic, self))),
      acc("preg", "Pregnancy and breastfeeding", labelled("Pregnancy", bullets(pg.pregnancy, self)) + labelled("Breastfeeding", bullets(pg.lactation, self))),
      acc("moa", "How it works", '<p class="acc-p">' + lk(pg.moa, self) + "</p>" + (m.pk && m.pk.length ? labelled("Pharmacokinetics", pairs(m.pk, "", self)) : "")),
      acc("ae", "Side effects", labelled("Common", bullets(pg.adverse.common, self)) + labelled("Serious", bullets(pg.adverse.serious, self, "is-serious"))),
      acc("inter", "Interactions", bullets(pg.interactions, self)),
      acc("warn", "Contraindications and warnings", labelled("Boxed warning", bullets(pg.boxed, self)) +
        labelled("Do not use", bullets(pg.contra, self)) + labelled("Use with care", bullets(pg.cautions, self))),
      acc("admin", "How to give it", bullets(pg.admin, self)),
      acc("monitor", "Monitoring", bullets(pg.monitor, self)),
      acc("related", "Related", related(m)),
      acc("verify", "Points to verify", bullets(pg.check, self)),
      acc("sources", "Sources", '<ol class="drug-sources">' + refs.map(function (s) { return "<li>" + esc(DATA.sources[s]) + "</li>"; }).join("") + "</ol>" +
        note(DATA.disclaimer + " Not a prescription. " + (m.status === "verified" ? "Reviewed." : "Pending pharmacist and clinician review.")))
    ].join("");
    return '<div class="drug-topic mono drug-page">' + head + '<div class="drug-summary">' + lk(pg.summary, self) + "</div>" +
      UI.AccGroup(secs) + "</div>";
  }
  document.addEventListener("click", function (ev) {
    var b = ev.target.closest && ev.target.closest('[data-act="acc-all"]'); if (!b) return;
    var open = b.getAttribute("aria-pressed") !== "true", root = b.closest(".drug-page, .acc-page") || document;
    root.querySelectorAll("details.acc").forEach(function (d) { d.open = open; });
    b.setAttribute("aria-pressed", open ? "true" : "false"); b.textContent = open ? "Collapse all" : "Expand all";
  });

  var NAMES = { score: {}, consent: {} };
  function scoreName(id) { return NAMES.score[id] || id.toUpperCase(); }
  function consentName(id) { return NAMES.consent[id] || id.replace(/-/g, " "); }
  function setNames(kind, map) { NAMES[kind] = map || {}; }

  global.Drugs = { loadPage: loadPage, page: page, acc: acc, azBody: azBody, urgentGrid: urgentGrid, urgent: URGENT, topicShort: topicShort, rankDrugs: rankDrugs, rankTopics: rankTopics, rowFor: rowFor, toolCard: toolCard, setNames: setNames, drugBody: drugBody, matchDrugs: matchDrugs, drugCard: drugCard, load: load, match: match, card: card,
    data: function () { return DATA; }, protocolsBody: protocolsBody, monographsBody: monographsBody, toolPage: toolPage,
    topicBody: topicBody, familyBody: familyBody, renderSearch: renderSearch, toolCount: function () { return Object.keys(TOOLS).length; }, titles: { protocols: PROTOCOLS, monographs: MONOGRAPHS }, _lk: lk };
})(window);
