/* =========================================================================
   Insula Neuro Score — note collections: Exam & viva, and the Library
   One module, two sets of content (make() at the end):
   Exam     content/exam.json: specialties → the protocols, medicines and scores most asked in vivas, and revision notes.
   Library  content/library.json: clinical examination, landmark trials, guidelines, laboratory and theatre guides, comparisons, patient leaflets.
   A page is an article with its own headings and drawings, then links, points to verify and sources, folded.
   Built by content_src/exam/build_exam.py and content_src/library/build_library.py. Nothing is stored.
   ========================================================================= */
(function (global) {
  "use strict";
  var UI = global.UI, esc = UI.esc;
  function make(C) {
  var DATA = null, LOADING = null, NAMES = { scores: {}, drugs: {}, protocols: {}, consent: {} };
  var GLYPH = { neurology: "neurology", neurosurgery: "tbi", neuroanaesthesia: "consciousness", neurocritical: "icu" };

  function load(loadJSON) {
    if (DATA) return Promise.resolve(DATA);
    if (!LOADING) LOADING = loadJSON(C.file).then(function (d) {
      if (!d || !Array.isArray(d.topics) || !Array.isArray(d.specialties)) throw new Error("Exam topics format is invalid");
      d.byId = {}; d.topics.forEach(function (t) { d.byId[t.id] = t; });
      d.specById = {}; d.specialties.forEach(function (s) { d.specById[s.id] = s; });
      d.sources = d.sources || {};
      d.topics.forEach(function (t) { global.Find.learn(t.title + " " + t.area + " " + (t.keywords || []).join(" ")); });
      DATA = d; return d;
    }).catch(function (e) { LOADING = null; throw e; });
    return LOADING;
  }
  function topicsIn(spec) { return DATA.topics.filter(function (t) { return t.specialty === spec; }); }
  /** names of linked items, set by the app from the catalogue, drugs and consent data that are loaded */
  function setNames(kind, map) { NAMES[kind] = map || {}; }

  function row(t, withSpec) {
    var sub = (withSpec && DATA.specById[t.specialty] ? DATA.specById[t.specialty].name + " · " : "") + t.summary;
    return '<li class="score-card"><a class="open" href="' + C.base + '/t/' + esc(t.id) + '" data-nav><span class="row-icon" aria-hidden="true">' + UI.icon((DATA.specById[t.specialty] || {}).icon || C.icon) +
      '</span><span class="text"><span class="title">' + esc(t.title) + '</span><span class="sub">' + esc(sub) + "</span></span>" + UI.icon("chevron", "chev") + "</a></li>";
  }
  function blk(title, body, cls) { return '<section class="blk' + (cls ? " " + cls : "") + '">' + (title ? '<h3 class="blk-h">' + esc(title) + "</h3>" : "") + body + "</section>"; }
  function pending(txt) { return '<span class="rv"><span class="rv-dot" aria-hidden="true"></span>' + esc(txt) + "</span>"; }
  function note(txt) { return '<p class="drug-note">' + esc(txt) + "</p>"; }
  function searchBlock() {
    return UI.SearchBar({ id: C.search, placeholder: C.searchText, label: C.searchLabel }) + '<div id="' + C.results + '" aria-live="polite"></div>';
  }

  /* ---------------- lists ---------------- */
  function rootBody() {
    var cards = DATA.specialties.map(function (s) {
      var e = s.essentials || {}, n = (e.protocols || []).length + (e.drugs || []).length;
      return UI.CategoryCard({ category: { id: s.id, name: s.name, glyph: s.glyph || GLYPH[s.id] || "guide", description: n ? "Most-asked protocols, medicines and scores, and revision notes" : s.blurb },
        href: C.base + "/s/" + s.id, count: topicsIn(s.id).length, noun: s.noun || "note" });
    }).join("");
    return searchBlock() + '<div id="page-body"><p class="lede">' + C.lede + '</p>' +
      (DATA.specialties.length ? UI.Section({ id: C.key + "-specs", title: C.group, body: '<div class="category-grid">' + cards + "</div>" })
        : '<div class="section">' + UI.EmptyState({ icon: "viva", title: "No topics yet", message: "Exam topics will appear here." }) + "</div>") +
      note(DATA.disclaimer) + "</div>";
  }
  var LINK = { protocols: function (id) { return "#/drugs/t/" + id; }, drugs: function (id) { return "#/drugs/d/" + id; }, scores: function (id) { return "#/guide/s/" + id; } };
  function rankList(kind, ids) {
    return '<ol class="rank-list rank-' + kind + '">' + ids.map(function (id, i) {
      return '<li><a class="rank-row" href="' + LINK[kind](id) + '" data-nav><span class="rank-n">' + (i + 1) + '</span><span class="rank-t">' +
        esc(NAMES[kind][id] || id.replace(/-/g, " ")) + "</span>" + UI.icon("chevron", "chev") + "</a></li>";
    }).join("") + "</ol>";
  }
  function specialtyBody(sp) {
    var ts = topicsIn(sp.id), areas = sp.areas && sp.areas.length ? sp.areas.slice() : [], e = sp.essentials || {};
    ts.forEach(function (t) { if (areas.indexOf(t.area) < 0) areas.push(t.area); });
    var secs = [["protocols", "Protocols asked most"], ["drugs", "Medicines asked most"], ["scores", "Scores and grades asked most"]].map(function (k, i) {
      return (e[k[0]] || []).length ? UI.Acc("viva-" + k[0], k[1], rankList(k[0], e[k[0]]), i === 0, e[k[0]].length) : "";
    }).join("");
    var notes = areas.map(function (a, i) {
      var in_ = ts.filter(function (t) { return t.area === a; });
      return in_.length ? UI.Acc("area-" + i, a, '<ul class="card-list exam-list">' + in_.map(function (t) { return row(t); }).join("") + "</ul>", areas.length === 1 || !!sp.open && i === 0, in_.length) : "";
    }).join("");
    return '<div class="acc-page exam-spec">' + UI.PageHead({ title: sp.name, sub: sp.blurb, meta: "<span>" + ts.length + " " + (sp.noun || "revision note") + (ts.length === 1 ? "" : "s") + "</span>" }) +
      searchBlock() + '<div id="page-body">' +
      (secs ? '<h3 class="sub-h group-h">Most asked in vivas</h3>' + UI.AccGroup(secs, false) + (DATA.essentials_note ? note(DATA.essentials_note) : "") : "") +
      (ts.length && !secs && areas.length === 1 ? UI.CardList(ts.map(function (t) { return row(t); }), sp.name) :   // one group: a plain list, no fold to open
       ts.length ? (secs ? '<h3 class="sub-h group-h">Revision notes</h3>' : "") + UI.AccGroup(notes, !!secs) : (secs ? "" : UI.EmptyState({ icon: "viva", title: "No topics yet", message: "Topics for " + sp.name + " will appear here." }))) +
      "</div></div>";
  }

  /* ---------------- note page ---------------- */
  var REL = [["scores", "Scores", function (id) { return "#/guide/s/" + id; }], ["drugs", "Drugs", function (id) { return "#/drugs/d/" + id; }],
             ["protocols", "Protocols", function (id) { return "#/drugs/t/" + id; }], ["consent", "Consent", function (id) { return "#/consent/p/" + id; }],
             ["library", "Library", function (id) { return "#/library/t/" + id; }], ["exam", "Exam notes", function (id) { return "#/exam/t/" + id; }]];
  function related(t) {
    var r = t.related || {}, rows = REL.filter(function (k) { return (r[k[0]] || []).length; }).map(function (k) {
      return '<div class="exam-rel"><span class="exam-rel-k">' + k[1] + '</span><div class="drug-chips">' + r[k[0]].map(function (id) {
        return '<a class="chip-link" href="' + k[2](id) + '" data-nav>' + esc((NAMES[k[0]] || {})[id] || id.replace(/-/g, " ")) + "</a>"; }).join("") + "</div></div>";
    });
    return rows.join("");
  }
  /* ---- a leaflet: one language at a time, to read with the patient, share or print ---- */
  var LANGS = [["en", "English"], ["hi", "हिन्दी"], ["mr", "मराठी"], ["gu", "ગુજરાતી"]];
  function leafParts(t) {   // {intro: [blocks], en: {title, body}, …}: each language starts at its heading "हिन्दी | title"
    var out = { intro: [] }, at = null;
    t.body.forEach(function (b) {
      if (b.h) { var p = b.h.split(" | "), l = LANGS.filter(function (x) { return x[1] === p[0]; })[0]; if (l) { at = out[l[0]] = { title: p[1], body: [] }; return; } }
      (at ? at.body : out.intro).push(b);
    });
    return out;
  }
  function leafLang() { var c = global.Store.get().consentLang; return LANGS.some(function (l) { return l[0] === c; }) ? c : "en"; }   // the same "language for the patient" as Consent
  function leafSheet(p, code) { return '<article class="leaf" lang="' + code + '"><h3 class="leaf-t">' + esc(p[code].title) + "</h3>" + UI.Article({ body: p[code].body, order: [], sources: {} }) + "</article>"; }
  function leaflet(t) {
    var p = leafParts(t), lc = leafLang();
    return '<div class="leaflet" data-leaf="' + esc(t.id) + '"><p class="leaf-note">' + esc(UI.articleText(p.intro)) + '</p><div class="segmented leaf-langs" role="group" aria-label="Language for the patient">' + LANGS.map(function (l) {
      return '<button type="button" lang="' + l[0] + '" data-leaf-lang="' + l[0] + '" aria-pressed="' + (l[0] === lc) + '">' + l[1] + "</button>"; }).join("") + '</div><div class="leaf-host">' + leafSheet(p, lc) + "</div>" +
      '<div class="btn-row">' + UI.SecondaryButton({ label: "Share", icon: "share", act: "leaf-share" }) + UI.SecondaryButton({ label: "Print / PDF", icon: "print", act: "leaf-print" }) + "</div></div>";
  }
  function leafClick(b) {
    var host = b.closest(".leaflet"), t = DATA && DATA.byId[host.dataset.leaf]; if (!t) return;
    var p = leafParts(t), code = b.dataset.leafLang, st = global.Store.get();
    if (code) {
      global.Store.update(function (x) { x.consentLang = code; return x; });
      host.querySelector(".leaf-host").innerHTML = leafSheet(p, code);
      host.querySelectorAll("[data-leaf-lang]").forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
      return;
    }
    code = leafLang(); var L = p[code], line = function (x) { return x.map(function (s) { return s[0]; }).join(" "); };
    if (b.dataset.act === "leaf-share") UI.shareText(L.title + "\n\n" + L.body.map(function (x) { return x.p ? line(x.p) : (x.ul || []).map(function (i) { return "• " + line(i); }).join("\n"); }).join("\n\n"), function (ok) { b.querySelector("span").textContent = ok ? "Copied" : "Copy failed"; });
    else {
      var hosp = st.defaultHospital, letter = hosp && st.hospitalHeaders[hosp];
      UI.printHTML('<article class="print-sheet leaf-sheet" lang="' + code + '">' + (letter ? '<header class="ps-letter"><img src="' + letter + '" alt=""></header>' : hosp ? '<p class="doc-hosp">' + esc(hosp) + "</p>" : "") + '<h1 class="ps-title">' + esc(L.title) + "</h1>" +
        L.body.map(function (x) { return x.p ? "<p>" + esc(line(x.p)) + "</p>" : "<ul>" + (x.ul || []).map(function (i) { return "<li>" + esc(line(i)) + "</li>"; }).join("") + "</ul>"; }).join("") + "</article>", t.title);
    }
  }
  if (C.leaflet) document.addEventListener("click", function (ev) { var b = ev.target.closest && ev.target.closest(".leaflet [data-leaf-lang], .leaflet [data-act^='leaf-']"); if (b) leafClick(b); });
  function topicBody(t) {
    var sp = DATA.specById[t.specialty] || { name: "" }, ver = t.verify || [];
    var secs = UI.Acc("related", "Related in the app", related(t)) +
      (ver.length ? UI.Acc("verify", "Points to verify", '<ul class="acc-list">' + ver.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>", false, ver.length) : "") +
      UI.Acc("sources", "Sources", '<ol class="drug-sources">' + t.src.map(function (s) { return "<li>" + esc(DATA.sources[s] || s) + "</li>"; }).join("") + "</ol>" + note(DATA.disclaimer), false, t.src.length);
    return '<div class="drug-topic exam-topic acc-page art-page">' + UI.PageHead({ cls: "mono-hero", kicker: sp.name + ((sp.areas || []).length === 1 ? "" : " · " + t.area), title: t.title, sub: t.summary,
        meta: pending("Pending clinical review") + "<span>" + t.src.length + " source" + (t.src.length === 1 ? "" : "s") + "</span>" }) +
      (C.leaflet && t.specialty === "patients" ? leaflet(t) : UI.ArticleJumps(t.body) + UI.Article(Object.assign({ body: t.body, order: t.src, sources: DATA.sources, live: C.live && C.live(t) }, global.Drugs && global.Drugs.linker() || {}))) + '<div class="art-end">' + UI.AccGroup(secs, false) + "</div></div>";
  }

  /* ---------------- search (app-wide and inside this section) ---------------- */
  function hay(t) {
    if (!t._hay) t._hay = (t.summary + " | " + UI.articleText(t.body)).toLowerCase();
    return t._hay;
  }
  /** Same scale as the other kinds: 0 exact title, 1 starts with, 2 a word starts with, 3 title contains, 4 keyword,
      5 area, 6 keyword contains, 7 summary, 8 anywhere. Two-letter queries match titles and keywords only. */
  function rank0(q, spec) {
    q = String(q || "").trim().toLowerCase(); if (!q || !DATA) return [];
    var short = q.length < 3, out = [];
    DATA.topics.forEach(function (t) {
      if (spec && t.specialty !== spec) return;
      var n = t.title.toLowerCase(), r = n === q ? 0 : n.indexOf(q) === 0 ? 1 : (n.indexOf(" " + q) >= 0 || n.indexOf("(" + q) >= 0) ? 2 : n.indexOf(q) >= 0 ? 3 : 99;
      (t.keywords || []).forEach(function (k) { k = String(k).toLowerCase(); r = Math.min(r, k === q || k.indexOf(q) === 0 ? 4 : k.indexOf(q) >= 0 ? 6 : 99); });
      if (r === 99 && t.area.toLowerCase().indexOf(q) >= 0) r = 5;
      if (r === 99 && !short && t.summary.toLowerCase().indexOf(q) >= 0) r = 7;
      if (r === 99 && !short && hay(t).indexOf(q) >= 0) r = 8;
      if (r < 99 && !(short && r !== 0 && r !== 1 && r !== 2 && r !== 4)) out.push({ item: t, r: r });
    });
    return out.sort(function (a, b) { return a.r - b.r || a.item.title.localeCompare(b.item.title); });
  }
  var rank = global.Find.wrap(rank0);
  function renderSearch(q, spec) {
    var res = document.getElementById(C.results), body = document.getElementById("page-body"), clear = document.querySelector(".searchbar .clear");
    if (clear) clear.hidden = !q;
    if (!res) return;
    if (!String(q || "").trim()) { res.innerHTML = ""; if (body) body.hidden = false; return; }
    var hits = rank(q, spec); if (body) body.hidden = true;
    res.innerHTML = UI.Section({ id: C.key + "-hits", title: hits.length + " topic" + (hits.length === 1 ? "" : "s"),
      body: hits.length ? UI.CardList(hits.map(function (h) { return row(h.item, !spec); }), "Exam topics found")
        : UI.EmptyState({ icon: "search", title: "No matching topics", message: C.hint }) });
  }

  return { load: load, data: function () { return DATA; }, setNames: setNames, rootBody: rootBody, specialtyBody: specialtyBody, topicBody: topicBody,
    row: row, rank: rank, renderSearch: renderSearch, cfg: C };
  }
  global.Exam = make({ key: "exam", file: "content/exam.json", base: "#/exam", icon: "viva", title: "Exam & viva", group: "Specialties", search: "exam-search", results: "exam-results",
    searchText: "Search revision notes", searchLabel: "Search exam revision notes", lede: "The protocols, medicines and scores examiners ask about most, and short revision notes.",
    hint: "Try a condition (status epilepticus), a test (nerve conduction) or a drug (mannitol)." });
  /* Unit converter on the Library page: two boxes, either one can be typed in. Nothing is kept. */
  var CONV = [["Glucose", "mg/dL", "mmol/L", 0.0555], ["Creatinine", "mg/dL", "micromol/L", 88.4], ["Urea nitrogen (BUN) to urea", "mg/dL", "mmol/L", 0.357], ["Urea", "mg/dL", "mmol/L", 0.1665], ["Calcium", "mg/dL", "mmol/L", 0.2495], ["Magnesium", "mg/dL", "mmol/L", 0.4114], ["Phosphate", "mg/dL", "mmol/L", 0.3229],
    ["Bilirubin", "mg/dL", "micromol/L", 17.1], ["Lactate", "mg/dL", "mmol/L", 0.111], ["Cholesterol", "mg/dL", "mmol/L", 0.02586], ["Cortisol", "mcg/dL", "nmol/L", 27.59], ["Vitamin B12", "pg/mL", "pmol/L", 0.7378], ["Phenytoin", "mg/L", "micromol/L", 3.964], ["Valproate", "mg/L", "micromol/L", 6.934], ["Gas pressure (PaCO2, PaO2)", "mmHg", "kPa", 0.1333],
    ["Haemoglobin", "g/dL", "g/L", 10], ["Haemoglobin, in mmol/L", "g/dL", "mmol/L", 0.6206], ["Albumin", "g/dL", "g/L", 10], ["Brain or CSF pressure", "cm of water", "mmHg", 0.7356],
    ["Temperature", "°F", "°C", 5 / 9, -160 / 9], ["Weight", "lb", "kg", 0.4536], ["Height or length", "in", "cm", 2.54], ["Energy", "kcal", "kJ", 4.184]];   // [name, from, to, multiply by, then add]
  function convertHTML() {
    var box = function (k, u) { return '<div class="inf-f"><label for="cv-' + k + '" data-cvu="' + k + '">' + u + '</label><div class="input-shell"><input id="cv-' + k + '" data-cv="' + k + '" type="text" inputmode="decimal" autocomplete="off"></div></div>'; };
    return '<div class="inf cv"><div class="inf-f"><label for="cv-t">What to convert</label><select id="cv-t" class="inf-drug" data-cv="t">' + CONV.map(function (c, i) { return '<option value="' + i + '">' + esc(c[0]) + "</option>"; }).join("") + '</select></div><div class="inf-grid">' + box("a", CONV[0][1]) + box("b", CONV[0][2]) + "</div></div>";
  }
  function convertRun(from) {
    var I = global.InfusionCalc, $ = function (id) { return document.getElementById(id); }, c = CONV[Number($("cv-t").value)], src = $("cv-" + from), dst = $("cv-" + (from === "a" ? "b" : "a")), n = I.num(src.value);
    dst.value = n >= 0 ? I.fmt(from === "a" ? n * c[3] + (c[4] || 0) : (n - (c[4] || 0)) / c[3]) : "";
  }
  document.addEventListener("input", function (ev) { var k = ev.target && ev.target.dataset && ev.target.dataset.cv; if (k === "a" || k === "b") convertRun(k); });
  document.addEventListener("change", function (ev) { if (!ev.target || !ev.target.dataset || ev.target.dataset.cv !== "t") return; var c = CONV[Number(ev.target.value)];
    document.querySelector('[data-cvu="a"]').textContent = c[1]; document.querySelector('[data-cvu="b"]').textContent = c[2]; document.getElementById("cv-b").value = ""; if (document.getElementById("cv-a").value) convertRun("a"); });
  /* Which unit system shows first: the switch on a page with values in two units. The choice is saved (Settings, Appearance). */
  document.addEventListener("click", function (ev) {
    var b = ev.target.closest && ev.target.closest("[data-units-set]"); if (!b) return;
    var u = b.dataset.unitsSet; global.Store.update(function (s) { s.units = u; return s; });
    document.documentElement.setAttribute("data-units", u);
    b.parentNode.querySelectorAll("[data-units-set]").forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
  });
  /* Body size from height and weight, on the Body formulas page. Adults; nothing is kept. */
  function bodySize(cm, kg, sex) {
    var ibw = (sex === "f" ? 45.5 : 50) + 0.91 * (cm - 152.4);
    return { bmi: kg / Math.pow(cm / 100, 2), bsa: Math.sqrt(cm * kg / 3600), ibw: cm >= 152.4 ? ibw : NaN, adj: cm >= 152.4 && kg > ibw ? ibw + 0.4 * (kg - ibw) : NaN };
  }
  function bodyHTML() {
    var box = function (k, l) { return '<div class="inf-f"><label for="bs-' + k + '">' + l + '</label><div class="input-shell"><input id="bs-' + k + '" data-bs="' + k + '" type="text" inputmode="decimal" autocomplete="off"></div></div>'; };
    return '<div class="inf cv" id="body-size"><div class="inf-grid">' + box("cm", "Height, cm") + box("kg", "Weight, kg") + '</div><div class="segmented" role="group" aria-label="Sex, for ideal weight"><button type="button" data-bs-sex="m" aria-pressed="true">Man</button><button type="button" data-bs-sex="f" aria-pressed="false">Woman</button></div>' +
      '<div id="bs-out" aria-live="polite"><p class="field-help">Adults. Type the height and weight. Nothing is saved.</p></div></div>';
  }
  function bodyRun() {
    var I = global.InfusionCalc, v = function (k) { return I.num(document.getElementById("bs-" + k).value); }, cm = v("cm"), kg = v("kg"), out = document.getElementById("bs-out");
    if (!(cm > 0 && kg > 0)) { out.innerHTML = '<p class="field-help">Adults. Type the height and weight. Nothing is saved.</p>'; return; }
    if (cm < 120 || cm > 250 || kg < 25 || kg > 350) { out.innerHTML = '<p class="field-help">Check the numbers: height 120 to 250 cm, weight 25 to 350 kg.</p>'; return; }
    var r = bodySize(cm, kg, document.querySelector('[data-bs-sex="f"]').getAttribute("aria-pressed") === "true" ? "f" : "m"), row = function (l, x) { return "<div><dt>" + l + "</dt><dd>" + x + "</dd></div>"; };
    out.innerHTML = '<dl class="bs-list">' + row("Body mass index", r.bmi.toFixed(1) + " kg/m²") + row("Surface area", r.bsa.toFixed(2) + " m²") +
      row("Ideal (predicted) weight", isNaN(r.ibw) ? "Not valid under 152 cm" : r.ibw.toFixed(1) + " kg") + (isNaN(r.adj) ? "" : row("Adjusted weight", r.adj.toFixed(1) + " kg")) +
      (isNaN(r.ibw) ? "" : row("Tidal volume at 6 to 8 mL/kg", Math.round(r.ibw * 6) + " to " + Math.round(r.ibw * 8) + " mL")) + "</dl>";
  }
  document.addEventListener("input", function (ev) { if (ev.target && ev.target.dataset && ev.target.dataset.bs) bodyRun(); });
  document.addEventListener("click", function (ev) { var b = ev.target.closest && ev.target.closest("[data-bs-sex]"); if (!b) return;
    b.parentNode.querySelectorAll("button").forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); }); bodyRun(); });
  global.Library = make({ leaflet: true, bodySize: bodySize, live: function (t) { return { convert: t.id === "lab-convert" ? convertHTML() : "", body: t.id === "num-formulas" ? bodyHTML() : "", units: UI.UnitSwitch() }; }, conv: CONV, key: "library", file: "content/library.json", base: "#/library", icon: "library", title: "Library", group: "Sections", search: "library-search", results: "library-results",
    searchText: "Search the library", searchLabel: "Search the library", lede: "How to examine, what the trials showed, and the reference tables you look up on a ward round.",
    hint: "Try a sign (Babinski), a nerve (ulnar), a trial (DECRA) or an organism (Pseudomonas)." });
})(window);
