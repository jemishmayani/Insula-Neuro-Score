/* =========================================================================
   Insula Neuro Score — Consent guide
   Sub-specialties → procedures (grouped, related variants together) → procedure page:
   what to explain, complications in the chosen language, points to remember, and
   "How to put this on paper" with fill-in details, a live preview, Copy text and Print / PDF,
   and a Refusal of treatment / LAMA record built on the same principles.
   Content: content/consent.json. Languages come from its registry.
   Details typed into the form (names, side) live only in memory for this session:
   they are never written to device storage.
   ========================================================================= */
(function (global) {
  "use strict";
  var UI = global.UI, esc = UI.esc;
  var DATA = null, LOADING = null, FORMS = {};

  function load(loadJSON) {
    if (DATA) return Promise.resolve(DATA);
    if (!LOADING) LOADING = loadJSON("content/consent.json").then(function (d) {
      if (!d || !Array.isArray(d.procedures) || !Array.isArray(d.languages)) throw new Error("Consent content format is invalid");
      d.byId = {}; d.procedures.forEach(function (p) { d.byId[p.id] = p; });
      d.specById = {}; d.specialties.forEach(function (s) { d.specById[s.id] = s; });
      d.groupOf = {}; d.specialties.forEach(function (s) { (s.groups || []).forEach(function (g) { g.members.forEach(function (m) { d.groupOf[m] = g; }); }); });
      d.procedures.forEach(function (p) { global.Find.learn(p.name + " " + p.aliases.join(" ")); });
      DATA = d; return d;
    }).catch(function (e) { LOADING = null; throw e; });
    return LOADING;
  }
  function langOf(code) { return DATA.languages.filter(function (l) { return l.code === code; })[0] || DATA.languages[0]; }
  /* Languages switched on in Settings (at least one always stays on). */
  function enabledLangs(store) {
    var off = (store && store.get().consentLangsOff) || [];
    var on = DATA.languages.filter(function (l) { return off.indexOf(l.code) < 0; });
    return on.length ? on : DATA.languages.slice(0, 1);
  }
  function currentLang(store) {
    var on = enabledLangs(store), lc = langOf(store.get().consentLang).code;
    return on.some(function (l) { return l.code === lc; }) ? lc : on[0].code;
  }
  function tx(obj, lc) { var v = obj && obj[lc]; return v ? { text: v, fallback: false } : { text: obj ? obj.en : "", fallback: lc !== "en" }; }
  function inLang(text, lc, cls) { return '<span lang="' + esc(lc) + '"' + (cls ? ' class="' + cls + '"' : "") + ">" + esc(text) + "</span>"; }
  function procsIn(spec) { return DATA.procedures.filter(function (p) { return p.specialty === spec; }); }

  /* Language toggle: the app's sliding toggle (only the languages switched on in Settings). */
  function langPicker(lc, store) {
    var on = enabledLangs(store);
    if (on.length < 2) return '<div class="cs-lang"><span class="cs-lang-label">Language for the patient: <b lang="' + esc(on[0].code) + '">' + esc(on[0].native) + "</b></span></div>";
    return '<div class="cs-lang"><span class="cs-lang-label" id="cs-lang-l">Language for the patient</span>' +
      '<div class="segmented cs-lang-seg" role="group" aria-labelledby="cs-lang-l">' + on.map(function (l) {
        return '<button type="button" data-act="consent-lang" data-value="' + esc(l.code) + '" aria-pressed="' + (l.code === lc) + '" lang="' + esc(l.code) + '"' +
          (l.code !== "en" ? ' aria-label="' + esc(l.name) + '"' : "") + ">" + esc(l.native) + "</button>";
      }).join("") + "</div></div>";
  }


  /* ---------------- search ---------------- */
  function search(q) {
    q = q.trim().toLowerCase(); if (!q) return [];
    var out = DATA.procedures.map(function (p) {
      var name = p.name.toLowerCase(), al = p.aliases.join(" | ").toLowerCase(), sp = DATA.specById[p.specialty].name.toLowerCase(), r = 99;
      if (name.indexOf(q) === 0) r = 0; else if (name.indexOf(q) >= 0) r = 1; else if (al.indexOf(q) >= 0) r = 2; else if (sp.indexOf(q) >= 0) r = 3;
      return { p: p, r: r };
    }).filter(function (x) { return x.r < 99; }).sort(function (a, b) { return a.r - b.r || (a.p.name < b.p.name ? -1 : 1); }).map(function (x) { return x.p; });
    rank(q).forEach(function (h) { if (out.indexOf(h.item) < 0) out.push(h.item); });   // synonyms and corrected spelling
    return out;
  }
  /* Ranked matches for the app-wide search (same scale as scores and drugs: 0 exact name or abbreviation, 1 starts with,
     2 a word starts with, 3 name contains, 5 sub-specialty, 6 alias contains). Two-letter queries keep 0-2 only. */
  function rank0(q) {
    q = String(q || "").trim().toLowerCase(); if (!q || !DATA) return [];
    var out = [];
    DATA.procedures.forEach(function (p) {
      var n = p.name.toLowerCase(), r = n === q ? 0 : n.indexOf(q) === 0 ? 1 : (n.indexOf(" " + q) >= 0 || n.indexOf("(" + q) >= 0) ? 2 : n.indexOf(q) >= 0 ? 3 : 99;
      p.aliases.forEach(function (a) { a = a.toLowerCase(); r = Math.min(r, a === q ? 0 : a.indexOf(q) === 0 ? 1 : a.indexOf(q) >= 0 ? 6 : 99); });
      if (r === 99 && q.length >= 3 && DATA.specById[p.specialty].name.toLowerCase().indexOf(q) >= 0) r = 5;
      if (r < 99 && !(q.length < 3 && r !== 0 && r !== 1 && r !== 2 && r !== 4)) out.push({ item: p, r: r });
    });
    return out.sort(function (a, b) { return a.r - b.r || a.item.name.localeCompare(b.item.name); });
  }
  var rank = global.Find.wrap(rank0);
  function procRow(p, withSpec) {
    var n = p.risks.length;
    return '<li class="score-card cs-row"><a class="open" href="#/consent/p/' + esc(p.id) + '" data-nav><span class="text"><span class="title cs-title">' + esc(p.name) + "</span>" +
      '<span class="sub">' + (withSpec ? esc(DATA.specById[p.specialty].name) + " · " : "") + n + " complication" + (n === 1 ? "" : "s") + "</span></span>" + UI.icon("chevron", "chev") + "</a></li>";
  }
  function renderSearch(q) {
    var res = document.getElementById("search-results"), body = document.getElementById("page-body"), clear = document.querySelector(".searchbar .clear");
    if (clear) clear.hidden = !q;
    if (!res) return;
    if (!q.trim()) { res.innerHTML = ""; if (body) body.hidden = false; return; }
    var hits = search(q); if (body) body.hidden = true;
    res.innerHTML = UI.Section({ id: "results", title: hits.length + " procedure" + (hits.length === 1 ? "" : "s"),
      body: hits.length ? UI.CardList(hits.map(function (p) { return procRow(p, true); }), "Search results")
        : UI.EmptyState({ icon: "search", title: "No matching procedures", message: "Try a name such as EVD, ACDF or burr hole, or a sub-specialty such as spine." }) });
  }

  /* ---------------- lists ---------------- */
  function rootBody(store) {
    var lc = currentLang(store);
    var cards = DATA.specialties.map(function (s) {
      return UI.CategoryCard({ category: { id: s.id, name: s.name, glyph: s.glyph, description: s.description }, href: "#/consent/c/" + s.id, count: procsIn(s.id).length, noun: "procedure" });
    }).join("");
    return UI.SearchBar({ id: "consent-search", placeholder: "Search procedures", label: "Search procedures" }) + '<div id="search-results" aria-live="polite"></div><div id="page-body">' +
      '<p class="lede">What to explain, which risks to mention and how to write it. A teaching aid: use your hospital\'s approved form.</p>' +
      '<a class="cs-check-link" href="#/consent/checklist" data-nav><span class="row-icon" aria-hidden="true">' + UI.icon("consent") + '</span><span class="text"><span class="title">Before you take consent</span><span class="sub">Who consents, what to explain, what to record, what not to write</span></span>' + UI.icon("chevron", "chev") + "</a>" +
      UI.Section({ id: "specialties", title: "Sub-specialties", body: '<div class="category-grid">' + cards + "</div>" }) + "</div>";
  }
  function specialtyBody(spec) {
    var list = procsIn(spec.id), groups = spec.groups || [];
    var html = groups.length ? groups.map(function (g) {
      var members = g.members.map(function (id) { return DATA.byId[id]; }).filter(Boolean);
      return '<h3 class="sub-h group-h">' + esc(g.title) + "</h3>" + UI.CardList(members.map(function (p) { return procRow(p, false); }), g.title);
    }).join("") : UI.CardList(list.map(function (p) { return procRow(p, false); }), spec.name);
    return '<p class="lede">' + esc(spec.description) + "</p>" + UI.Section({ id: "procs", title: list.length + " procedure" + (list.length === 1 ? "" : "s"), body: html });
  }
  function bulletList(items) { return '<ul class="cs-bullets">' + items.map(function (t) { return "<li>" + esc(t) + "</li>"; }).join("") + "</ul>"; }
  function checklistBody() {
    return '<p class="lede">General points for any neurosurgical consent.</p>' + DATA.checklist.map(function (c) {
      return UI.Collapsible({ key: "cs-check-" + c.id, title: c.title, count: c.items.length, icon: c.id === "avoid" ? "warning" : "consent", open: true, cls: "cs-check" + (c.id === "avoid" ? " is-avoid" : ""),
        body: bulletList(c.items.map(function (i) { return i.text; })) });
    }).join('<div class="cs-gap"></div>') + '<p class="fineprint">A teaching aid, not legal advice. Follow your hospital\'s consent policy.</p>';
  }

  /* ---------------- procedure page ---------------- */
  var BAND = { c: "Common", u: "Uncommon", r: "Rare", n: "No figure for this operation" };
  function dot(band) { return '<span class="cs-dot band-' + band + '" role="img" aria-label="' + BAND[band] + '"></span>'; }
  function riskItem(r, lc) {
    var t = DATA.terms[r.term], s = tx(t.t, lc);
    var tag = s.fallback ? '<span class="cs-tag">Not yet translated</span>' : "";
    return '<li class="cs-risk" data-term="' + esc(r.term) + '"><div class="cs-risk-row">' + dot(r.band || "n") + '<span class="cs-risk-main">' + inLang(s.text, s.fallback ? "en" : lc, "cs-native") +
      (lc !== "en" ? '<span class="cs-en">' + esc(t.t.en) + "</span>" : "") + "</span>" + tag + "</div></li>";
  }
  function dotKey(p) {
    if (!p.risks.some(function (r) { return r.band; })) return '<p class="cs-key-note">How often each of these happens depends on the patient and on your unit. Give your own unit\'s figures when the family asks.</p>';
    return '<div class="cs-key" aria-label="Key to the coloured dots">' + ["c", "u", "r", "n"].filter(function (b) { return b === "n" || p.risks.some(function (r) { return r.band === b; }); }).map(function (b) {
      return '<span class="cs-key-i">' + dot(b) + '<span aria-hidden="true">' + { c: "Common (more than 5%)", u: "Uncommon (1–5%)", r: "Rare (less than 1%)", n: "No figure for this operation" }[b] + "</span></span>"; }).join("") + "</div>";
  }
  /* Most common first (common → uncommon → rare → frequency not stated), keeping the original order within a band. */
  var BAND_RANK = { c: 0, u: 1, r: 2 };
  function byBand(list) {
    return list.map(function (r, i) { return { r: r, i: i }; }).sort(function (a, b) {
      var x = BAND_RANK[a.r.band] != null ? BAND_RANK[a.r.band] : 3, y = BAND_RANK[b.r.band] != null ? BAND_RANK[b.r.band] : 3;
      return x - y || a.i - b.i; }).map(function (o) { return o.r; });
  }
  function specificRisks(p) { return byBand(p.risks.filter(function (r) { return !DATA.terms[r.term].general; })); }
  function generalRisks(p) { return byBand(p.risks.filter(function (r) { return DATA.terms[r.term].general; })); }
  function ordered(p) { return specificRisks(p).concat(generalRisks(p)); }
  function risksHTML(p, lc) {
    var spec = specificRisks(p), gen = generalRisks(p);
    return (spec.length ? '<h3 class="sub-h">Specific to this procedure</h3><ol class="cs-risks">' + spec.map(function (r) { return riskItem(r, lc); }).join("") + "</ol>" : "") +
      (gen.length ? '<h3 class="sub-h">Also discuss (most operations)</h3><ol class="cs-risks" start="' + (spec.length + 1) + '">' + gen.map(function (r) { return riskItem(r, lc); }).join("") + "</ol>" : "") +
      dotKey(p);
  }
  function explainHTML(p, lc) {
    var plain = tx(p.plain.t, lc);
    return '<h3 class="sub-h">Purpose</h3><ol class="cs-aims">' + p.aims.map(function (a) {
        var t = DATA.aims[a], s = tx(t.t, lc);
        return "<li>" + inLang(s.text, lc, "cs-native") + (lc !== "en" ? '<span class="cs-en">' + esc(t.t.en) + "</span>" : "") + "</li>"; }).join("") + "</ol>" +
      '<h3 class="sub-h">In simple words</h3><p class="cs-plain">' + inLang(plain.text, lc, "cs-native") + "</p>" +
      (lc !== "en" ? '<p class="cs-en">' + esc(p.plain.t.en) + "</p>" : "");
  }
  function relatedHTML(p) {
    var g = DATA.groupOf[p.id]; if (!g) return "";
    var others = g.members.filter(function (m) { return m !== p.id && DATA.byId[m]; });
    if (!others.length) return "";
    return '<div class="cs-related"><span class="cs-related-l">Related: ' + esc(g.title) + '</span><div class="chip-row">' + others.map(function (m) {
      return '<a class="chip" href="#/consent/p/' + esc(m) + '" data-replace>' + esc(DATA.byId[m].name) + "</a>"; }).join("") + "</div></div>";
  }

  /* ---- Form state (memory only: never written to device storage; gone when the app closes) ---- */
  /* Ticked by default: items naming this sub-specialty, plus "*" items unless the sub-specialty has its own list (e.g. spine). */
  function defaultsFor(list, spec) {
    var own = (DATA.refusal && DATA.refusal.ownDefaults) || [], o = {};
    list.forEach(function (x) { o[x.id] = x["default"].indexOf(spec) >= 0 || (x["default"].indexOf("*") >= 0 && own.indexOf(spec) < 0); });
    return o;
  }
  function prefs() { return global.Store ? global.Store.get() : {}; }
  function rfRiskDefaults(p) {
    var on = (DATA.refusal.procRisks || {})[p.id] || ["worse", "later", "death"], o = {};
    DATA.refusal.risks.forEach(function (x) { o[x.id] = on.indexOf(x.id) >= 0; });
    return o;
  }
  /* Risks of refusing: this procedure's own first (in its order), then the rest, unticked. */
  function rfRiskOrder(p) {
    var on = (DATA.refusal.procRisks || {})[p.id] || [], by = {};
    DATA.refusal.risks.forEach(function (x) { by[x.id] = x; });
    return on.map(function (id) { return by[id]; }).filter(Boolean).concat(DATA.refusal.risks.filter(function (x) { return on.indexOf(x.id) < 0; }));
  }
  /** Names saved in Settings after the form was opened are offered in it too, unless something was typed there. */
  function freshNames(f, st) {
    [["doctor", "docMode", "savedDoctors", "defaultDoctor"], ["hospital", "hospMode", "savedHospitals", "defaultHospital"]].forEach(function (k) {
      var n = (st[k[2]] || []).length; if (n > (f.had[k[0]] || 0) && !f[k[0]].trim()) { f[k[1]] = "list"; f[k[0]] = st[k[3]] || ""; } f.had[k[0]] = n; });
    return f;
  }
  function form(p) {
    var st = prefs(); if (FORMS[p.id]) return freshNames(FORMS[p.id], st);
    var rf = DATA.refusal || { risks: [], warn: [] };
    return (FORMS[p.id] = { had: { doctor: (st.savedDoctors || []).length, hospital: (st.savedHospitals || []).length }, doctor: st.defaultDoctor || "", hospital: st.defaultHospital || "", docMode: (st.savedDoctors || []).length ? "list" : "type", hospMode: (st.savedHospitals || []).length ? "list" : "type", patient: "", cdate: "", pprefix: "", opname: "", side: "", signer: "both", nrel: 2, interpreter: false, ilang: "", iname: "", irel: "",
      witness: true, blood: true, extension: true, emergency: !!p.emergency, dx: {}, plain: {},
      rfMode: "refuse", rfUrgent: true, rfWitness: true, rfDecider: "patient", rfDname: "", rfDrel: "", rfAlt: "", rfOther: "", rfReason: "",
      rfRisks: rfRiskDefaults(p), rfWarn: defaultsFor(rf.warn, p.specialty) });
  }
  /* The operation's name as printed: the standard name unless the user typed their own (e.g. the exact surgery planned). */
  function opName(p, f) { return (f.opname || "").trim() || p.name; }
  function dxDefault(p, lc) { return p.diagnosis ? (p.diagnosis[lc] || p.diagnosis.en) : ""; }
  function plainDefault(p, lc) { return tx(p.plain.t, lc).text; }
  function docPrefix(lc) { var d = (DATA.prefixes || {}).doctor || {}; return d[lc] || d.en || "Dr."; }
  function patPrefix(f, lc) {
    var o = ((DATA.prefixes || {}).patient || []).filter(function (x) { return x.id === f.pprefix; })[0];
    return o ? (o[lc] || o.en) : "";
  }
  function fieldVal(f, key, lc, def) { return f[key][lc] != null ? f[key][lc] : def; }
  function pronouns(text, lc, signer) {
    if (signer === "both") return text;
    var pairs = (DATA.pattern.pronouns || {})[lc] || [];
    pairs.forEach(function (pr) { text = text.split(pr[0]).join(signer === "patient" ? pr[1] : pr[2]); });
    return text;
  }
  function fill(str, lc, vals, extra) {
    return str.replace(/\{(\w+)\}/g, function (m, k) {
      if (vals[k]) return "\u0003" + vals[k] + "\u0004";
      var ph = DATA.pattern.placeholders[k] || (extra || {})[k]; return "\u0001" + (ph ? (ph[lc] || ph.en) : k) + "\u0002";
    });
  }
  /* Markers: \u0001…\u0002 blank to fill by hand, \u0003…\u0004 typed detail, \u0005…\u0006 title in bold (Dr., Mr., …). */
  function htmlFill(s) { return esc(s).replace(/\u0001/g, '<span class="cs-ph">').replace(/\u0002/g, "</span>").replace(/\u0003/g, '<span class="cs-filled">').replace(/\u0004/g, "</span>")
    .replace(/\u0005/g, '<b class="cs-title-b">').replace(/\u0006/g, "</b>"); }
  function textFill(s) { return s.replace(/\u0001/g, "[").replace(/\u0002/g, "]").replace(/[\u0003\u0004\u0005\u0006]/g, ""); }
  function bold(t) { return t ? "\u0005" + t + "\u0006" : ""; }
  /** The name without its title. The title needs a full stop or a space after it, so Drashti and Drishti stay whole. */
  function cleanDoctor(v) { return v.trim().replace(/^(?:dr|डॉ|ડૉ)(?:\.\s*|\s+|$)/i, ""); }
  function baseVals(p, f, lc) {
    return { operation: opName(p, f), plain: fieldVal(f, "plain", lc, plainDefault(p, lc)).trim(), diagnosis: fieldVal(f, "dx", lc, dxDefault(p, lc)).trim(),
      doctor: cleanDoctor(f.doctor), patient: f.patient.trim(), side: f.side.trim(), language: f.ilang.trim(), interpreter: f.iname.trim(), relation: f.irel.trim() };
  }
  function withNames(head, f, lc) {
    var pp = patPrefix(f, lc);
    head = head.split("{doctor}").join(bold(docPrefix(lc)) + " {doctor}");
    return pp ? head.split("{patient}").join(bold(pp) + " {patient}") : head;
  }
  function nRelatives(f) { return Math.max(1, Math.min(4, f.nrel || 2)); }
  /* Signature rows: patient, N relatives (numbered when more than one), witness, interpreter, doctor. */
  function signRows(f, lc, vals, refusal) {
    var sg = DATA.pattern.signature, fl = sg.fields, rows = [], n = nRelatives(f);
    sg.roles.forEach(function (r) {
      if (r.id === "patient" && f.signer === "relatives") return;
      if (r.id === "relative2") return;
      if (r.id === "relative1") {
        if (f.signer === "patient") return;
        for (var k = 0; k < n; k++) rows.push({ r: r, label: (r[lc] || r.en) + (n > 1 ? " " + (k + 1) : "") });
        return;
      }
      if (r.id === "witness") { if (refusal ? f.rfWitness !== false : f.witness) rows.push({ r: r, label: refusal ? (DATA.refusal.witness[lc] || DATA.refusal.witness.en) : (r[lc] || r.en) }); return; }
      if (r.id === "interpreter" && !f.interpreter) return;
      rows.push({ r: r, label: r[lc] || r.en });
    });
    return { kind: "sign", rows: rows.map(function (x) {
      var r = x.r, filled = r.id === "patient" ? vals.patient : r.id === "doctor" ? vals.doctor : r.id === "interpreter" ? vals.interpreter : "";
      var pre = r.id === "doctor" ? docPrefix(lc) : r.id === "patient" ? patPrefix(f, lc) : "";
      return { role: x.label, id: r.id, fields: ["name"].concat(r.relation ? ["relation"] : []).concat(["sign", "date", "time"]).map(function (k) {
        return { key: k, label: fl[k][lc] || fl[k].en, pre: k === "name" ? pre : "", value: k === "name" ? filled : (k === "relation" && r.id === "interpreter" ? vals.relation : "") }; }) }; }) };
  }

  /* ---- How to put this on paper (consent) ---- */
  function paperModel(p, lc) {
    var f = form(p), vals = baseVals(p, f, lc), out = [];
    DATA.pattern.blocks.forEach(function (b) {
      if (b.toggle && !f[b.toggle]) return;
      var head = withNames(pronouns(b[lc] || b.en, lc, f.signer), f, lc);
      if (b.kind === "title") out.push({ kind: "title", text: head });
      else if (b.kind === "line") {
        if (b.id === "operation" && !vals.side) head = head.replace(/\s*\(\{side\}\)/, "");
        out.push({ kind: "line", text: fill(head, lc, vals) });
      }
      else if (b.kind === "aims") out.push({ kind: "list", box: "purpose", text: head, items: p.aims.map(function (a) { return tx(DATA.aims[a].t, lc).text; }) });
      else if (b.kind === "risks") out.push({ kind: "list", box: "risks", text: head, items: ordered(p).map(function (r) { return tx(DATA.terms[r.term].t, lc).text; }) });
      else if (b.kind === "say") p.say.forEach(function (s) { out.push({ kind: "line", text: tx(s.t, lc).text }); });
      else if (b.kind === "signatures") out.push(signRows(f, lc, vals, false));
    });
    return out;
  }
  /* ---- Refusal of treatment / LAMA ---- */
  function refusalModel(p, lc) {
    var f = form(p), RF = DATA.refusal, vals = baseVals(p, f, lc), out = [];
    vals.alternatives = f.rfAlt.trim(); vals.decider = f.rfDname.trim(); vals.reason = f.rfReason.trim();
    out.push({ kind: "title", text: RF.titles[f.rfMode][lc] || RF.titles[f.rfMode].en });
    RF.blocks.forEach(function (b) {
      if (b.mode && b.mode !== f.rfMode) return;
      if (b.decider && b.decider !== f.rfDecider) return;
      if (b.when === "urgent" && !f.rfUrgent) return;
      if (b.when === "reason" && !vals.reason) return;
      if (b.id === "alternatives" && !vals.alternatives) return;   // left empty: not shown
      if (b.when === "interpreter" && !f.interpreter) return;
      var head = withNames(pronouns(b[lc] || b.en, lc, f.signer), f, lc);
      var v = b.id === "capacity_relative" ? Object.assign({}, vals, { relation: f.rfDrel.trim() }) : vals;
      if (b.kind === "line") out.push({ kind: "line", text: fill(head, lc, v, RF.placeholders) });
      else if (b.kind === "risks") {
        var items = rfRiskOrder(p).filter(function (x) { return f.rfRisks[x.id]; }).map(function (x) { return x[lc] || x.en; });
        if (f.rfOther.trim()) items.push(f.rfOther.trim());
        out.push({ kind: "list", box: "risks", text: head, items: items });
      }
      else if (b.kind === "warn") out.push({ kind: "list", box: "warn", text: head, items: RF.warn.filter(function (x) { return f.rfWarn[x.id]; }).map(function (x) { return x[lc] || x.en; }) });
      else if (b.kind === "signatures") out.push(signRows(f, lc, vals, true));
      else if (b.kind === "footnote") out.push({ kind: "footnote", text: head });
    });
    return out;
  }
  function modelFor(p, lc, kind) { return kind === "refusal" ? refusalModel(p, lc) : paperModel(p, lc); }

  function previewHTML(p, lc, kind) {
    var rowCls = kind === "refusal" ? "rf-sign-row" : "cs-sign-row", signCls = kind === "refusal" ? "rf-sign cs-sign-g" : "cs-sign";
    return modelFor(p, lc, kind).map(function (b) {
      if (b.kind === "title") return '<p class="cs-p-title" lang="' + lc + '">' + esc(b.text) + "</p>";
      if (b.kind === "line") return '<p class="cs-p-line" lang="' + lc + '">' + htmlFill(b.text) + "</p>";
      if (b.kind === "list") return '<div class="cs-p-line"><p lang="' + lc + '">' + esc(b.text) + '</p><ol lang="' + lc + '">' + b.items.map(function (i) { return "<li>" + esc(i) + "</li>"; }).join("") + "</ol></div>";
      if (b.kind === "footnote") return '<p class="cs-p-line cs-sign-f" lang="' + lc + '">' + esc(b.text) + "<i></i></p>";
      if (b.kind === "sign") return '<div class="' + signCls + '" lang="' + lc + '">' + b.rows.map(function (r) {
          return '<div class="' + rowCls + ' cs-sign-r"><b>' + esc(r.role) + "</b>" + r.fields.map(function (f) {
            var pre = f.pre ? '<b class="cs-title-b">' + esc(f.pre) + "</b>" : "";
            return '<span class="cs-sign-f">' + esc(f.label) + ":" + (f.value ? '<span class="cs-filled">' + pre + " " + esc(f.value) + "</span>" : (pre ? '<span class="cs-filled">' + pre + "</span>" : "") + "<i></i>") + "</span>"; }).join("") + "</div>"; }).join("") + "</div>";
      return "";
    }).join("");
  }
  function paperText(p, lc, kind) {
    return modelFor(p, lc, kind).map(function (b) {
      if (b.kind === "title") return b.text;
      if (b.kind === "line") return textFill(b.text);
      if (b.kind === "list") return b.text + "\n" + b.items.map(function (i, k) { return (k + 1) + ". " + i; }).join("\n");
      if (b.kind === "footnote") return b.text + " ____________";
      if (b.kind === "sign") return b.rows.map(function (r) { return r.role + "\n" + r.fields.map(function (f) { return "  " + f.label + ": " + (f.pre ? f.pre + " " : "") + (f.value || "____________"); }).join("\n"); }).join("\n\n");
      return "";
    }).filter(Boolean).join("\n\n");
  }

  /* ---- Print / PDF: an A4 sheet for a hospital consent addendum, built only when asked and removed after printing ----
     Header with room for the hospital's name and the patient's IDs; boxed purpose and complications; signature
     blocks (not a table) with generous space; "Dr." and the patient's title in bold. */
  function printHTML(p, lc, kind) {
    var m = modelFor(p, lc, kind), f = form(p), fl = DATA.pattern.signature.fields;
    var line = function (label, value, cls, html) { return '<div class="ps-f' + (cls ? " " + cls : "") + '"><span class="ps-l">' + esc(label) + '</span><span class="ps-v">' + (html || (value ? esc(value) : "")) + "</span></div>"; };
    var hosp = f.hospital.trim(), letter = hosp && (prefs().hospitalHeaders || {})[hosp], pp = patPrefix(f, lc);
    var pname = f.patient.trim() ? (pp ? '<b class="cs-title-b">' + esc(pp) + "</b> " : "") + esc(f.patient.trim()) : "";
    var head = (letter ? '<header class="ps-letter"><img src="' + letter + '" alt=""></header>' : "") +
      '<section class="ps-details">' + line("Hospital name", hosp, "ps-wide") + line("Patient name", "", "ps-wide", pname) +
      line("UHID / Patient ID", "") + line("Ward / bed no.", "") + line("Date", UI.whenText(f.cdate)) + "</section>";
    var body = m.map(function (b) {
      if (b.kind === "title") return '<h1 class="ps-title" lang="' + lc + '">' + esc(b.text) + "</h1>";
      if (b.kind === "line") return '<p class="ps-line" lang="' + lc + '">' + htmlFill(b.text) + "</p>";
      // Lists use a grid (not CSS columns) so a page break never cuts through a line; numbers are written out.
      if (b.kind === "list") return '<section class="ps-block' + (b.box ? " ps-box ps-" + b.box : "") + '" lang="' + lc + '"><p class="ps-line ps-lead">' + esc(b.text) + '</p><ol class="ps-list' + (b.items.length > 8 ? " two-col" : "") + '">' +
        b.items.map(function (i, k) { return '<li><span class="ps-n">' + (k + 1) + ".</span><span>" + esc(i) + "</span></li>"; }).join("") + "</ol></section>";
      if (b.kind === "footnote") return '<div class="ps-refused" lang="' + lc + '"><span>' + esc(b.text) + '</span><span class="ps-v"></span></div>';
      if (b.kind === "sign") return '<section class="ps-signs" lang="' + lc + '">' + b.rows.map(function (r) {
          var by = {}; r.fields.forEach(function (x) { by[x.key] = x; });
          var nm = by.name, pre = nm.pre ? '<b class="cs-title-b">' + esc(nm.pre) + "</b> " : "";
          return '<div class="ps-sign"><b class="ps-role">' + esc(r.role) + "</b>" +
            '<div class="ps-f"><span class="ps-l">' + esc(fl.name[lc] || fl.name.en) + '</span><span class="ps-v">' + pre + esc(nm.value || "") + "</span></div>" +
            (by.relation ? '<div class="ps-f"><span class="ps-l">' + esc(fl.relation[lc] || fl.relation.en) + '</span><span class="ps-v">' + esc(by.relation.value || "") + "</span></div>" : "") +
            '<div class="ps-f ps-sig"><span class="ps-l">' + esc(fl.sign[lc] || fl.sign.en) + '</span><span class="ps-v"></span></div>' +
            '<div class="ps-dt">' + '<div class="ps-f"><span class="ps-l">' + esc(fl.date[lc] || fl.date.en) + '</span><span class="ps-v"></span></div>' +
            '<div class="ps-f"><span class="ps-l">' + esc(fl.time[lc] || fl.time.en) + '</span><span class="ps-v"></span></div></div></div>'; }).join("") + "</section>";
      return "";
    }).join("");
    var note = kind === "refusal" ? '<p class="ps-note">' + esc(DATA.refusal.doctorNote) + "</p>" : "";
    return '<article class="print-sheet" data-kind="' + kind + '">' + head + body + note + "</article>";
  }
  function printSheet(p, lc, kind) { return UI.printHTML(printHTML(p, lc, kind), opName(p, form(p))); }


  /* ---- form controls ---- */
  function input(id, label, value, o) {
    o = o || {};
    var tag = o.multiline ? '<textarea rows="3"' : '<input type="text"';
    var key = o.key || id;
    return '<div class="cs-field"><label for="csf-' + id + '">' + esc(label) + "</label>" + tag + ' id="csf-' + id + '" data-cs-field="' + key + '" autocomplete="off"' +
      (o.lang ? ' lang="' + esc(o.lang) + '"' : "") + (o.placeholder ? ' placeholder="' + esc(o.placeholder) + '"' : "") + (o.multiline ? ">" + esc(value) + "</textarea>" : ' value="' + esc(value) + '">') +
      (o.hint ? '<span class="cs-field-hint">' + esc(o.hint) + "</span>" : "") +
      (o.reset ? '<button type="button" class="cs-reset" data-cs-reset="' + key + '">' + esc(o.resetLabel || "Use suggested text") + "</button>" : "") + "</div>";
  }
  /** The date at the top of the sheet. The date beside each signature stays blank: the person who signs writes it. */
  function dateField(f) { return '<div class="cs-field"><span class="cs-field-l">Date and time on the sheet (optional)</span>' + UI.WhenField({ kind: "datetime", value: f.cdate, label: "Date and time on the sheet", attrs: ' data-cs-field="cdate"' }) + "</div>"; }
  function prefixed(id, key, label, pre, value) {
    return '<div class="cs-field"><label for="csf-' + id + '">' + esc(label) + '</label><div class="cs-prefixed">' + pre +
      '<input type="text" id="csf-' + id + '" data-cs-field="' + key + '" autocomplete="off" value="' + esc(value) + '"></div></div>';
  }
  function check(id, label, on, attr) {
    return '<label class="cs-check-row"><input type="checkbox" ' + (attr || "data-cs-toggle") + '="' + id + '"' + (on ? " checked" : "") + "><span>" + esc(label) + "</span></label>";
  }
  function seg(label, id, act, options, value) {
    return '<div class="cs-field"><span class="cs-field-l" id="' + id + '">' + esc(label) + '</span><div class="segmented" role="group" aria-labelledby="' + id + '">' +
      options.map(function (o) { return '<button type="button" data-act="' + act + '" data-value="' + o[0] + '" aria-pressed="' + (value === o[0]) + '">' + esc(o[1]) + "</button>"; }).join("") + "</div></div>";
  }
  /* Doctor and hospital: pick from the names saved in Settings, or type one (a sliding toggle chooses). */
  function pickOrType(f, sfx, o) {
    var saved = (prefs()[o.list] || []), mode = saved.length ? f[o.mode] : "type", id = "csf-" + o.key + sfx;
    var toggle = saved.length ? '<div class="segmented cs-mode" role="group" aria-label="' + esc(o.label) + ': saved list or type a name">' +
      [["list", "Saved"], ["type", "Type"]].map(function (x) { return '<button type="button" data-act="cs-namemode" data-field="' + o.mode + '" data-value="' + x[0] + '" aria-pressed="' + (mode === x[0]) + '">' + x[1] + "</button>"; }).join("") + "</div>" : "";
    var ctl = mode === "list"
      ? '<select id="' + id + '" data-cs-field="' + o.key + '"' + (o.pre ? "" : ' class="cs-select"') + ">" + (saved.indexOf(f[o.key]) < 0 ? '<option value="">Choose…</option>' : "") +
          saved.map(function (n) { return '<option' + (n === f[o.key] ? " selected" : "") + ">" + esc(n) + "</option>"; }).join("") + "</select>"
      : '<input type="text" id="' + id + '" data-cs-field="' + o.key + '" autocomplete="off" value="' + esc(f[o.key]) + '"' + (o.placeholder ? ' placeholder="' + esc(o.placeholder) + '"' : "") + ">";
    return '<div class="cs-field"><div class="cs-field-top"><label for="' + id + '">' + esc(o.label) + "</label>" + toggle + "</div>" +
      (o.pre ? '<div class="cs-prefixed">' + o.pre + ctl + "</div>" : ctl) +
      (saved.length ? "" : '<span class="cs-field-hint">Save names in Settings → Consent forms to pick them from a list.</span>') + "</div>";
  }
  function namesFields(f, sfx) {
    return '<div class="cs-names" data-sfx="' + sfx + '">' +
      pickOrType(f, sfx, { key: "hospital", mode: "hospMode", list: "savedHospitals", label: "Hospital", placeholder: "Hospital name" }) +
      '<div class="cs-form-grid">' + pickOrType(f, sfx, { key: "doctor", mode: "docMode", list: "savedDoctors", label: "Doctor's name", pre: '<span class="cs-pre" aria-hidden="true">' + esc(docPrefix("en")) + "</span>" }) +
      prefixed("patient" + sfx, "patient", "Patient's name", '<select class="cs-pre-sel" data-cs-field="pprefix" aria-label="Patient title"><option value="">Title</option>' +
        ((DATA.prefixes || {}).patient || []).map(function (o) { return '<option value="' + esc(o.id) + '"' + (f.pprefix === o.id ? " selected" : "") + ">" + esc(o.en) + "</option>"; }).join("") + "</select>", f.patient) + "</div></div>";
  }
  function signerFields(f, sfx) {
    return seg("Who is signing", "cs-signer-l" + sfx, "consent-signer", [["patient", "Patient"], ["relatives", "Relatives"], ["both", "Both"]], f.signer) +
      '<div class="cs-field cs-nrel"' + (f.signer === "patient" ? " hidden" : "") + '><span class="cs-field-l" id="cs-nrel-l' + sfx + '">Relatives signing</span>' +
      '<div class="cs-stepper" role="group" aria-labelledby="cs-nrel-l' + sfx + '"><button type="button" data-cs-step="-1" aria-label="Fewer relatives"' + (nRelatives(f) <= 1 ? " disabled" : "") + ">" + UI.icon("minus") +
      '</button><output class="cs-nrel-n" aria-live="polite">' + nRelatives(f) + '</output><button type="button" data-cs-step="1" aria-label="More relatives"' + (nRelatives(f) >= 4 ? " disabled" : "") + ">" + UI.icon("plus") + "</button></div>" +
      '<span class="cs-field-hint">One signature row for each relative (1 to 4).</span></div>';
  }
  function interpFields(f, sfx) {
    return check("interpreter", "Interpreter used", f.interpreter) +
      '<div class="cs-interp"' + (f.interpreter ? "" : " hidden") + '><div class="cs-form-grid">' + input("ilang" + sfx, "Language used", f.ilang, { key: "ilang" }) + input("iname" + sfx, "Interpreter's name", f.iname, { key: "iname" }) + "</div>" +
      input("irel" + sfx, "Interpreter's relation or role", f.irel, { key: "irel" }) + "</div>";
  }
  /* Operation name: the standard name is filled in; edit it to match the surgery planned. Used in the preview, Copy text and Print / PDF. */
  function opField(p, f, sfx, label) {
    return input("opname" + sfx, label, opName(p, f), { key: "opname", placeholder: p.name, reset: true, resetLabel: "Use the standard name",
      hint: "Shown in the preview, Copy text and Print / PDF. Change it to match the operation planned, e.g. the exact approach or level." });
  }
  function outputButtons(p, kind) {
    return '<div class="btn-row cs-copy-row">' + UI.PrimaryButton({ label: "Copy text", icon: "copy", act: "consent-copy", data: { id: p.id, kind: kind } }) +
      UI.SecondaryButton({ label: "Print / PDF", icon: "print", act: "consent-print", data: { id: p.id, kind: kind } }) +
      UI.SecondaryButton({ label: "Clear the form", icon: "close", act: "consent-clear", data: { id: p.id } }) + "</div>";
  }
  /** Empties everything typed for this procedure, for the next patient. Returns a function that puts it back. */
  function clearForm(id) {
    var p = DATA.byId[id], keep = FORMS[id], draw = function () {
      [["cs-paper-sec", paperHTML], ["cs-refusal-sec", refusalHTML]].forEach(function (s) {
        var pad = document.querySelector('[data-proc="' + id + '"] .' + s[0] + ".is-open > .cl-body > .cl-inner > .cl-pad"), shut = !pad && document.querySelector('[data-proc="' + id + '"] .' + s[0] + " > .cl-body > .cl-inner > .cl-pad");
        if (pad || shut && shut.innerHTML) (pad || shut).innerHTML = s[1](p, currentLang(global.Store));
      }); if (UI.refreshSegs) UI.refreshSegs(); };
    delete FORMS[id]; draw(); return function () { FORMS[id] = keep; draw(); };
  }
  var MEMO = '<p class="cs-form-note">' + UI.icon("info") + "<span>What you type stays on this screen only. It is not saved on the device and is cleared when the app closes. Use Clear the form before the next patient.</span></p>";
  function paperHTML(p, lc) {
    var f = form(p), ph = DATA.pattern.placeholders;
    var details = '<div class="cs-form">' + MEMO + namesFields(f, "") + opField(p, f, "", "Name of the operation") +
      input("dx", "Diagnosis in simple words (" + langOf(lc).name + ")", fieldVal(f, "dx", lc, dxDefault(p, lc)), { multiline: true, lang: lc, reset: !!p.diagnosis, placeholder: ph.diagnosis[lc] || ph.diagnosis.en }) +
      input("plain", "Operation in simple words (" + langOf(lc).name + ")", fieldVal(f, "plain", lc, plainDefault(p, lc)), { multiline: true, lang: lc, reset: true }) +
      input("side", "Side / level", f.side, { placeholder: "e.g. left, L4–L5" }) + dateField(f) + signerFields(f, "") +
      '<div class="cs-checks">' +
        check("emergency", "Emergency, life-saving operation", f.emergency) + interpFields(f, "") +
        check("witness", "Witness present", f.witness) +
        check("blood", "Blood transfusion may be needed", f.blood) +
        check("extension", "Additional procedure if something unexpected is found", f.extension) +
      "</div></div>";
    return details + '<h3 class="sub-h">Preview</h3><div class="cs-paper" id="cs-preview">' + previewHTML(p, lc, "consent") + "</div>" + outputButtons(p, "consent") +
      '<p class="cs-legend"><span class="cs-ph">Highlighted</span> blanks are filled in by hand; <span class="cs-filled">shaded blue</span> text comes from the details above. Print / PDF lays this out on an A4 sheet with hospital fields and a signature table.</p>';
  }
  function refusalHTML(p, lc) {
    var f = form(p), RF = DATA.refusal;
    // Usual risks for this procedure first; every other risk sits in a "More risks" panel, grouped by body system.
    var own = (RF.procRisks || {})[p.id] || [], byId = {}; RF.risks.forEach(function (x) { byId[x.id] = x; });
    var box = function (x) { return check(x.id, x.en, f.rfRisks[x.id], "data-rf-risk"); };
    var more = (RF.riskGroups || []).map(function (g) {
      var items = g.items.filter(function (id) { return own.indexOf(id) < 0 && byId[id]; });
      return items.length ? '<div class="rf-group"><h4 class="rf-group-h">' + esc(g.title) + '</h4><div class="cs-checks rf-list">' + items.map(function (id) { return box(byId[id]); }).join("") + "</div></div>" : "";
    }).join("");
    var nMore = RF.risks.length - own.length;
    var risks = '<div class="cs-checks rf-list rf-own">' + own.map(function (id) { return byId[id] ? box(byId[id]) : ""; }).join("") + "</div>" +
      UI.Collapsible({ key: "rf-more", title: "More risks to add", count: nMore, icon: "plus", open: false, cls: "rf-more", body: more });
    var warn = RF.warn.map(function (x) { return check(x.id, x.en, f.rfWarn[x.id], "data-rf-warn"); }).join("");
    var form_ = '<div class="cs-form">' + MEMO +
      seg("What is being recorded", "rf-mode-l", "rf-mode", [["refuse", "Refuses treatment"], ["lama", "Leaves (LAMA)"]], f.rfMode) +
      '<p class="cs-field-hint">Use it when, after a full explanation, the patient or the family decline the treatment advised (for example, evacuation of an extradural haematoma, or an EVD for acute hydrocephalus), or decide to leave against medical advice. Keep trying to help: the decision can be changed at any time.</p>' +
      namesFields(f, "-rf") + opField(p, f, "-rf", "Name of the treatment advised") +
      input("dx-rf", "Diagnosis in simple words (" + langOf(lc).name + ")", fieldVal(f, "dx", lc, dxDefault(p, lc)), { key: "dx", multiline: true, lang: lc }) +
      input("plain-rf", "Treatment advised, in simple words (" + langOf(lc).name + ")", fieldVal(f, "plain", lc, plainDefault(p, lc)), { key: "plain", multiline: true, lang: lc }) + dateField(f) +
      '<div class="cs-checks">' + check("rfUrgent", "Treatment is needed urgently", f.rfUrgent) + "</div>" +
      '<div class="cs-field"><span class="cs-field-l">Risks of refusing or delaying, explained</span><span class="cs-field-hint">Ticked: the usual risks for this procedure. Tick or untick to match what you explained.</span>' + risks +
        input("rf-other", "Other risks explained (" + langOf(lc).name + ", optional)", f.rfOther, { key: "rfOther", lang: lc }) + "</div>" +
      input("rf-alt", "Alternatives discussed, and their limits (" + langOf(lc).name + ")", f.rfAlt, { key: "rfAlt", multiline: true, lang: lc, placeholder: "e.g. treatment in another hospital; medicines alone, which cannot remove the clot" }) +
      seg("Who decided", "rf-dec-l", "rf-decider", [["patient", "The patient (able to decide)"], ["relative", "A relative (patient cannot decide)"]], f.rfDecider) +
      '<div class="cs-form-grid rf-decider"' + (f.rfDecider === "relative" ? "" : " hidden") + ">" + input("rf-dname", "Name of the relative deciding", f.rfDname, { key: "rfDname" }) + input("rf-drel", "Relation to the patient", f.rfDrel, { key: "rfDrel" }) + "</div>" +
      '<p class="cs-field-hint">Before recording who decided, check and note the patient\'s level of consciousness (GCS) and pupils.</p>' +
      '<div class="cs-field"><span class="cs-field-l">Warning signs to come back for</span><div class="cs-checks">' + warn + "</div></div>" +
      input("rf-reason", "Reason given (optional)", f.rfReason, { key: "rfReason", lang: lc }) +
      signerFields(f, "-rf") + '<div class="cs-checks">' + check("rfWitness", "Staff witness present (adds a witness signature block)", f.rfWitness !== false) + interpFields(f, "-rf") + "</div>" +
      '<p class="cs-field-hint">If someone declines to sign, write "Refused to sign" with the time, and have a member of staff witness it. Inform your senior, and follow your hospital\'s policy (including MLC or police intimation where it applies).</p>' +
      "</div>";
    return form_ + '<h3 class="sub-h">Preview</h3><div class="rf-paper" id="rf-preview">' + previewHTML(p, lc, "refusal") + "</div>" + outputButtons(p, "refusal");
  }
  function procedureBody(p, store) {
    var lc = currentLang(store), spec = DATA.specById[p.specialty];
    // v0.31: folding sections on one sheet, Explain open first, in place of tabs
    var secs = UI.Acc("cs-explain", "Explain to the patient", '<div class="cs-explain-sec">' + explainHTML(p, lc) + "</div>" +
        (p.notes.length || (p.figures || []).length ? '<div class="cs-notes-sec"><h3 class="sub-h">Points for this procedure</h3><ul class="cs-bullets">' +
          (p.figures || []).map(function (x) { return "<li>" + esc(x.text) + ' <a href="' + esc(x.url) + '" data-ext>' + esc(x.source) + "</a>.</li>"; }).join("") +
          p.notes.map(function (t) { return "<li>" + esc(t) + "</li>"; }).join("") + "</ul></div>" : "") +
        (relatedHTML(p) ? '<div class="cs-related-sec">' + relatedHTML(p) + "</div>" : ""), true) +
      UI.Acc("cs-risks", "Risks", '<div class="cs-risks-sec">' + risksHTML(p, lc) + "</div>", false, p.risks.length) +
      UI.Acc("cs-checklist", "Before you take consent", '<div class="cs-dontforget-sec">' + DATA.checklist.map(function (c) { return '<h3 class="sub-h">' + esc(c.title) + "</h3>" + bulletList(c.items.map(function (i) { return i.text; })); }).join("") + "</div>") +
      UI.Acc("cs-onpaper", "On paper", UI.Collapsible({ key: "cs-paper", title: "How to put this on paper", icon: "guide", open: false, cls: "cs-paper-sec", lazy: function () { return paperHTML(p, lc); } }) +
        (DATA.refusal ? UI.Collapsible({ key: "cs-refusal", title: "Refusal of treatment / LAMA", icon: "warning", open: false, cls: "cs-refusal-sec", lazy: function () { return refusalHTML(p, lc); } }) : ""));
    var head = UI.PageHead({ cls: "detail-head cs-phead", kicker: "Consent", title: p.name, titleCls: "cs-head",
      meta: '<a href="#/consent/c/' + esc(spec.id) + '" data-nav>' + esc(spec.name) + "</a>",
      extra: langPicker(lc, store) });
    return '<div class="acc-page cs-page">' + head + '<div class="cs-stack" data-proc="' + esc(p.id) + '">' + UI.AccGroup(secs) + "</div>" +
      '<p class="fineprint">A teaching aid. Use your hospital\'s approved consent form.</p></div>';
  }

  /* ---- form events (self-contained; only the procedure page has these controls) ---- */
  function ctx(el) {
    var host = el.closest("[data-proc]"); if (!host || !DATA) return null;
    var p = DATA.byId[host.getAttribute("data-proc")]; if (!p) return null;
    var lc = currentLang(global.Store);
    return { p: p, lc: lc, f: form(p) };
  }
  /* Previews are re-rendered only while they can be seen, and only when the text changed.
     A preview inside a closed section is marked stale and drawn when the section opens. */
  function drawPreview(id, kind, c) {
    var el = document.getElementById(id); if (!el) return;
    if (el.closest(".collapsible:not(.is-open)")) { el.setAttribute("data-stale", kind); return; }
    var html = previewHTML(c.p, c.lc, kind);
    if (el._html !== html) { el.innerHTML = html; el._html = html; }
    el.removeAttribute("data-stale");
  }
  function refreshPreview(c) { drawPreview("cs-preview", "consent", c); drawPreview("rf-preview", "refusal", c); }
  document.addEventListener("click", function (ev) {
    var h = ev.target.closest && ev.target.closest(".cl-btn"); if (!h) return;
    var sec = h.closest(".collapsible"); if (!sec || !sec.querySelector("[data-stale]")) return;
    var c = ctx(sec); if (c) sec.querySelectorAll("[data-stale]").forEach(function (el) { drawPreview(el.id, el.getAttribute("data-stale"), c); });
  });
  function syncSigner(c) {
    document.querySelectorAll('[data-act="consent-signer"]').forEach(function (x) { x.setAttribute("aria-pressed", String(x.getAttribute("data-value") === c.f.signer)); });
    document.querySelectorAll(".cs-nrel").forEach(function (x) { x.hidden = c.f.signer === "patient"; });
    var n = nRelatives(c.f);
    document.querySelectorAll(".cs-nrel-n").forEach(function (x) { x.textContent = n; });
    document.querySelectorAll('[data-cs-step="-1"]').forEach(function (x) { x.disabled = n <= 1; });
    document.querySelectorAll('[data-cs-step="1"]').forEach(function (x) { x.disabled = n >= 4; });
  }
  document.addEventListener("input", function (ev) {
    var k = ev.target.getAttribute && ev.target.getAttribute("data-cs-field"); if (!k) return;
    var c = ctx(ev.target); if (!c) return;
    if (k === "dx" || k === "plain") c.f[k][c.lc] = ev.target.value; else c.f[k] = ev.target.value;
    // the same detail appears in both forms: keep the other copy in step
    document.querySelectorAll('[data-cs-field="' + k + '"]').forEach(function (x) { if (x !== ev.target && x.value !== ev.target.value) { x.value = ev.target.value; if (x.closest(".when")) x.dispatchEvent(new Event("input", { bubbles: true })); } });   // a date shows its words beside the box: let it redraw them
    refreshPreview(c);
  });
  document.addEventListener("change", function (ev) {
    var t = ev.target; if (!t.getAttribute) return;
    var k = t.getAttribute("data-cs-toggle"), rk = t.getAttribute("data-rf-risk"), wk = t.getAttribute("data-rf-warn");
    if (!k && !rk && !wk) return;
    var c = ctx(t); if (!c) return;
    if (rk) c.f.rfRisks[rk] = t.checked;
    else if (wk) c.f.rfWarn[wk] = t.checked;
    else {
      c.f[k] = t.checked;
      document.querySelectorAll('[data-cs-toggle="' + k + '"]').forEach(function (x) { x.checked = t.checked; });
      if (k === "interpreter") document.querySelectorAll(".cs-interp").forEach(function (box) { box.hidden = !t.checked; });
    }
    refreshPreview(c);
  });
  document.addEventListener("click", function (ev) {
    var b = ev.target.closest && ev.target.closest("[data-cs-reset], [data-cs-step], [data-act='consent-signer'], [data-act='rf-mode'], [data-act='rf-decider'], [data-act='consent-print'], [data-act='cs-namemode']"); if (!b || b.disabled) return;
    var c = ctx(b); if (!c) return;
    var act = b.getAttribute("data-act");
    if (b.hasAttribute("data-cs-reset")) {
      var k = b.getAttribute("data-cs-reset");
      if (k === "opname") c.f.opname = ""; else delete c.f[k][c.lc];
      document.querySelectorAll('[data-cs-field="' + k + '"]').forEach(function (el) { el.value = k === "opname" ? c.p.name : k === "dx" ? dxDefault(c.p, c.lc) : plainDefault(c.p, c.lc); });
    } else if (b.hasAttribute("data-cs-step")) {
      c.f.nrel = Math.max(1, Math.min(4, nRelatives(c.f) + Number(b.getAttribute("data-cs-step")))); syncSigner(c);
    } else if (act === "consent-signer") {
      c.f.signer = b.getAttribute("data-value"); syncSigner(c);
    } else if (act === "rf-mode" || act === "rf-decider") {
      if (act === "rf-mode") c.f.rfMode = b.getAttribute("data-value"); else c.f.rfDecider = b.getAttribute("data-value");
      b.parentNode.querySelectorAll("button").forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
      var dec = document.querySelector(".rf-decider"); if (dec) dec.hidden = c.f.rfDecider !== "relative";
    } else if (act === "cs-namemode") {
      c.f[b.getAttribute("data-field")] = b.getAttribute("data-value");
      document.querySelectorAll(".cs-names").forEach(function (box) { box.outerHTML = namesFields(c.f, box.getAttribute("data-sfx")); });
      var back = document.querySelector('[data-act="cs-namemode"][data-field="' + b.getAttribute("data-field") + '"][data-value="' + b.getAttribute("data-value") + '"]'); if (back) back.focus({ preventScroll: true });
    } else if (act === "consent-print") {
      printSheet(c.p, c.lc, b.getAttribute("data-kind") || "consent"); return;
    }
    refreshPreview(c);
  });

  global.Consent = { cleanDoctor: cleanDoctor, clearForm: clearForm, load: load, rootBody: rootBody, specialtyBody: specialtyBody, procedureBody: procedureBody, checklistBody: checklistBody,
    renderSearch: renderSearch, rank: rank, procRow: procRow, paperText: paperText, printHTML: printHTML, enabledLangs: enabledLangs, currentLang: currentLang,
    data: function () { return DATA; }, langOf: function (c) { return langOf(c); } };
})(window);
