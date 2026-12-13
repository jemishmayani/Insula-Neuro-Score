/* =========================================================================
   Insula Neuro Score — Consent guide
   Sub-specialties → procedures → procedure page (what to explain, complications in the chosen
   language, points not to forget, and "How to put this on paper").
   Content: content/consent.json (built from content_src/consent). Languages come from its registry,
   so a new language needs content only, not code. No patient data is entered or stored.
   ========================================================================= */
(function (global) {
  "use strict";
  var UI = global.UI, esc = UI.esc;
  var DATA = null, LOADING = null;

  function load(loadJSON) {
    if (DATA) return Promise.resolve(DATA);
    if (!LOADING) LOADING = loadJSON("content/consent.json").then(function (d) {
      if (!d || !Array.isArray(d.procedures) || !Array.isArray(d.languages)) throw new Error("Consent content format is invalid");
      d.byId = {}; d.procedures.forEach(function (p) { d.byId[p.id] = p; });
      d.specById = {}; d.specialties.forEach(function (s) { d.specById[s.id] = s; });
      DATA = d; return d;
    }).catch(function (e) { LOADING = null; throw e; });
    return LOADING;
  }
  function langOf(code) { return DATA.languages.filter(function (l) { return l.code === code; })[0] || DATA.languages[0]; }
  function currentLang(store) { var c = store.get().consentLang; return langOf(c).code; }
  /** Text in language `lc`, falling back to English (flagged) if a future language lacks a string. */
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

  /* ---------------- screens ---------------- */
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
    var list = procsIn(spec.id);
    return '<p class="lede">' + esc(spec.description) + "</p>" + UI.Section({ id: "procs", title: list.length + " procedure" + (list.length === 1 ? "" : "s"),
      body: UI.CardList(list.map(function (p) { return procRow(p, false); }), spec.name) });
  }
  function checklistHTML(open) {
    return DATA.checklist.map(function (c) {
      return UI.Collapsible({ key: "cs-check-" + c.id, title: c.title, count: c.items.length, icon: c.id === "avoid" ? "warning" : "consent", open: open, cls: "cs-check" + (c.id === "avoid" ? " is-avoid" : ""),
        body: '<ul class="cs-check-list">' + c.items.map(function (i) {
          return "<li><span>" + esc(i.text) + "</span></li>"; }).join("") + "</ul>" });
    }).join('<div class="cs-gap"></div>');
  }
  function srcShort(s) { return { law: "Supreme Court 2008", draft: "Your drafts", form: "Hospital form", practice: "Good practice" }[s] || s; }
  function checklistBody() {
    return '<p class="lede">General points for any neurosurgical consent.</p>' + checklistHTML(true) +
      '<p class="fineprint">References: ' + esc(DATA.checkSources.law) + "; your department's consent drafts; a reference hospital consent form. This is a teaching aid, not legal advice; follow your hospital's consent policy.</p>";
  }

  /* ---- procedure page ---- */
  function riskItem(r, lc) {
    var t = DATA.terms[r.term], s = tx(t.t, lc);
    var tags = (r.band ? '<span class="cs-tag band-' + r.band + '">' + esc({ c: "Common", u: "Uncommon", r: "Rare" }[r.band]) + "</span>" : "") +
      (s.fallback ? '<span class="cs-tag">Not yet translated</span>' : "");
    return '<li class="cs-risk" data-term="' + esc(r.term) + '"><span class="cs-risk-main">' + inLang(s.text, s.fallback ? "en" : lc, "cs-native") +
      (lc !== "en" ? '<span class="cs-en">' + esc(t.t.en) + "</span>" : "") + "</span>" + (tags ? '<span class="cs-tags">' + tags + "</span>" : "") + "</li>";
  }
  /** Specific risks first, then those common to most operations (same order on screen and on paper). */
  function ordered(p) {
    return p.risks.filter(function (r) { return !DATA.terms[r.term].general; }).concat(p.risks.filter(function (r) { return DATA.terms[r.term].general; }));
  }
  function risksHTML(p, lc) {
    var spec = p.risks.filter(function (r) { return !DATA.terms[r.term].general; }), gen = p.risks.filter(function (r) { return DATA.terms[r.term].general; });
    var anyBand = p.risks.some(function (r) { return r.band; });
    var legend = anyBand ? '<p class="cs-legend"><b>Common / Uncommon / Rare</b>: more than 5% / 1–5% / less than 1%, from the reference hospital form; not independently verified.</p>' : "";
    return (spec.length ? '<h3 class="sub-h">Specific to this procedure</h3><ol class="cs-risks">' + spec.map(function (r) { return riskItem(r, lc); }).join("") + "</ol>" : "") +
      (gen.length ? '<h3 class="sub-h">Also discuss (most operations)</h3><ol class="cs-risks" start="' + (spec.length + 1) + '">' + gen.map(function (r) { return riskItem(r, lc); }).join("") + "</ol>" : "") + legend;
  }
  function explainHTML(p, lc) {
    var plain = tx(p.plain.t, lc);
    return '<h3 class="sub-h">Purpose</h3><ol class="cs-aims">' + p.aims.map(function (a) {
        var t = DATA.aims[a], s = tx(t.t, lc);
        return "<li>" + inLang(s.text, lc, "cs-native") + (lc !== "en" ? '<span class="cs-en">' + esc(t.t.en) + "</span>" : "") + "</li>"; }).join("") + "</ol>" +
      '<h3 class="sub-h">In simple words</h3><p class="cs-plain">' + inLang(plain.text, lc, "cs-native") + "</p>" +
      (lc !== "en" ? '<p class="cs-en">' + esc(p.plain.t.en) + "</p>" : "");
  }
  /* ---- How to put this on paper ---- */
  function fill(str, lc, vals) {
    return str.replace(/\{(\w+)\}/g, function (m, k) {
      if (vals[k] != null) return vals[k];
      var ph = DATA.pattern.placeholders[k]; return "\u0001" + (ph ? (ph[lc] || ph.en) : k) + "\u0002";
    });
  }
  function htmlFill(s) { return esc(s).replace(/\u0001/g, '<span class="cs-ph">').replace(/\u0002/g, "</span>"); }
  function textFill(s) { return s.replace(/\u0001/g, "[").replace(/\u0002/g, "]"); }
  /** Returns [{kind, origin, why, optional, text|items|rows}] for the chosen language. */
  function paperModel(p, lc) {
    var vals = { operation: p.name, plain: tx(p.plain.t, lc).text }, out = [];
    DATA.pattern.blocks.forEach(function (b) {
      var head = b[lc] || b.en;
      if (b.kind === "title") out.push({ kind: "title", origin: b.origin, text: head });
      else if (b.kind === "line") out.push({ kind: "line", origin: b.origin, why: b.why, optional: !!b.optional, text: fill(head, lc, vals) });
      else if (b.kind === "aims") out.push({ kind: "list", origin: b.origin, text: head, items: p.aims.map(function (a) { return tx(DATA.aims[a].t, lc).text; }) });
      else if (b.kind === "risks") out.push({ kind: "list", origin: b.origin, text: head, items: ordered(p).map(function (r) { return tx(DATA.terms[r.term].t, lc).text; }) });
      else if (b.kind === "say") p.say.forEach(function (s) { out.push({ kind: "line", origin: s.origin, text: tx(s.t, lc).text, why: s.origin === "recommended" ? "Suggested for this procedure." : null }); });
      else if (b.kind === "signatures") {
        var sg = DATA.pattern.signature, f = sg.fields;
        out.push({ kind: "sign", origin: b.origin, rows: sg.roles.map(function (r) {
          return { role: r[lc] || r.en, fields: ["name"].concat(r.relation ? ["relation"] : []).concat(["sign", "date", "time"]).map(function (k) { return f[k][lc] || f[k].en; }) }; }) });
      }
    });
    return out;
  }
  function paperHTML(p, lc) {
    var m = paperModel(p, lc), n = 0;
    var tag = function () { return ""; };
    var body = m.map(function (b) {
      if (b.kind === "title") return '<p class="cs-p-title" lang="' + lc + '">' + esc(b.text) + "</p>";
      if (b.kind === "line") return '<div class="cs-p-line"><p lang="' + lc + '">' + htmlFill(b.text) + "</p>" + (b.optional ? '<span class="cs-tag">Only if an interpreter was used</span>' : "") + "</div>";
      if (b.kind === "list") return '<div class="cs-p-line"><p lang="' + lc + '">' + esc(b.text) + '</p><ol lang="' + lc + '">' + b.items.map(function (i) { return "<li>" + esc(i) + "</li>"; }).join("") + "</ol>" + tag(b) + "</div>";
      if (b.kind === "sign") return '<div class="cs-p-line"><div class="cs-sign" lang="' + lc + '">' + b.rows.map(function (r) {
          return '<div class="cs-sign-row"><b>' + esc(r.role) + "</b>" + r.fields.map(function (f) { return '<span class="cs-sign-f">' + esc(f) + ":<i></i></span>"; }).join("") + "</div>"; }).join("") + "</div>" + tag(b) + "</div>";
      return "";
    }).join("");
    return '<p class="cs-legend">The sentence pattern for writing this consent in ' + esc(langOf(lc).name) + '. <span class="cs-ph">Highlighted</span> parts are filled in at the bedside. Write the risk list in full; do not shorten it.</p>' +
      '<div class="cs-paper">' + body + "</div>" +
      '<div class="btn-row" style="margin-top:var(--space-3)">' + UI.SecondaryButton({ label: "Copy text", icon: "copy", act: "consent-copy", data: { id: p.id } }) + "</div>";
  }
  function paperText(p, lc) {
    return paperModel(p, lc).map(function (b) {
      if (b.kind === "title") return b.text.toUpperCase ? b.text : b.text;
      if (b.kind === "line") return textFill(b.text);
      if (b.kind === "list") return b.text + "\n" + b.items.map(function (i, k) { return (k + 1) + ". " + i; }).join("\n");
      if (b.kind === "sign") return b.rows.map(function (r) { return r.role + "\n" + r.fields.map(function (f) { return "  " + f + ": ____________"; }).join("\n"); }).join("\n\n");
      return "";
    }).filter(Boolean).join("\n\n");
  }
  function procedureBody(p, store) {
    var lc = currentLang(store), spec = DATA.specById[p.specialty];
    var srcs = p.sources.map(function (s) { return DATA.sourceLabels[s]; }).join(" + ");
    var head = '<div class="detail-head"><p class="abbr cs-head">' + esc(p.name) + '</p><div class="badges">' + UI.StatusBadge({ tone: "primary", label: "Consent guide", icon: false }) +
      '<a href="#/consent/c/' + esc(spec.id) + '" data-nav>' + esc(spec.name) + "</a></div></div>";
    var notes = p.notes.length ? UI.Collapsible({ key: "cs-notes", title: "Points for this procedure", icon: "bulb", count: p.notes.length,
      body: '<ul class="cs-check-list">' + p.notes.map(function (n) { return "<li><span>" + esc(n) + "</span></li>"; }).join("") + "</ul>" }) : "";
    return head + langPicker(lc) + '<div id="cs-review">' + reviewBanner(lc) + "</div>" +
      '<div class="cs-stack">' +
      UI.Collapsible({ key: "cs-explain", title: "What to explain", icon: "compass", body: explainHTML(p, lc) }) +
      UI.Collapsible({ key: "cs-risks", title: "Complications to explain", icon: "warning", count: p.risks.length, body: risksHTML(p, lc) }) +
      notes +
      UI.Collapsible({ key: "cs-dontforget", title: "Don't forget", icon: "consent", open: false, count: DATA.checklist.reduce(function (n, c) { return n + c.items.length; }, 0),
        body: DATA.checklist.map(function (c) { return '<h3 class="sub-h">' + esc(c.title) + '</h3><ul class="cs-check-list">' + c.items.map(function (i) { return "<li><span>" + esc(i.text) + "</span></li>"; }).join("") + "</ul>"; }).join("") }) +
      UI.Collapsible({ key: "cs-paper", title: "How to put this on paper", icon: "guide", open: false, cls: "cs-paper-sec", body: paperHTML(p, lc) }) +
      "</div>" +
      '<p class="fineprint">Sources: ' + esc(srcs) + ". Patient and doctor names in the drafts are not reproduced. " + esc(DATA.status) + " Teaching aid only; use your hospital's approved consent form.</p>";
  }

  global.Consent = { load: load, rootBody: rootBody, specialtyBody: specialtyBody, procedureBody: procedureBody, checklistBody: checklistBody,
    renderSearch: renderSearch, paperText: paperText, data: function () { return DATA; }, langOf: function (c) { return langOf(c); } };
})(window);
