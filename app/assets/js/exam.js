/* =========================================================================
   Insula Neuro Score — Exam & viva
   Specialties → the protocols, medicines and scores most asked in vivas (ranked lists that open the app's own
   pages) and revision notes grouped by area → note page: key points, pitfalls, Verify notes, links, sources.
   Content: content/exam.json (built by content_src/exam/build_exam.py). Nothing is stored.
   ========================================================================= */
(function (global) {
  "use strict";
  var UI = global.UI, esc = UI.esc;
  var DATA = null, LOADING = null, NAMES = { scores: {}, drugs: {}, protocols: {}, consent: {} };
  var GLYPH = { neurology: "neurology", neurosurgery: "tbi", neuroanaesthesia: "consciousness", neurocritical: "icu" };

  function load(loadJSON) {
    if (DATA) return Promise.resolve(DATA);
    if (!LOADING) LOADING = loadJSON("content/exam.json").then(function (d) {
      if (!d || !Array.isArray(d.topics) || !Array.isArray(d.specialties)) throw new Error("Exam topics format is invalid");
      d.byId = {}; d.topics.forEach(function (t) { d.byId[t.id] = t; });
      d.specById = {}; d.specialties.forEach(function (s) { d.specById[s.id] = s; });
      d.sources = d.sources || {};
      DATA = d; return d;
    }).catch(function (e) { LOADING = null; throw e; });
    return LOADING;
  }
  function topicsIn(spec) { return DATA.topics.filter(function (t) { return t.specialty === spec; }); }
  /** names of linked items, set by the app from the catalogue, drugs and consent data that are loaded */
  function setNames(kind, map) { NAMES[kind] = map || {}; }

  function row(t, withSpec) {
    var sub = (withSpec && DATA.specById[t.specialty] ? DATA.specById[t.specialty].name + " · " : "") + t.summary;
    return '<li class="score-card"><a class="open" href="#/exam/t/' + esc(t.id) + '" data-nav><span class="row-icon" aria-hidden="true">' + UI.icon("viva") +
      '</span><span class="text"><span class="title">' + esc(t.title) + '</span><span class="sub">' + esc(sub) + "</span></span>" + UI.icon("chevron", "chev") + "</a></li>";
  }
  function blk(title, body, cls) { return '<section class="blk' + (cls ? " " + cls : "") + '">' + (title ? '<h3 class="blk-h">' + esc(title) + "</h3>" : "") + body + "</section>"; }
  function pending(txt) { return '<span class="rv"><span class="rv-dot" aria-hidden="true"></span>' + esc(txt) + "</span>"; }
  function note(txt) { return '<p class="drug-note">' + esc(txt) + "</p>"; }
  function searchBlock() {
    return UI.SearchBar({ id: "exam-search", placeholder: "Search revision notes", label: "Search exam revision notes" }) + '<div id="exam-results" aria-live="polite"></div>';
  }

  /* ---------------- lists ---------------- */
  function rootBody() {
    var cards = DATA.specialties.map(function (s) {
      var e = s.essentials || {}, n = (e.protocols || []).length + (e.drugs || []).length;
      return UI.CategoryCard({ category: { name: s.name, glyph: s.glyph || GLYPH[s.id] || "guide", description: n ? "Most-asked protocols, medicines and scores, and revision notes" : s.blurb },
        href: "#/exam/s/" + s.id, count: topicsIn(s.id).length, noun: "note" });
    }).join("");
    return UI.PageHead({ kicker: "Revision", title: "Exam & viva", sub: "For each specialty: the protocols, medicines and scores examiners ask about most, and short revision notes." }) +
      searchBlock() + '<div id="page-body">' +
      (DATA.specialties.length ? UI.Section({ id: "exam-specs", title: "Specialties", body: '<div class="category-grid">' + cards + "</div>" })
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
      return in_.length ? UI.Acc("area-" + i, a, '<ul class="card-list exam-list">' + in_.map(function (t) { return row(t); }).join("") + "</ul>", false, in_.length) : "";
    }).join("");
    return '<div class="acc-page exam-spec">' + UI.PageHead({ kicker: "Exam & viva", title: sp.name, sub: sp.blurb, meta: "<span>" + ts.length + " revision note" + (ts.length === 1 ? "" : "s") + "</span>" }) +
      searchBlock() + '<div id="page-body">' +
      (secs ? '<h3 class="sub-h group-h">Most asked in vivas</h3>' + UI.AccGroup(secs, false) + (DATA.essentials_note ? note(DATA.essentials_note) : "") : "") +
      (ts.length ? '<h3 class="sub-h group-h">Revision notes</h3>' + UI.AccGroup(notes) : (secs ? "" : UI.EmptyState({ icon: "viva", title: "No topics yet", message: "Topics for " + sp.name + " will appear here." }))) +
      "</div></div>";
  }

  /* ---------------- topic page ---------------- */
  function order(t) {
    var o = [];
    function add(list) { (list || []).forEach(function (s) { if (o.indexOf(s) < 0) o.push(s); }); }
    t.points.forEach(function (p) { add(p.src); }); add(t.src);
    return o;
  }
  function cite(list, o) { return list && list.length ? '<sup class="drug-ref">' + list.map(function (s) { return "[" + (o.indexOf(s) + 1) + "]"; }).join("") + "</sup>" : ""; }
  var REL = [["scores", "Scores", function (id) { return "#/guide/s/" + id; }], ["drugs", "Drugs", function (id) { return "#/drugs/d/" + id; }],
             ["protocols", "Protocols", function (id) { return "#/drugs/t/" + id; }], ["consent", "Consent", function (id) { return "#/consent/p/" + id; }]];
  function related(t) {
    var r = t.related || {}, rows = REL.filter(function (k) { return (r[k[0]] || []).length; }).map(function (k) {
      return '<div class="exam-rel"><span class="exam-rel-k">' + k[1] + '</span><div class="drug-chips">' + r[k[0]].map(function (id) {
        return '<a class="chip-link" href="' + k[2](id) + '" data-nav>' + esc(NAMES[k[0]][id] || id.replace(/-/g, " ")) + "</a>"; }).join("") + "</div></div>";
    });
    return rows.join("");
  }
  function topicBody(t) {
    var o = order(t), sp = DATA.specById[t.specialty] || { name: "" };
    var secs = UI.Acc("points", "Key points", '<ul class="acc-list">' + t.points.map(function (p) { return "<li>" + esc(p.text) + cite(p.src, o) + "</li>"; }).join("") + "</ul>", true, t.points.length) +
      ((t.pitfalls || []).length ? UI.Acc("pitfalls", "Pitfalls", '<ul class="acc-list is-serious">' + t.pitfalls.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>") : "") +
      UI.Acc("related", "Related in the app", related(t)) +
      ((t.verify || []).length ? UI.Acc("verify", "Points to verify", '<ul class="acc-list exam-verify">' + t.verify.map(function (x) { return '<li><span class="drug-check">Verify: ' + esc(x) + "</span></li>"; }).join("") + "</ul>") : "") +
      UI.Acc("sources", "Sources", '<ol class="drug-sources">' + o.map(function (s) { return "<li>" + esc(DATA.sources[s] || s) + "</li>"; }).join("") + "</ol>" + note(DATA.disclaimer), false, o.length);
    return '<div class="drug-topic exam-topic acc-page">' + UI.PageHead({ cls: "mono-hero", kicker: "Exam & viva · " + sp.name + " · " + t.area, title: t.title, sub: t.summary,
        meta: pending("Pending clinical review") + "<span>" + o.length + " source" + (o.length === 1 ? "" : "s") + "</span>" }) + UI.AccGroup(secs) + "</div>";
  }

  /* ---------------- search (app-wide and inside this section) ---------------- */
  function hay(t) {
    if (!t._hay) t._hay = [t.summary].concat(t.points.map(function (p) { return p.text; }), t.pitfalls || []).join(" | ").toLowerCase();
    return t._hay;
  }
  /** Same scale as the other kinds: 0 exact title, 1 starts with, 2 a word starts with, 3 title contains, 4 keyword,
      5 area, 6 keyword contains, 7 summary, 8 anywhere. Two-letter queries match titles and keywords only. */
  function rank(q, spec) {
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
  function renderSearch(q, spec) {
    var res = document.getElementById("exam-results"), body = document.getElementById("page-body"), clear = document.querySelector(".searchbar .clear");
    if (clear) clear.hidden = !q;
    if (!res) return;
    if (!String(q || "").trim()) { res.innerHTML = ""; if (body) body.hidden = false; return; }
    var hits = rank(q, spec); if (body) body.hidden = true;
    res.innerHTML = UI.Section({ id: "exam-hits", title: hits.length + " topic" + (hits.length === 1 ? "" : "s"),
      body: hits.length ? UI.CardList(hits.map(function (h) { return row(h.item, !spec); }), "Exam topics found")
        : UI.EmptyState({ icon: "search", title: "No matching topics", message: "Try a condition (status epilepticus), a test (nerve conduction) or a drug (mannitol)." }) });
  }

  global.Exam = { load: load, data: function () { return DATA; }, setNames: setNames, rootBody: rootBody, specialtyBody: specialtyBody, topicBody: topicBody,
    row: row, rank: rank, renderSearch: renderSearch };
})(window);
