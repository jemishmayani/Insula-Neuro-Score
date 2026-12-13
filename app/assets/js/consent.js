/* =========================================================================
   Insula Neuro Score — Consent guide
   Sub-specialties → procedures (grouped, related variants together) → procedure page:
   what to explain, complications in the chosen language, points to remember, and
   "How to put this on paper" with fill-in details, a live preview and Copy text.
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
      DATA = d; return d;
    }).catch(function (e) { LOADING = null; throw e; });
    return LOADING;
  }
  function langOf(code) { return DATA.languages.filter(function (l) { return l.code === code; })[0] || DATA.languages[0]; }
  function currentLang(store) { return langOf(store.get().consentLang).code; }
  function tx(obj, lc) { var v = obj && obj[lc]; return v ? { text: v, fallback: false } : { text: obj ? obj.en : "", fallback: lc !== "en" }; }
  function inLang(text, lc, cls) { return '<span lang="' + esc(lc) + '"' + (cls ? ' class="' + cls + '"' : "") + ">" + esc(text) + "</span>"; }
  function procsIn(spec) { return DATA.procedures.filter(function (p) { return p.specialty === spec; }); }

  function langPicker(lc) {
    return '<div class="cs-lang"><span class="cs-lang-label" id="cs-lang-l">Language for the patient</span>' +
      '<div class="segmented cs-lang-seg" role="group" aria-labelledby="cs-lang-l">' + DATA.languages.map(function (l) {
        return '<button type="button" data-act="consent-lang" data-value="' + esc(l.code) + '" aria-pressed="' + (l.code === lc) + '" lang="' + esc(l.code) + '"' +
          (l.code !== "en" ? ' aria-label="' + esc(l.name) + '"' : "") + ">" + esc(l.native) + "</button>";
      }).join("") + "</div></div>";
  }
  function reviewBanner(lc) {
    if (lc === "en") return "";
    var l = langOf(lc);
    return UI.InfoBanner({ title: "Check the " + l.name + " wording", message: "Have a clinician who is a native " + l.name + " speaker review this wording before it is used for patients." });
  }

  /* ---------------- search ---------------- */
  function search(q) {
    q = q.trim().toLowerCase(); if (!q) return [];
    return DATA.procedures.map(function (p) {
      var name = p.name.toLowerCase(), al = p.aliases.join(" | ").toLowerCase(), sp = DATA.specById[p.specialty].name.toLowerCase(), r = 99;
      if (name.indexOf(q) === 0) r = 0; else if (name.indexOf(q) >= 0) r = 1; else if (al.indexOf(q) >= 0) r = 2; else if (sp.indexOf(q) >= 0) r = 3;
      return { p: p, r: r };
    }).filter(function (x) { return x.r < 99; }).sort(function (a, b) { return a.r - b.r || (a.p.name < b.p.name ? -1 : 1); }).map(function (x) { return x.p; });
  }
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
      return UI.CategoryCard({ category: { name: s.name, glyph: s.glyph, description: s.description }, href: "#/consent/c/" + s.id, count: procsIn(s.id).length, noun: "procedure" });
    }).join("");
    return UI.SearchBar({ id: "consent-search", placeholder: "Search procedures", label: "Search procedures" }) + '<div id="search-results" aria-live="polite"></div><div id="page-body">' +
      '<p class="lede">What to explain, which complications to mention and how to write the consent, for each procedure. A teaching aid: always use your hospital\'s approved consent form.</p>' +
      langPicker(lc) +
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
  var BAND = { c: "Common", u: "Uncommon", r: "Rare" };
  function riskItem(r, lc) {
    var t = DATA.terms[r.term], s = tx(t.t, lc);
    var tag = r.band ? '<span class="cs-tag band-' + r.band + '">' + BAND[r.band] + "</span>" : (s.fallback ? '<span class="cs-tag">Not yet translated</span>' : "");
    return '<li class="cs-risk" data-term="' + esc(r.term) + '"><div class="cs-risk-row"><span class="cs-risk-main">' + inLang(s.text, s.fallback ? "en" : lc, "cs-native") +
      (lc !== "en" ? '<span class="cs-en">' + esc(t.t.en) + "</span>" : "") + "</span>" + tag + "</div></li>";
  }
  function ordered(p) {
    return p.risks.filter(function (r) { return !DATA.terms[r.term].general; }).concat(p.risks.filter(function (r) { return DATA.terms[r.term].general; }));
  }
  function risksHTML(p, lc) {
    var spec = p.risks.filter(function (r) { return !DATA.terms[r.term].general; }), gen = p.risks.filter(function (r) { return DATA.terms[r.term].general; });
    var anyBand = p.risks.some(function (r) { return r.band; });
    return (spec.length ? '<h3 class="sub-h">Specific to this procedure</h3><ol class="cs-risks">' + spec.map(function (r) { return riskItem(r, lc); }).join("") + "</ol>" : "") +
      (gen.length ? '<h3 class="sub-h">Also discuss (most operations)</h3><ol class="cs-risks" start="' + (spec.length + 1) + '">' + gen.map(function (r) { return riskItem(r, lc); }).join("") + "</ol>" : "") +
      (anyBand ? '<p class="cs-legend">Common: more than 5% · Uncommon: 1–5% · Rare: less than 1% (approximate).</p>' : "");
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

  /* ---- How to put this on paper: form state (memory only) ---- */
  function form(p) {
    return FORMS[p.id] || (FORMS[p.id] = { doctor: "", patient: "", pprefix: "", side: "", signer: "both", interpreter: false, ilang: "", iname: "", irel: "",
      witness: true, blood: true, extension: true, emergency: !!p.emergency, dx: {}, plain: {} });
  }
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
  function fill(str, lc, vals) {
    return str.replace(/\{(\w+)\}/g, function (m, k) {
      if (vals[k]) return "\u0003" + vals[k] + "\u0004";
      var ph = DATA.pattern.placeholders[k]; return "\u0001" + (ph ? (ph[lc] || ph.en) : k) + "\u0002";
    });
  }
  function htmlFill(s) { return esc(s).replace(/\u0001/g, '<span class="cs-ph">').replace(/\u0002/g, "</span>").replace(/\u0003/g, '<span class="cs-filled">').replace(/\u0004/g, "</span>"); }
  function textFill(s) { return s.replace(/\u0001/g, "[").replace(/\u0002/g, "]").replace(/[\u0003\u0004]/g, ""); }
  function cleanDoctor(v) { return v.trim().replace(/^(dr\.?|डॉ\.?|ડૉ\.?)\s*/i, ""); }
  function paperModel(p, lc) {
    var f = form(p);
    var vals = { operation: p.name, plain: fieldVal(f, "plain", lc, plainDefault(p, lc)).trim(), diagnosis: fieldVal(f, "dx", lc, dxDefault(p, lc)).trim(),
      doctor: cleanDoctor(f.doctor), patient: f.patient.trim(), side: f.side.trim(), language: f.ilang.trim(), interpreter: f.iname.trim(), relation: f.irel.trim() };
    var out = [];
    DATA.pattern.blocks.forEach(function (b) {
      if (b.toggle && !f[b.toggle]) return;
      var head = pronouns(b[lc] || b.en, lc, f.signer);
      var pp = patPrefix(f, lc);
      head = head.split("{doctor}").join(docPrefix(lc) + " {doctor}");
      if (pp) head = head.split("{patient}").join(pp + " {patient}");
      if (b.kind === "title") out.push({ kind: "title", text: head });
      else if (b.kind === "line") {
        if (b.id === "operation" && !vals.side) head = head.replace(/\s*\(\{side\}\)/, "");
        out.push({ kind: "line", text: fill(head, lc, vals) });
      }
      else if (b.kind === "aims") out.push({ kind: "list", text: head, items: p.aims.map(function (a) { return tx(DATA.aims[a].t, lc).text; }) });
      else if (b.kind === "risks") out.push({ kind: "list", text: head, items: ordered(p).map(function (r) { return tx(DATA.terms[r.term].t, lc).text; }) });
      else if (b.kind === "say") p.say.forEach(function (s) { out.push({ kind: "line", text: tx(s.t, lc).text }); });
      else if (b.kind === "signatures") {
        var sg = DATA.pattern.signature, fl = sg.fields;
        var rows = sg.roles.filter(function (r) {
          if (r.id === "patient") return f.signer !== "relatives";
          if (r.id.indexOf("relative") === 0) return f.signer !== "patient";
          if (r.id === "witness") return f.witness;
          if (r.id === "interpreter") return f.interpreter;
          return true;
        });
        out.push({ kind: "sign", rows: rows.map(function (r) {
          var filled = r.id === "patient" ? vals.patient : r.id === "doctor" ? vals.doctor : r.id === "interpreter" ? vals.interpreter : "";
          var pre = r.id === "doctor" ? docPrefix(lc) : r.id === "patient" ? patPrefix(f, lc) : "";
          return { role: r[lc] || r.en, fields: ["name"].concat(r.relation ? ["relation"] : []).concat(["sign", "date", "time"]).map(function (k) {
            return { label: fl[k][lc] || fl[k].en, pre: k === "name" ? pre : "", value: k === "name" ? filled : (k === "relation" && r.id === "interpreter" ? vals.relation : "") }; }) }; }) });
      }
    });
    return out;
  }
  function previewHTML(p, lc) {
    return paperModel(p, lc).map(function (b) {
      if (b.kind === "title") return '<p class="cs-p-title" lang="' + lc + '">' + esc(b.text) + "</p>";
      if (b.kind === "line") return '<p class="cs-p-line" lang="' + lc + '">' + htmlFill(b.text) + "</p>";
      if (b.kind === "list") return '<div class="cs-p-line"><p lang="' + lc + '">' + esc(b.text) + '</p><ol lang="' + lc + '">' + b.items.map(function (i) { return "<li>" + esc(i) + "</li>"; }).join("") + "</ol></div>";
      if (b.kind === "sign") return '<div class="cs-sign" lang="' + lc + '">' + b.rows.map(function (r) {
          return '<div class="cs-sign-row"><b>' + esc(r.role) + "</b>" + r.fields.map(function (f) {
            return '<span class="cs-sign-f">' + esc(f.label) + ":" + (f.value ? '<span class="cs-filled">' + esc((f.pre ? f.pre + " " : "") + f.value) + "</span>" : (f.pre ? '<span class="cs-filled">' + esc(f.pre) + "</span>" : "") + "<i></i>") + "</span>"; }).join("") + "</div>"; }).join("") + "</div>";
      return "";
    }).join("");
  }
  function paperText(p, lc) {
    return paperModel(p, lc).map(function (b) {
      if (b.kind === "title") return b.text;
      if (b.kind === "line") return textFill(b.text);
      if (b.kind === "list") return b.text + "\n" + b.items.map(function (i, k) { return (k + 1) + ". " + i; }).join("\n");
      if (b.kind === "sign") return b.rows.map(function (r) { return r.role + "\n" + r.fields.map(function (f) { return "  " + f.label + ": " + (f.pre ? f.pre + " " : "") + (f.value || "____________"); }).join("\n"); }).join("\n\n");
      return "";
    }).filter(Boolean).join("\n\n");
  }
  function input(id, label, value, o) {
    o = o || {};
    var tag = o.multiline ? '<textarea rows="3"' : '<input type="text"';
    return '<div class="cs-field"><label for="csf-' + id + '">' + esc(label) + "</label>" + tag + ' id="csf-' + id + '" data-cs-field="' + id + '" autocomplete="off"' +
      (o.lang ? ' lang="' + esc(o.lang) + '"' : "") + (o.placeholder ? ' placeholder="' + esc(o.placeholder) + '"' : "") + (o.multiline ? ">" + esc(value) + "</textarea>" : ' value="' + esc(value) + '">') +
      (o.reset ? '<button type="button" class="cs-reset" data-cs-reset="' + id + '">Use suggested text</button>' : "") + "</div>";
  }
  function prefixed(id, label, pre, value) {
    return '<div class="cs-field"><label for="csf-' + id + '">' + esc(label) + '</label><div class="cs-prefixed">' + pre +
      '<input type="text" id="csf-' + id + '" data-cs-field="' + id + '" autocomplete="off" value="' + esc(value) + '"></div></div>';
  }
  function check(id, label, on) {
    return '<label class="cs-check-row"><input type="checkbox" data-cs-toggle="' + id + '"' + (on ? " checked" : "") + "><span>" + esc(label) + "</span></label>";
  }
  function paperHTML(p, lc) {
    var f = form(p), ph = DATA.pattern.placeholders;
    var signer = '<div class="cs-field"><span class="cs-field-l" id="cs-signer-l">Who is signing</span><div class="segmented" role="group" aria-labelledby="cs-signer-l">' +
      [["patient", "Patient"], ["relatives", "Relatives"], ["both", "Both"]].map(function (o) {
        return '<button type="button" data-act="consent-signer" data-value="' + o[0] + '" aria-pressed="' + (f.signer === o[0]) + '">' + o[1] + "</button>"; }).join("") + "</div></div>";
    var details = '<div class="cs-form">' +
      '<p class="cs-form-note">' + UI.icon("info") + "<span>What you type stays on this screen only. It is not saved on the device.</span></p>" +
      '<div class="cs-form-grid">' + prefixed("doctor", "Doctor's name", '<span class="cs-pre" aria-hidden="true">' + esc(docPrefix("en")) + "</span>", f.doctor) +
        prefixed("patient", "Patient's name", '<select class="cs-pre-sel" data-cs-field="pprefix" aria-label="Patient title"><option value="">Title</option>' +
          ((DATA.prefixes || {}).patient || []).map(function (o) { return '<option value="' + esc(o.id) + '"' + (f.pprefix === o.id ? " selected" : "") + ">" + esc(o.en) + "</option>"; }).join("") + "</select>", f.patient) + "</div>" +
      input("dx", "Diagnosis in simple words (" + langOf(lc).name + ")", fieldVal(f, "dx", lc, dxDefault(p, lc)), { multiline: true, lang: lc, reset: !!p.diagnosis, placeholder: ph.diagnosis[lc] || ph.diagnosis.en }) +
      input("plain", "Operation in simple words (" + langOf(lc).name + ")", fieldVal(f, "plain", lc, plainDefault(p, lc)), { multiline: true, lang: lc, reset: true }) +
      input("side", "Side / level", f.side, { placeholder: "e.g. left, L4–L5" }) + signer +
      '<div class="cs-checks">' +
        check("emergency", "Emergency, life-saving operation", f.emergency) +
        check("interpreter", "Interpreter used", f.interpreter) +
        '<div class="cs-interp"' + (f.interpreter ? "" : " hidden") + '><div class="cs-form-grid">' + input("ilang", "Language used", f.ilang) + input("iname", "Interpreter's name", f.iname) + "</div>" + input("irel", "Interpreter's relation or role", f.irel) + "</div>" +
        check("witness", "Witness present", f.witness) +
        check("blood", "Blood transfusion may be needed", f.blood) +
        check("extension", "Additional procedure if something unexpected is found", f.extension) +
      "</div></div>";
    return details + '<h3 class="sub-h">Preview</h3><div class="cs-paper" id="cs-preview">' + previewHTML(p, lc) + "</div>" +
      '<div class="btn-row cs-copy-row">' + UI.PrimaryButton({ label: "Copy text", icon: "copy", act: "consent-copy", data: { id: p.id } }) + "</div>" +
      '<p class="cs-legend"><span class="cs-ph">Highlighted</span> blanks are filled in by hand; <span class="cs-filled">underlined</span> text comes from the details above.</p>';
  }
  function procedureBody(p, store) {
    var lc = currentLang(store), spec = DATA.specById[p.specialty];
    var head = '<div class="detail-head"><p class="abbr cs-head">' + esc(p.name) + '</p><div class="badges"><a href="#/consent/c/' + esc(spec.id) + '" data-nav>' + esc(spec.name) + "</a></div>" + relatedHTML(p) + "</div>";
    var notes = p.notes.length ? UI.Collapsible({ key: "cs-notes", title: "Points for this procedure", icon: "bulb", count: p.notes.length, body: bulletList(p.notes) }) : "";
    return head + langPicker(lc) + '<div id="cs-review">' + reviewBanner(lc) + "</div>" +
      '<div class="cs-stack" data-proc="' + esc(p.id) + '">' +
      UI.Collapsible({ key: "cs-explain", title: "What to explain", icon: "compass", body: explainHTML(p, lc) }) +
      UI.Collapsible({ key: "cs-risks", title: "Complications to explain", icon: "warning", count: p.risks.length, body: risksHTML(p, lc) }) +
      notes +
      UI.Collapsible({ key: "cs-dontforget", title: "Don't forget", icon: "consent", open: false, count: DATA.checklist.reduce(function (n, c) { return n + c.items.length; }, 0),
        body: DATA.checklist.map(function (c) { return '<h3 class="sub-h">' + esc(c.title) + "</h3>" + bulletList(c.items.map(function (i) { return i.text; })); }).join("") }) +
      UI.Collapsible({ key: "cs-paper", title: "How to put this on paper", icon: "guide", open: false, cls: "cs-paper-sec", body: paperHTML(p, lc) }) +
      "</div>" +
      '<p class="fineprint">A teaching aid. Use your hospital\'s approved consent form.</p>';
  }

  /* ---- form events (self-contained; only the procedure page has these controls) ---- */
  function ctx(el) {
    var host = el.closest("[data-proc]"); if (!host || !DATA) return null;
    var p = DATA.byId[host.getAttribute("data-proc")]; if (!p) return null;
    var lc = langOf((global.Store && global.Store.get().consentLang) || "en").code;
    return { p: p, lc: lc, f: form(p) };
  }
  function refreshPreview(c) { var pv = document.getElementById("cs-preview"); if (pv) pv.innerHTML = previewHTML(c.p, c.lc); }
  document.addEventListener("input", function (ev) {
    var k = ev.target.getAttribute && ev.target.getAttribute("data-cs-field"); if (!k) return;
    var c = ctx(ev.target); if (!c) return;
    if (k === "dx" || k === "plain") c.f[k][c.lc] = ev.target.value; else c.f[k] = ev.target.value;
    refreshPreview(c);
  });
  document.addEventListener("change", function (ev) {
    var k = ev.target.getAttribute && ev.target.getAttribute("data-cs-toggle"); if (!k) return;
    var c = ctx(ev.target); if (!c) return;
    c.f[k] = ev.target.checked;
    if (k === "interpreter") { var box = document.querySelector(".cs-interp"); if (box) box.hidden = !ev.target.checked; }
    refreshPreview(c);
  });
  document.addEventListener("click", function (ev) {
    var b = ev.target.closest && ev.target.closest("[data-cs-reset], [data-act='consent-signer']"); if (!b) return;
    var c = ctx(b); if (!c) return;
    if (b.hasAttribute("data-cs-reset")) {
      var k = b.getAttribute("data-cs-reset"); delete c.f[k][c.lc];
      var el = document.getElementById("csf-" + k); if (el) el.value = k === "dx" ? dxDefault(c.p, c.lc) : plainDefault(c.p, c.lc);
    } else {
      c.f.signer = b.getAttribute("data-value");
      b.parentNode.querySelectorAll("button").forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
    }
    refreshPreview(c);
  });

  global.Consent = { load: load, rootBody: rootBody, specialtyBody: specialtyBody, procedureBody: procedureBody, checklistBody: checklistBody,
    renderSearch: renderSearch, paperText: paperText, data: function () { return DATA; }, langOf: function (c) { return langOf(c); } };
})(window);
