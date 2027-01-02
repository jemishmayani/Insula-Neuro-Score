/* =========================================================================
   Insula Neuro Score — App shell (Phase 1)
   Screens: Home (hero, tiles) · Calculate · Guide · Score detail (Calculate/Guide) · Consent ·
   Case notes · Favourites · Settings. No calculator logic, no patient data stored; the only network use is the optional update check in Settings → About.
   ========================================================================= */
(function () {
  "use strict";
  var UI = window.UI, Store = window.Store, esc = UI.esc;
  var Android = window.Android || null;
  var root = document.getElementById("app"), live = document.getElementById("live");
  var CATALOG = null, SCORE_CACHE = {}, SESSION_ANSWERS = {}, SESSION_SEEN = {};   // answers live only in memory (no patient data persisted); SEEN: when they last changed
  function loadJSON(path) {
    return fetch(path, { cache: "no-store" }).then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); });
  }
  var SCORE_CACHE_MAX = 12, SCORE_CACHE_ORDER = [];
  function cacheScore(id, sc) {
    SCORE_CACHE[id] = sc; SCORE_CACHE_ORDER = [id].concat(SCORE_CACHE_ORDER.filter(function (x) { return x !== id; }));
    while (SCORE_CACHE_ORDER.length > SCORE_CACHE_MAX) delete SCORE_CACHE[SCORE_CACHE_ORDER.pop()];
  }
  window.__insDebug = { cacheSize: function () { return Object.keys(SCORE_CACHE).length; } };
  function loadScore(id) {
    if (SCORE_CACHE[id]) { cacheScore(id, SCORE_CACHE[id]); return Promise.resolve(SCORE_CACHE[id]); }
    return loadJSON("content/scores/" + encodeURIComponent(id) + ".json").then(function (sc) {
      var errs = window.InsulaEngine.engine.validateScore(sc);
      if (errs.length) throw new Error("Score content failed validation: " + errs.slice(0, 3).join("; "));
      cacheScore(id, sc); return sc;
    });
  }
  function scoreLinks(tabDefault) {
    return function (id, tab) {
      var s = score(id); if (!s) return null;
      return { href: "#/" + (tab || tabDefault) + "/s/" + id, label: s.abbreviation };
    };
  }
  var TABS = [
    { id: "home", label: "Home", icon: "home", href: "#/home" },
    { id: "calculate", label: "Scores", icon: "calculate", href: "#/calculate" },
    { id: "protocols", label: "Protocols", icon: "guide", href: "#/drugs/protocols" },
    { id: "drugs", label: "Drugs", icon: "pill", href: "#/drugs" },
    { id: "consent", label: "Consent", icon: "consent", href: "#/consent" }
  ];
  var GUIDE_SECTIONS = [["overview", "Overview"], ["purpose", "Purpose"], ["population", "Intended population"], ["when", "When to use"], ["calculation", "Calculation"],
    ["interpretation", "Interpretation"], ["context", "Clinical context"], ["limitations", "Limitations"], ["confounders", "Confounders"], ["mistakes", "Common mistakes"],
    ["boundaries", "What it does not tell you"], ["related", "Related scores"], ["version", "Version"], ["sources", "Sources"]];
  var RELATED = [], GUIDE_CACHE = {};   // clinical clusters (content/related.json)
  var HOME_SECTION_META = {
    favorites: { title: "Favourite scores", kind: "score", emptyTitle: "No favourite scores yet.", empty: "Add a score to Favourites for one-tap access.", icon: "star",
                 action: { label: "Browse calculators", href: "#/calculate", icon: "calculate" }, editable: true, picker: "favorites" },
    favoriteGuides: { title: "Favourite guides", kind: "guide", emptyTitle: "No favourite guides yet.", empty: "Save a guide to Favourites to reopen it in one tap.", icon: "guide",
                 action: { label: "Browse guides", href: "#/guide", icon: "guide" }, editable: true, picker: "favoriteGuides" },
    recentCalc: { title: "Recently used calculators", kind: "score", emptyTitle: "No recent calculations.", empty: "Scores you calculate appear here. Only the score and time are kept on this device, never your inputs.", icon: "clock", recent: true },
    recentGuide: { title: "Recently viewed guides", kind: "guide", emptyTitle: "No recently viewed guides.", empty: "Guides you open appear here.", icon: "clock", recent: true },
    recentConsent: { title: "Recently opened consents", kind: "consent", emptyTitle: "No recently opened consents.", empty: "Consent pages you open appear here. Only the procedure and the time are kept, never names typed into the forms.", icon: "clock", recent: true },
    recentRefs: { title: "Recently opened pages", kind: "ref", emptyTitle: "No recently opened pages.", empty: "Protocols, drugs, library and exam pages you open appear here.", icon: "clock", recent: true },
    favoriteRefs: { title: "Favourite pages", kind: "ref", emptyTitle: "No favourite pages yet.", empty: "Tap the star on a protocol, drug, consent, library, exam or document page to keep it here.", icon: "star" },
    priorityScores: { title: "Priority scores", kind: "score", emptyTitle: "No priority scores yet.", empty: "Promote the scores you use most so they appear on Home in your order.", icon: "pin",
                 action: { label: "Choose priority scores", href: "#/settings/pick/priorityScores", icon: "plus" }, editable: true, picker: "priorityScores" },
    urgent: { title: "Urgent protocols", kind: "protocol" },
    priorityGroups: { title: "Priority groups", kind: "group", emptyTitle: "No priority groups yet.", empty: "Promote score groups to Home for quick access.", icon: "pin",
                 action: { label: "Choose priority groups", href: "#/settings/pick/priorityGroups", icon: "plus" }, editable: true, picker: "priorityGroups" }
  };
  var homeEdit = {};   // section id → edit mode on/off (session only)

  /* Home tiles: what the bottom bar does not already open. */
  var TILES = [
    { id: "infusion", label: "Infusions", icon: "drip", href: "#/infusion" },
    { id: "library", label: "Library", icon: "library", href: "#/library" },
    { id: "documents", label: "Documents", icon: "doc", href: "#/documents" },
    { id: "notes", label: "Case notes", icon: "notes", href: "#/notes" },
    { id: "quick", label: "Quick exam", icon: "exam", href: "#/calculate/c/quick-exam" },
    { id: "exam", label: "Exam & viva", icon: "viva", href: "#/exam" },
    { id: "timers", label: "Timers", icon: "clock", href: "#/timers" },
    { id: "favorites", label: "Favourites", icon: "star", href: "#/favorites" },
    { id: "recents", label: "Recents", icon: "history", href: "#/recents" }
  ];

  /* Case notes: scores grouped for one admission. Memory only: never written to device storage,
     gone when the app closes or the resident taps Clear. One line per score (a recalculation replaces it). */
  var CASE = [], CASE_FREE = "";
  function caseLine(sc, r) {
    var main = r.shareText || (sc.abbreviation + " " + r.display);
    if (r.formula && main.indexOf(r.formula) < 0 && r.status === "complete") main += " (" + r.formula + ")";
    return main;
  }
  /* One line per score and label: the same score can be kept per limb, side or time (e.g. MRC power, right upper limb). */
  function caseAdd(sc, r, o) {
    o = o || {};
    var label = (o.label || "").trim(), key = sc.id + "|" + label.toLowerCase();
    var line = label ? caseLine(sc, r).replace(sc.abbreviation, sc.abbreviation + " (" + label + ")") : caseLine(sc, r);
    if (label && line.indexOf("(" + label + ")") < 0) line = sc.abbreviation + " (" + label + "): " + line;
    var i = CASE.map(function (x) { return x.key; }).indexOf(key), entry = { key: key, id: sc.id, abbr: sc.abbreviation + (label ? " · " + label : ""), line: line, details: o.details || [], at: Date.now(),
      site: o.site || "", value: String(r.display == null ? "" : r.display).replace(/\s*\([^)]*\)\s*$/, ""),
      row: o.site ? (o.row || "") : "", side: o.site ? (o.side || "") : "", code: o.code || "", opt: o.opt == null ? "" : o.opt, extra: o.extra || "" };
    if (i >= 0) CASE[i] = entry; else CASE.push(entry);
    return i >= 0 ? "updated" : "added";
  }
  function caseText() {
    var d = new Date(), stamp = d.toLocaleDateString(undefined, { day: "numeric", month: "short", year: "numeric" }) + " " + d.toLocaleTimeString(undefined, { hour: "2-digit", minute: "2-digit" });
    var out = ["Scores (" + stamp + ")"];
    // Entries saved for a side (and limb, reflex or joint) are grouped by score: one line per site, left and right together.
    var done = {};
    CASE.forEach(function (x) {
      if (x.site && x.side && x.code !== "") {
        if (done[x.id]) return; done[x.id] = true;
        var rows = [], byRow = {};
        CASE.forEach(function (y) { if (y.id !== x.id || !y.site || !y.side || y.code === "") return; var k = y.row || ""; if (!byRow[k]) { byRow[k] = []; rows.push(k); } byRow[k].push(y.side + " " + y.code + (y.extra ? " (" + y.extra + ")" : "")); });
        var name = x.abbr.split(" · ")[0];
        if (rows.length === 1 && !rows[0]) out.push("• " + name + ": " + byRow[""].join(", "));
        else { out.push("• " + name); rows.forEach(function (k) { out.push("    – " + (k || "Site") + ": " + byRow[k].join(", ")); }); }
        return;
      }
      out.push("• " + x.line); (x.details || []).forEach(function (dl) { out.push("    – " + dl); });
    });
    if (CASE_FREE.trim()) out.push("Notes: " + CASE_FREE.trim());
    return out.concat(["Calculated with Insula Neuro Score; interpret in clinical context."]).join("\n");
  }

  /* ---------------- catalogue helpers ---------------- */
  var IDX = null, LAST_WHY = {};   // built once per catalogue load; Home and search never touch score documents
  function buildIndex(cat) {
    cat.scores.forEach(function (s) { window.Find.learn([s.abbreviation, s.name].concat(s.aliases || [], s.keywords || []).join(" ")); });
    var byId = {}, catById = {}, byCat = {}, search = [];
    cat.categories.forEach(function (c) { catById[c.id] = c; byCat[c.id] = []; });
    cat.scores.forEach(function (s) {
      byId[s.id] = s; (byCat[s.category] = byCat[s.category] || []).push(s);
      search.push({ s: s, a: s.abbreviation.toLowerCase(), n: s.name.toLowerCase(), m: (s.summary || "").toLowerCase(), al: (s.aliases || []).join(" | ").toLowerCase(),
                    c: ((catById[s.category] || {}).name || "").toLowerCase(), kw: (s.keywords || []).map(function (k) { return k.toLowerCase(); }),
                    sp: (s.specialties || []).join(" | ").toLowerCase() });
    });
    // cross-listed scores (category.include) also appear in that group's list; the score keeps its own category
    cat.categories.forEach(function (c) { (c.include || []).forEach(function (id) { if (byId[id] && byCat[c.id].indexOf(byId[id]) < 0) byCat[c.id].push(byId[id]); }); });
    return { byId: byId, catById: catById, byCat: byCat, search: search };
  }
  function score(id) { return IDX.byId[id] || null; }
  function category(id) { return IDX.catById[id] || null; }
  function orderedCategories(includeHidden) {
    var st = Store.get(), order = st.groupOrder.slice();
    CATALOG.categories.forEach(function (c) { if (order.indexOf(c.id) < 0) order.push(c.id); });
    return order.map(category).filter(Boolean).filter(function (c) { return includeHidden || st.hiddenGroups.indexOf(c.id) < 0; });
  }
  function scoresIn(catId) { return IDX.byCat[catId] || []; }
  function search(q, limit) {
    return searchRanked(q, limit).map(function (x) { return x.s; });
  }
  /** Scores matching q, best first: [{s, r, why}] (r: 0 exact abbreviation … 8 description; +10 in a hidden group). */
  function searchLiteral(q) {
    q = q.trim().toLowerCase(); if (!q) return [];
    var hidden = {}; Store.get().hiddenGroups.forEach(function (h) { hidden[h] = 1; });
    var out = [];
    for (var i = 0; i < IDX.search.length; i++) {
      var e = IDX.search[i], r = 99, why = null;
      if (e.a === q) r = 0; else if (e.a.indexOf(q) === 0) r = 1; else if (e.n.indexOf(q) === 0) r = 2;
      else if (e.a.indexOf(q) >= 0 || e.n.indexOf(q) >= 0) r = 3;
      else if (e.kw.indexOf(q) >= 0) { r = 4; why = "keyword"; } else if (e.al.indexOf(q) >= 0) { r = 4; why = "keyword"; }
      else if (e.c.indexOf(q) >= 0) { r = 5; why = "category"; } else if (e.kw.some(function (k) { return k.indexOf(q) >= 0; })) { r = 6; why = "keyword"; }
      else if (e.sp.indexOf(q) >= 0) { r = 7; why = "specialty"; } else if (e.m.indexOf(q) >= 0) { r = 8; why = "description"; }
      if (r < 99) out.push({ s: e.s, r: r + (hidden[e.s.category] ? 10 : 0), why: why, i: i });
    }
    // Ties keep catalogue order, which lists each group's core scales first (Hunt & Hess before VASOGRADE).
    out.sort(function (x, y) { return x.r - y.r || x.i - y.i; });
    return out;
  }
  var searchAll = window.Find.wrap(searchLiteral, function (x) { return x.s; });
  function searchRanked(q, limit) {
    var out = searchAll(q).slice(0, limit || 50);
    LAST_WHY = {}; out.forEach(function (x) { LAST_WHY[x.s.id] = x.why; });
    return out;
  }
  function relTime(at) {
    if (!at) return "";
    var d = (Date.now() - at) / 1000;
    if (d < 60) return "just now"; if (d < 3600) return Math.floor(d / 60) + " min ago"; if (d < 86400) return Math.floor(d / 3600) + " h ago";
    if (d < 172800) return "yesterday"; return new Date(at).toLocaleDateString(undefined, { day: "numeric", month: "short" });
  }
  var TYPE_LABEL = { score: "Score", grade: "Grade", classification: "Classification", measurement: "Measurement", rule: "Decision rule" };
  var placeholderBadge = function () { return UI.StatusBadge({ tone: "neutral", label: "Placeholder", icon: false }); };
  function badgeFor(s) {
    if (s.status === "implemented") return UI.StatusBadge({ tone: "primary", label: TYPE_LABEL[s.itemType] || "Score", icon: false });
    return placeholderBadge();
  }
  function sub(s) { return s.name === s.abbreviation ? s.summary : s.name; }

  /* ---------------- theme ---------------- */
  var mq = window.matchMedia ? window.matchMedia("(prefers-color-scheme: dark)") : null;
  function applyTheme() {
    var st = Store.get(), dark = st.theme === "dark" || (st.theme === "system" && !!(mq && mq.matches));
    var el = document.documentElement;
    el.setAttribute("data-theme", dark ? "dark" : "light");
    el.setAttribute("data-units", st.units);
    if (st.highContrast) el.setAttribute("data-contrast", "high"); else el.removeAttribute("data-contrast");
    try { if (Android && Android.setSystemBars) Android.setSystemBars(dark); } catch (e) {}
  }
  if (mq) { var onMq = function () { if (Store.get().theme === "system") applyTheme(); }; if (mq.addEventListener) mq.addEventListener("change", onMq); else if (mq.addListener) mq.addListener(onMq); }

  /* ---------------- router & back stack ---------------- */
  var depth = 0, scrollMemory = {}, goingBack = false, goingBackY = 0, route = {};
  function parse() {
    var h = (location.hash || "").replace(/^#\/?/, "");
    var p = h.split("/").filter(Boolean);
    return { tab: p[0] || "", kind: p[1] || null, id: p[2] ? decodeURIComponent(p[2]) : null, hash: "#/" + h };
  }
  function startHash() { var s = Store.get().startup; return s === "protocols" ? "#/drugs/protocols" : "#/" + s; }
  function navigate(hash) { if (hash === location.hash) return; scrollMemory[location.hash] = window.scrollY; depth++; location.hash = hash; }
  function replaceTo(hash) { scrollMemory[location.hash] = window.scrollY; location.replace(hash); }
  function drugParent(id) {
    var d = window.Drugs && window.Drugs.data(), m = d && d.drugById[id];
    return m && d.familyById[m.family] ? "#/drugs/f/" + m.family : "#/drugs";
  }
  function parentOf(r) {
    if (r.tab === "calculate" || r.tab === "guide") {
      if (r.kind === "s") { var s = score(r.id); return "#/" + r.tab + (s ? "/c/" + s.category : ""); }
      if (r.kind === "c") return "#/" + r.tab;
    }
    if (r.tab === "settings" && r.kind === "pick") return "#/settings/" + (/^(favorites|favoriteGuides|ref-[a-z])$/.test(r.id) ? "favourites" : "home");
    if (r.tab === "settings" && r.kind === "gallery") return "#/settings/about";
    if (r.tab === "settings" && r.kind) return "#/settings";
    if (r.tab === "consent" && r.kind) {
      var cd = window.Consent.data(), cp = r.kind === "p" && cd && cd.byId[r.id];
      return cp ? "#/consent/c/" + cp.specialty : "#/consent";
    }
    if (r.tab === "exam" || r.tab === "library") {
      var ed = (r.tab === "exam" ? window.Exam : window.Library).data(), et = r.kind === "t" && ed && ed.byId[r.id], eb = "#/" + r.tab;
      return !r.kind ? "#/home" : et ? eb + "/s/" + et.specialty : eb;
    }
    if (r.tab === "documents" && r.kind) return "#/documents";
    if (r.tab === "drugs" && ["t", "c", "f", "d"].indexOf(r.kind) >= 0) return r.kind === "t" || r.kind === "c" ? "#/drugs/protocols" : r.kind === "f" ? "#/drugs" : drugParent(r.id);
    if (r.tab === "guide" && !r.kind && startHash() !== "#/guide") return "#/home";
    var top = r.tab === "settings" ? null : r.tab === "drugs" && r.kind === "protocols" ? "#/drugs/protocols" : "#/" + r.tab;
    if (["notes", "favorites", "recents", "infusion", "documents", "timers"].indexOf(r.tab) >= 0) return "#/home";
    if (r.tab === "settings" || top !== startHash()) return startHash();
    return null;
  }
  /** Called by the native back button. Returns true if handled in-app (false = let Android close). */
  window.handleBack = function () {
    if (window.Picker && window.Picker.close()) return true;
    if (UI.closeAlert && UI.closeAlert()) return true;
    if (window.DoseSheet && window.DoseSheet.close()) return true;
    var crop = document.querySelector(".crop-modal"); if (crop) { crop.remove(); return true; }
    if (depth > 0) { depth--; goingBack = true; history.back(); return true; }
    var p = parentOf(route); if (p) { goingBack = true; replaceTo(p); return true; }
    return false;
  };
  function hasInAppBack(r) { return depth > 0 || (!!r.kind) || r.tab === "settings" || r.tab === "drugs" || r.tab === "exam" || ["notes", "favorites", "recents", "library", "infusion", "documents", "timers"].indexOf(r.tab) >= 0; }

  window.addEventListener("hashchange", function () { if (window.DoseSheet) window.DoseSheet.forget(); });   // what was typed goes when the page does
  window.addEventListener("hashchange", render);

  /* ---------------- frame ---------------- */
  function frame(o) {
    var actions = (o.actions || []).concat(o.search ? [searchDock(o.search)] : []).concat(o.noSettings ? [] : [UI.IconButton({ icon: "settings", label: "Settings", href: "#/settings" })]);
    return UI.AppBar({ title: o.title, back: o.back, brand: o.brand, actions: actions }) +
      '<main id="main" class="content calm' + (o.wide ? " wide" : "") + '" tabindex="-1">' + o.body + "</main>" +
      UI.BottomNavigation({ active: o.tab === "guide" ? "calculate" : o.tab, items: TABS });
  }
  /* Search that docks: while scrolling down, the search bar shrinks into a magnifier beside Settings;
     tapping the magnifier brings the bar back and focuses it. */
  function searchDock(id) { return '<button type="button" class="icon-button search-dock" data-act="search-dock" data-for="' + id + '" aria-label="Search" tabindex="-1">' + UI.icon("search") + "</button>"; }
  var dockRaf = 0;
  /* The bar of section names marks the section being read, and slides along so that name is always in view.
     A tapped name stays marked until the page is scrolled by hand. Sections too near the end to reach the bar
     take their turn over the last part of the page. */
  var jumpHeld = null;
  function markSection() {
    var nav = document.querySelector("main .jumpbar .jumps"); if (!nav) return;
    var links = [].slice.call(nav.querySelectorAll("[data-jump]")), y = window.scrollY, max = Math.max(0, document.documentElement.scrollHeight - window.innerHeight);
    var line = parseFloat(getComputedStyle(nav.parentNode).top) + nav.parentNode.offsetHeight + 28;
    var at = links.map(function (a) { var t = document.getElementById(a.dataset.jump); return t ? t.getBoundingClientRect().top + y - line : Infinity; });
    var far = at.filter(function (p) { return p < max; }).length, k = links.length - far, from = Math.max(far ? at[far - 1] : 0, max - window.innerHeight * 0.4), on = -1;
    at.forEach(function (p, i) { if (y >= (i < far ? p : from + (max - 1 - from) * (i - far + 1) / k)) on = i; });
    if (!max || y <= 0) on = far && at[0] <= 0 ? 0 : -1;
    if (jumpHeld) links.forEach(function (a, i) { if (a.dataset.jump === jumpHeld) on = i; });
    var cur = links[on] || null;
    if (cur ? cur.getAttribute("aria-current") : !nav.querySelector("[aria-current]")) return;
    links.forEach(function (a) { if (a === cur) a.setAttribute("aria-current", "location"); else a.removeAttribute("aria-current"); });
    var x = cur ? cur.offsetLeft - nav.offsetLeft - (nav.clientWidth - cur.offsetWidth) / 2 : 0;
    if (nav.scrollTo) nav.scrollTo({ left: Math.max(0, x), behavior: reduceMotion && reduceMotion.matches ? "auto" : "smooth" });
  }
  ["pointerdown", "wheel", "keydown"].forEach(function (n) { document.addEventListener(n, function (e) { if (!(e.target.closest && e.target.closest(".jumpbar"))) jumpHeld = null; }, { passive: true, capture: true }); });
  document.addEventListener("scroll", function (e) { var n = e.target; if (n.classList && n.classList.contains("jumps")) { n.classList.toggle("has-left", n.scrollLeft > 4); n.classList.toggle("at-end", n.scrollLeft + n.clientWidth >= n.scrollWidth - 4); } }, { passive: true, capture: true });
  document.addEventListener("toggle", function () { if (!dockRaf) dockRaf = requestAnimationFrame(dockUpdate); }, true);
  function dockUpdate() {
    dockRaf = 0;
    markSection();
    document.body.classList.toggle("is-scrolled", window.scrollY > 6);
    var bar = document.querySelector("main .searchbar, .hero .searchbar"), docks = document.querySelectorAll(".search-dock"), mini = document.querySelector(".mini-bar");
    if (!bar) return;
    var top = (document.querySelector(".appbar:not(.hero)") || { getBoundingClientRect: function () { return { bottom: 0 }; } }).getBoundingClientRect().bottom;
    // starts shrinking only once the bar reaches the app bar, and never while it is being typed in
    var r = bar.getBoundingClientRect(), typing = bar.contains(document.activeElement) || !!(bar.querySelector("input") || {}).value;
    var p = typing ? 0 : Math.max(0, Math.min(1, (top + 4 - r.top) / 56));
    if (!bar.closest(".hero")) { bar.style.clipPath = p ? "inset(0 0 0 " + (70 * p).toFixed(1) + "% round 14px)" : ""; bar.style.opacity = p ? (1 - 0.85 * p).toFixed(3) : ""; }
    docks.forEach(function (d) { var on = p >= 0.98; d.classList.toggle("is-on", on); d.tabIndex = on ? 0 : -1; d.setAttribute("aria-hidden", String(!on)); });
    // the small bar comes in only when it covers what is left of the header, so the two are never seen together
    if (mini) { var shown = document.querySelector(".hero").getBoundingClientRect().bottom <= mini.offsetHeight && !typing; mini.classList.toggle("is-on", shown); mini.setAttribute("aria-hidden", String(!shown)); }
  }
  window.addEventListener("scroll", function () { if (!dockRaf) dockRaf = requestAnimationFrame(dockUpdate); }, { passive: true });
  document.addEventListener("focusin", function () { if (!dockRaf) dockRaf = requestAnimationFrame(dockUpdate); });
  document.addEventListener("focusout", function () { setTimeout(dockUpdate, 0); });
  /* Screens move like an app's: a new page comes in from the right, Back brings the old one from the left, a tab fades. */
  var lastPainted = null, tabTap = false;
  function slideIn(dir) {
    var m = document.getElementById("main");
    if (!m || !m.animate || (reduceMotion && reduceMotion.matches)) return;
    if (/^#\/calculate\/s\//.test(location.hash)) dir = 0;   // calculators: a moving parent would carry the pinned result bar with it: fade instead
    m.animate(dir ? [{ opacity: 0, transform: "translateX(" + dir * 32 + "px)" }, { opacity: 1, offset: 0.45 }, { opacity: 1, transform: "none" }] : [{ opacity: 0 }, { opacity: 1 }],
      { duration: dir ? 280 : 160, easing: "cubic-bezier(.05, .7, .1, 1)" });
  }
  /* The gold mark in the bottom bar glides from the tab you left to the tab you opened (side rail: up or down). */
  var navAt = null;
  function glideNav() {
    var el = document.querySelector('.bottomnav a[aria-current="page"] .indicator'), was = navAt; if (!el) { navAt = null; return; }
    var tab = el.parentNode.getAttribute("data-tab"); if (was && was.tab === tab && was.w === innerWidth) return;   // same tab: nothing to measure
    var r = el.getBoundingClientRect(); navAt = { tab: tab, x: r.left, y: r.top, w: innerWidth };
    if (!was || was.w !== innerWidth || !el.animate || (reduceMotion && reduceMotion.matches)) return;
    el.classList.add("is-gliding");
    var done = function () { el.classList.remove("is-gliding"); };
    try { var a = el.animate([{ transform: "translate(" + (was.x - r.left) + "px, " + (was.y - r.top) + "px)" }, { transform: "none" }], { duration: 340, easing: "cubic-bezier(.2, 0, 0, 1)", pseudoElement: "::before" });
      a.onfinish = a.oncancel = done; } catch (e) { done(); }
    setTimeout(done, 460);
  }
  /* Long-press shortcuts on the app icon: priority scores first, then favourites, then the last ones used, then a default set. */
  var SHORTCUTS = "";
  function shortcutList(st) {
    var out = [], put = function (id) { var s = score(id); if (s && out.length < 4 && !out.some(function (x) { return x.id === id; })) out.push({ id: id, label: s.abbreviation.slice(0, 24), hash: "#/calculate/s/" + id }); };
    st.priorityScores.concat(st.favorites, st.recentCalc.map(function (r) { return r.id; }), scoresIn((CATALOG.defaultPriorityGroups || [])[0]).map(function (s) { return s.id; })).forEach(put);   // then the first quick group
    return out;
  }
  function syncShortcuts() {
    if (!CATALOG || !window.Android || !window.Android.setShortcuts) return;
    var j = JSON.stringify(shortcutList(Store.get())); if (j === SHORTCUTS) return; SHORTCUTS = j;
    try { window.Android.setShortcuts(j); } catch (e) {}
  }
  window.__insShortcuts = function () { return shortcutList(Store.get()); };
  document.addEventListener("visibilitychange", function () { if (document.visibilityState === "hidden") syncShortcuts(); });
  function haptic() { try { if (window.Android && window.Android.haptic) window.Android.haptic(); } catch (e) {} }
  function paint(html, opts) {
    var prevFocusAct = null, moved = location.hash !== lastPainted, dir = goingBack ? -1 : tabTap ? 0 : 1;
    root.innerHTML = '<div class="shell">' + html + "</div>";
    if (moved && lastPainted !== null) slideIn(dir);
    glideNav();
    lastPainted = location.hash; tabTap = false;
    document.title = (opts && opts.title ? opts.title + " · " : "") + "Insula Neuro Score";
    document.body.classList.remove("has-result-bar");
    var y = goingBack && scrollMemory[location.hash] != null ? scrollMemory[location.hash] : 0;
    goingBackY = goingBack ? y : 0;
    window.scrollTo(0, y);
    if (!goingBack && opts && opts.focusMain !== false) { var m = document.getElementById("main"); if (m) m.focus({ preventScroll: true }); }
    goingBack = false; jumpHeld = null;
    dockUpdate();
    return prevFocusAct;
  }
  function toast(msg, action) {
    document.querySelectorAll(".toast").forEach(function (t) { t.remove(); });
    var t = document.createElement("div"); t.className = "toast"; t.setAttribute("role", "status");
    var span = document.createElement("span"); span.textContent = msg; t.appendChild(span);
    if (action) {
      var b = document.createElement("button"); b.type = "button"; b.className = "toast-action"; b.textContent = action.label;
      b.addEventListener("click", function () { t.remove(); action.run(); }); t.appendChild(b);
    }
    document.body.appendChild(t); setTimeout(function () { t.remove(); }, action ? 6000 : 2200);
  }
  function announce(msg) { live.textContent = ""; setTimeout(function () { live.textContent = msg; }, 30); }

  var lastRendered = null;
  function render() {
    document.querySelectorAll(".toast").forEach(function (t) { t.remove(); });
    route = parse();
    if (location.hash !== lastRendered && !goingBack) UI.forgetTabs(location.hash);
    lastRendered = location.hash;
    if (!CATALOG) return;
    var r = route;
    if (!r.tab) { location.replace(startHash()); return; }
    if (r.tab === "home" && !r.kind) return homeScreen();
    if ((r.tab === "calculate" || r.tab === "guide") && !r.kind) return rootListScreen(r.tab);
    if ((r.tab === "calculate" || r.tab === "guide") && r.kind === "c") return categoryScreen(r.tab, r.id);
    if ((r.tab === "calculate" || r.tab === "guide") && r.kind === "s") return detailScreen(r.tab, r.id);
    if (r.tab === "settings" && (!r.kind || SETTINGS_PAGES.some(function (x) { return x.id === r.kind; }))) return settingsScreen();
    if (r.tab === "settings" && r.kind === "pick") return pickerScreen(r.id);
    if (r.tab === "settings" && r.kind === "gallery") return galleryScreen();
    if (r.tab === "consent") return consentScreen(r);
    if (r.tab === "drugs") return drugsScreen(r);
    if (r.tab === "exam" || r.tab === "library") return examScreen(r);
    if (r.tab === "infusion" && !r.kind) { paint(frame({ title: "Infusions", tab: "home", back: true, body: window.Infusion.body() }), { title: "Infusions" }); return window.Infusion.after(); }
    if (r.tab === "infusion" && r.kind === "d") { window.Infusion.pick(r.id); location.replace("#/infusion"); return; }
    if (r.tab === "documents") return documentsScreen(r);
    if (r.tab === "timers" && !r.kind) return paint(frame({ title: "Timers", tab: "home", back: true, body: window.Timers.body() }), { title: "Timers" });
    if (r.tab === "notes" && !r.kind) return notesScreen();
    if (r.tab === "favorites" && !r.kind) return favoritesScreen();
    if (r.tab === "recents" && !r.kind) return recentsScreen();
    notFound("This page does not exist.");
  }
  function notFound(msg) {
    paint(frame({ title: "Not found", tab: route.tab, back: true,
      body: UI.ErrorState({ title: "Page not found", message: msg, action: UI.PrimaryButton({ label: "Go to Home", href: "#/home", icon: "home" }) }) }));
  }

  /* ---------------- shared pieces ---------------- */
  function favKey(tab) { return tab === "guide" ? "favoriteGuides" : "favorites"; }
  function scoreCard(s, tab, opts) {
    opts = opts || {};
    var st = Store.get(), key = favKey(tab);
    return UI.ScoreCard({ score: s, href: "#/" + tab + "/s/" + s.id, sub: (opts.withCategory ? sub(s) + " · " + category(s.category).name : sub(s)) + (opts.why ? " · matched " + opts.why : ""),
      badge: badgeFor(s), favorite: opts.noStar ? null : st[key].indexOf(s.id) >= 0, favKey: key });
  }
  /** Home row: primary tap opens one view; a second button opens the other, so both are one tap away. */
  function homeRow(s, kind, o) {
    o = o || {};
    var primaryTab = kind === "guide" ? "guide" : "calculate", altTab = primaryTab === "guide" ? "calculate" : "guide";
    var meta = o.time ? '<span class="row-meta">' + esc(o.time) + "</span>" : "";
    var main = '<a class="open" href="#/' + primaryTab + "/s/" + s.id + '" data-nav><span class="row-icon" aria-hidden="true">' + UI.icon(primaryTab === "guide" ? "guide" : "calculate") + '</span><span class="text"><span class="title">' + esc(s.abbreviation) +
      (s.status !== "implemented" ? " " + badgeFor(s) : "") + '</span><span class="sub">' + esc(sub(s)) + "</span>" + meta + "</span></a>";
    var tail;
    if (o.edit) {
      tail = UI.IconButton({ icon: "up", label: "Move " + s.abbreviation + " up", act: "home-move", disabled: o.index === 0, data: { key: o.key, index: o.index, delta: -1 } }) +
        UI.IconButton({ icon: "down", label: "Move " + s.abbreviation + " down", act: "home-move", disabled: o.index === o.count - 1, data: { key: o.key, index: o.index, delta: 1 } }) +
        UI.IconButton({ icon: "close", label: "Remove " + s.abbreviation + " from " + o.sectionTitle, act: "home-remove", data: { key: o.key, id: s.id } });
    } else {
      tail = '<a class="alt-view" href="#/' + altTab + "/s/" + s.id + '" data-nav aria-label="Open ' + esc(s.abbreviation) + (altTab === "guide" ? " guide" : " calculator") + '">' + UI.icon(altTab === "guide" ? "guide" : "calculate") +
        '<span aria-hidden="true">' + (altTab === "guide" ? "Guide" : "Calculate") + "</span></a>";
    }
    return '<li class="score-card home-row' + (o.edit ? " is-editing" : "") + '" data-id="' + esc(s.id) + '">' + main + tail + "</li>";
  }
  function searchBlock(id, placeholder) {
    return UI.SearchBar({ id: id, placeholder: placeholder, label: placeholder }) + '<div id="search-results" aria-live="polite"></div>';
  }
  /* ---------------- app-wide search ----------------
     Home and Guide search every kind: scores, drugs, protocols and calculators, consent procedures and exam topics.
     Each kind ranks its own matches on one shared scale (0 exact name or abbreviation … 8 anywhere in the text), and the
     group holding the best match comes first. Groups show 5 rows until "Show all" or a filter chip is pressed.
     Drugs, consent and exam data load on the first search that needs them. The Calculate tab searches scores only. */
  var SEARCH_KINDS = [{ id: "scores", label: "Scores", chip: "Scores", sec: "results" }, { id: "drugs", label: "Drugs", chip: "Drugs", sec: "results-meds" },
    { id: "protocols", label: "Protocols & calculators", chip: "Protocols", sec: "results-protocols" }, { id: "consent", label: "Consent", chip: "Consent", sec: "results-consent" },
    { id: "library", label: "Library", chip: "Library", sec: "results-library" }, { id: "exam", label: "Exam & viva", chip: "Exam", sec: "results-exam" }, { id: "tools", label: "Tools & templates", chip: "Tools", sec: "results-tools" }];
  /* The app's own tools, found by what they do: [name, what it is, address, icon, words]. Document templates are added once their list has loaded. */
  var APP_TOOLS = [["Infusions", "Pump rate, dilution and loading dose", "#/infusion", "drip", "infusion|syringe pump|pump rate|drip rate|dilution|ml/h|loading dose"],
    ["Timers", "Emergencies, theatre, ICU and exam practice", "#/timers", "clock", "timer|stopwatch|cpr|temporary clip|apnoea test|osce station|viva station|door to needle"],
    ["Documents", "Templates for ward writing", "#/documents", "doc", "document|template|note|letter"],
    ["Case notes", "Results you saved for this patient", "#/notes", "notes", "case notes|patient notes|saved results"],
    ["Consent forms", "Choose the procedure. The refusal and LAMA form is under On paper", "#/consent", "consent", "consent|refusal|refuses treatment|lama|dama|against medical advice"],
    ["Settings", "Theme, languages, saved names, backup and updates", "#/settings", "settings", "settings|dark mode|theme|backup|export|import|letterhead|hospital name|doctor name|update|reset"]];
  var rankTools = window.Find.wrap(function (q) {
    var T = window.Documents.data() ? window.Documents.data().templates.map(function (t) { return { href: "#/documents/t/" + t.id, name: t.title, kind: t.section + " template", icon: "doc", w: [t.section, t.section.replace(/ notes?$/i, "") + " note"] }; }) : [];
    return APP_TOOLS.map(function (a) { return { href: a[2], name: a[0], kind: a[1], icon: a[3], w: a[4].split("|") }; }).concat(T).map(function (x) {
      var n = x.name.toLowerCase(), w = x.w.map(function (y) { return y.toLowerCase(); });
      return { item: x, r: n === q ? 0 : n.indexOf(q) === 0 ? 1 : w.indexOf(q) >= 0 ? 1.5 : (" " + n).indexOf(" " + q) >= 0 ? 2 : q.length > 2 && n.indexOf(q) >= 0 ? 3 : q.length > 2 && w.some(function (y) { return y.indexOf(q) === 0; }) ? 4 : 99 };
    }).filter(function (x) { return x.r < 99; }).sort(function (a, b) { return a.r - b.r; });
  }, function (x) { return x.item.href; });
  /* Specialty filter: what each kind of result belongs to. An item with no specialty of its own counts for all of them. */
  var SPECIALTIES = [{ id: "ns", label: "Neurosurgery" }, { id: "nl", label: "Neurology" }, { id: "cc", label: "Critical care" }, { id: "an", label: "Anaesthesia" }];
  var SPEC_THEME = { stroke: "ns nl cc", trauma: "ns cc", spine: "ns", seizures: "nl cc", infection: "ns nl cc", clotting: "ns cc an", fluids: "cc an ns", hormones: "ns cc", icu: "cc", neuromuscular: "nl cc", neurology: "nl", surgery: "ns an", anaesthesia: "an" };
  var SPEC_FAM = { sedation: "cc an", opioid: "an cc ns", local: "an ns", nmb: "an cc", vasoactive: "cc an", bronchodilator: "cc an", osmotic: "ns cc", haemostasis: "ns cc", neuro_onc: "ns", ms_dmt: "nl", mnd: "nl", neurodegen: "nl", neuroimmunology: "nl", immuno: "nl", migraine: "nl", wilson: "nl", wakefulness: "nl", neuropathic: "nl ns", antiseizure: "nl ns cc" };
  var SPEC_EXAM = { neurology: "nl", neurosurgery: "ns", neuroanaesthesia: "an", neurocritical: "cc" };
  var SPEC_SCORE = [["ns", /neurosurg|spine|trauma|neuro-oncology|orthop/i], ["nl", /neurolog|stroke|epilep|movement/i], ["cc", /critical|emergency/i], ["an", /anaesth|perioperative/i]];
  function specsOf(kind, item) {
    var v = "";
    if (kind === "scores") v = SPEC_SCORE.filter(function (p) { return (item.specialties || []).some(function (x) { return p[1].test(x); }); }).map(function (p) { return p[0]; }).join(" ");
    else if (kind === "drugs") v = SPEC_FAM[item.family] || "";
    else if (kind === "protocols") { var c = !item.toolId && window.Drugs.data().clusters.filter(function (x) { return x.topics.indexOf(item.id) >= 0; })[0]; v = c ? SPEC_THEME[c.id] || "" : ""; }
    else if (kind === "consent") v = item.specialty === "neurology" ? "nl" : item.specialty === "critical" ? "cc an ns" : "ns";
    else if (kind === "exam") v = SPEC_EXAM[item.specialty] || "";
    else if (kind === "library") v = item.specs || "";
    return v;
  }
  function inSpec(kind, item) { var f = SEARCH_UI.spec; if (!f) return true; var v = specsOf(kind, item); return !v || v.split(" ").indexOf(f) >= 0; }
  var SEARCH_UI = { filter: "all", spec: "", more: {}, q: "" }, SEARCH_FAILED = {}, SEARCH_CAP = 5;
  function resetSearchUI() { SEARCH_UI = { filter: "all", spec: SEARCH_UI.spec, more: {}, q: "" }; }
  function searchSource(mod, key, q) {
    var M = window[mod];
    if (!M || SEARCH_FAILED[key]) return null;
    if (M.data()) return M;
    M.load(loadJSON).then(function () { var inp = document.getElementById("search"); if (inp && inp.value === q) renderSearch(q); })
      .catch(function () { SEARCH_FAILED[key] = true; });
    return null;
  }
  function renderSearch(q) {
    var res = document.getElementById("search-results"), body = document.getElementById("page-body"), clear = document.querySelector(".searchbar .clear");
    if (clear) clear.hidden = !q;
    if (!res) return;
    if (!q.trim()) { res.innerHTML = ""; if (body) body.hidden = false; return; }
    if (body) body.hidden = true;
    var tab = route.tab === "guide" ? "guide" : "calculate";
    if (route.tab === "calculate") {   // scores only
      var only = search(q);
      res.innerHTML = UI.Section({ id: "results", title: only.length + " result" + (only.length === 1 ? "" : "s"),
        body: only.length ? UI.CardList(only.map(function (s) { return scoreCard(s, tab, { withCategory: true, why: LAST_WHY[s.id] }); }), "Search results")
          : UI.EmptyState({ icon: "search", title: "No matching scores", message: "Try an abbreviation such as GCS or WFNS, or a topic such as sedation or spine." }) });
      announce(only.length + " results"); return;
    }
    if (q !== SEARCH_UI.q) { SEARCH_UI.more = {}; SEARCH_UI.q = q; }
    var qt = q.trim(), G, waiting = false, fixed = null, any = false;
    var collect = function (text) {
      var rows = function (kind, hits, item, html) { return hits.filter(function (h) { any = true; return inSpec(kind, item(h)); }).map(function (h) { return { r: h.r, html: html(h) }; }); };
      var it = function (h) { return h.item; };
      G = { scores: [], drugs: [], protocols: [], consent: [], library: [], exam: [], tools: [] };
      G.scores = rows("scores", searchRanked(text), function (h) { return h.s; }, function (x) { return route.tab === "home" ? homeRow(x.s, "score") : scoreCard(x.s, tab, { withCategory: true, why: x.why }); });
      if (text.length < 2) return;
      var D = searchSource("Drugs", "drugs", q), C = searchSource("Consent", "consent", q), E = searchSource("Exam", "exam", q), L = searchSource("Library", "library", q);
      searchSource("Documents", "documents", q);
      G.tools = rows("tools", rankTools(text), it, function (h) { return linkRow(h.item); });
      waiting = !D && !SEARCH_FAILED.drugs || !C && !SEARCH_FAILED.consent || !E && !SEARCH_FAILED.exam || !L && !SEARCH_FAILED.library;
      if (D) { G.drugs = rows("drugs", D.rankDrugs(text), it, function (h) { return D.drugCard(h.item); }); G.protocols = rows("protocols", D.rankTopics(text), it, function (h) { return D.rowFor(h.item); }); }
      if (C) G.consent = rows("consent", C.rank(text), it, function (h) { return C.procRow(h.item, true); });
      if (E) G.exam = rows("exam", E.rank(text), it, function (h) { return E.row(h.item, true); });
      if (L) G.library = rows("library", L.rank(text), it, function (h) { return L.row(h.item, true); });
    };
    window.Find.literal = true;
    collect(qt);
    if (!any && !waiting) { fixed = window.Find.correct(qt); if (fixed) collect(fixed); }
    window.Find.literal = false;
    var best = function (k) { return G[k.id].length ? G[k.id][0].r : 999; };
    var order = SEARCH_KINDS.filter(function (k) { return G[k.id].length; }).sort(function (a, b) { return best(a) - best(b) || SEARCH_KINDS.indexOf(a) - SEARCH_KINDS.indexOf(b); });
    var total = order.reduce(function (n, k) { return n + G[k.id].length; }, 0), f = SEARCH_UI.filter;
    var specRow = '<div class="chip-row search-filter search-spec" role="group" aria-label="Specialty">' + [{ id: "", label: "All specialties" }].concat(SPECIALTIES).map(function (x) {
      return '<button type="button" class="chip" data-act="search-spec" data-value="' + x.id + '" aria-pressed="' + (SEARCH_UI.spec === x.id) + '">' + x.label + "</button>"; }).join("") + "</div>";
    var said = fixed ? '<p class="search-fixed" role="status">Showing results for <b>' + esc(fixed) + "</b></p>" : "";
    if (!total && any) {
      res.innerHTML = said + specRow + '<section class="section" id="results">' + UI.EmptyState({ icon: "search", title: "Nothing in this specialty", message: "There are matches elsewhere. Choose All specialties to see them." }) + "</section>";
      announce("No results in this specialty"); return;
    }
    if (!total) {
      res.innerHTML = '<section class="section" id="results">' + UI.EmptyState({ icon: "search", title: waiting ? "Searching…" : "Nothing found",
        message: "Try an abbreviation (GCS, EVD), a drug (mannitol, Keppra), a procedure (burr hole) or a topic (vasospasm)." }) + "</section>";
      announce(waiting ? "Searching" : "No results"); return;
    }
    var chips = '<div class="chip-row search-filter" role="group" aria-label="Show results from">' +
      [{ id: "all", chip: "All", n: total }].concat(SEARCH_KINDS.map(function (k) { return { id: k.id, chip: k.chip, n: G[k.id].length }; })).filter(function (c) { return c.n || c.id === f; }).map(function (c) {
        return '<button type="button" class="chip" data-act="search-filter" data-value="' + c.id + '" aria-pressed="' + (c.id === f) + '">' + esc(c.chip) + ' <span class="n">' + c.n + "</span></button>"; }).join("") + "</div>";
    var shown = f === "all" ? order : SEARCH_KINDS.filter(function (k) { return k.id === f; });
    res.innerHTML = said + chips + (total > 5 || SEARCH_UI.spec ? specRow : "") + shown.map(function (k) {
      var list = G[k.id], all = f === k.id || SEARCH_UI.more[k.id], rows = all ? list : list.slice(0, SEARCH_CAP);
      var more = !all && list.length > SEARCH_CAP ? '<button type="button" class="see-all search-more" data-act="search-more" data-kind="' + k.id + '">Show all ' + list.length + " " + esc(k.label.toLowerCase()) + "</button>" : "";
      return UI.Section({ id: k.sec, title: k.label, action: '<span class="result-n">' + list.length + "</span>",
        body: list.length ? '<ul class="card-list" aria-label="' + esc(k.label) + ' found">' + rows.map(function (x) { return x.html; }).join("") + "</ul>" + more
          : UI.EmptyState({ compact: true, icon: "search", title: "No " + k.label.toLowerCase() + " match", message: "Choose All to see the other results." }) });
    }).join("");
    announce(total + " results: " + order.map(function (k) { return G[k.id].length + " " + k.label.toLowerCase(); }).join(", "));
  }

  /* ---------------- HOME ---------------- */
  /* Order: Search, then the user's section order (default: favourite scores, favourite guides,
     recent calculators, recent guides, priority scores, priority groups). Uses the catalogue only. */
  var CONTOURS = '<svg class="hero-contours" viewBox="0 0 380 250" preserveAspectRatio="xMaxYMid slice" aria-hidden="true" focusable="false"><g fill="none" stroke="currentColor" stroke-width="1.4">' +
    '<path d="M200 30C290 14 382 66 372 134C362 200 272 232 196 214C124 198 104 128 136 84C152 60 174 36 200 30Z"/>' +
    '<path d="M214 64C276 52 336 90 330 134C324 178 264 196 212 184C164 172 150 126 172 96C184 80 198 68 214 64Z"/>' +
    '<path d="M226 96C262 90 296 110 292 134C288 158 256 166 228 160C202 154 194 130 206 114C212 104 218 98 226 96Z"/></g></svg>';
  /* Today's read: one protocol or exam note a day, the same all day, from content/reads.json. Nothing about it is stored. */
  var READS = null;
  function dayNumber(d) { return Math.floor(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 864e5); }
  function todaysRead() {
    if (!READS) {
      loadJSON("content/reads.json").then(function (list) {
        READS = Array.isArray(list) ? list : [];
        var el = document.getElementById("home-read"); if (el) el.outerHTML = todaysRead();
      }).catch(function () { READS = null; var el = document.getElementById("home-read"); if (el) el.remove(); });
      return '<section class="section" id="home-read" hidden></section>';
    }
    var r = READS.length && READS[dayNumber(new Date()) % READS.length]; if (!r) return "";
    var ref = refOf(r[0]);
    return '<section class="section" id="home-read" aria-labelledby="home-read-h"><div class="read-card"><a class="read-open" href="' + esc(r[0]) + '" data-nav><span class="read-k"><span id="home-read-h" role="heading" aria-level="2">Today\'s read</span> · ' + esc(r[1]) + " · " + r[4] +
      ' min</span><span class="read-t">' + esc(r[2]) + "</span></a>" + (ref ? refStar(ref, r[2]) : "") + "</div></section>";
  }
  function urgentSection(st) {
    var editing = !!homeEdit.urgent, list = st.urgent, body;
    var act = '<span class="section-actions">' + editBtn("urgent", editing) + (editing ? "" : '<a class="section-action" href="#/drugs/protocols" data-nav>All</a>') + "</span>";
    if (!editing) body = list.length ? window.Drugs.urgentGrid(list) : UI.EmptyState({ compact: true, icon: "guide", title: "No shortcuts", message: "Tap Edit to choose the protocols you want here." });
    else body = '<ul class="card-list">' + list.map(function (u, i) {
        return '<li class="score-card home-row is-editing"><span class="open"><span class="row-icon" aria-hidden="true">' + UI.icon(u.g) + '</span><span class="text"><span class="title">' + esc(u.n) + "</span></span></span>" +
          UI.IconButton({ icon: "up", label: "Move " + u.n + " up", act: "home-move", disabled: i === 0, data: { key: "urgent", index: i, delta: -1 } }) +
          UI.IconButton({ icon: "down", label: "Move " + u.n + " down", act: "home-move", disabled: i === list.length - 1, data: { key: "urgent", index: i, delta: 1 } }) +
          UI.IconButton({ icon: "close", label: "Remove " + u.n + " from urgent protocols", act: "home-remove", data: { key: "urgent", id: u.id } }) + "</li>"; }).join("") + "</ul>" +
      '<div class="btn-row home-edit-row">' + UI.SecondaryButton({ label: "Add a protocol", icon: "plus", href: "#/settings/pick/urgent" }) + UI.SecondaryButton({ label: "Use the original set", icon: "reset", act: "urgent-reset" }) + "</div>";
    return UI.Section({ id: "home-urgent", title: "Urgent protocols", action: act, body: body });
  }
  function homeScreen() {
    resetSearchUI();
    var st = Store.get(), sections = st.homeSections.filter(function (h) { return h.visible; });
    var hero = '<header class="appbar hero">' + CONTOURS +
      '<div class="hero-top"><img class="hero-mark" src="img/mark.svg" alt=""><h1 class="wordmark"><span class="vh">Insula Neuro Score</span>' +
      '<span class="wm-a" aria-hidden="true">INSULA</span><span class="wm-b" aria-hidden="true">NEURO SCORE</span></h1>' +
      UI.IconButton({ icon: "settings", label: "Settings", href: "#/settings" }) + "</div>" +
      '<p class="hero-line">Your pocket <span class="hl">neuro</span> companion.</p>' +   // shown where there is room (wide screens)
      UI.SearchBar({ id: "search", placeholder: "Search", label: "Search scores, drugs, protocols, consent and exam topics" }) + "</header>";
    var tiles = '<nav class="home-tiles" aria-label="Sections">' + TILES.map(function (t) {
      return '<a class="home-tile' + (t.wide ? " is-wide" : "") + '" href="' + t.href + '" data-nav data-zoom data-tile="' + t.id + '"><span class="tile-icon" aria-hidden="true">' + UI.icon(t.icon) + '</span><span class="tile-label">' + esc(t.label) + "</span>" +
        (t.id === "notes" && CASE.length ? '<span class="tile-count" aria-label="' + CASE.length + ' in this session">' + CASE.length + "</span>" : "") + "</a>"; }).join("") + "</nav>";
    var filled = sections.filter(function (h) { return st[h.id].some(h.id === "priorityGroups" ? function (g) { return category(g) && st.hiddenGroups.indexOf(g) < 0; } : score); });   // an empty section is not shown; Customise Home fills it
    var body = '<div id="search-results" aria-live="polite"></div><div id="page-body">' +
      urgentSection(st) +
      todaysRead() + continueSection(st) + UI.Section({ id: "home-tools", title: "Tools", body: tiles }) +
      filled.map(function (h) { return homeSection(h.id, st); }).join("") +
      '<div class="section home-foot"><a class="section-action" href="#/settings/home" data-nav>' + UI.icon("settings") + " Customise Home</a></div></div>";
    var mini = '<div class="mini-bar" aria-hidden="true"><img class="mini-mark" src="img/mark.svg" alt=""><span class="mini-wm" aria-hidden="true">INSULA</span>' +
      '<button type="button" class="icon-button search-dock is-mini" data-act="search-dock" data-for="search" aria-label="Search">' + UI.icon("search") + "</button>" +
      UI.IconButton({ icon: "settings", label: "Settings", href: "#/settings" }) + "</div>";
    paint(hero + mini + '<main id="main" class="content home" tabindex="-1">' + body + "</main>" + UI.BottomNavigation({ active: "home", items: TABS }), { title: "Home" });
  }
  function favoritesScreen() {
    var st = Store.get();
    paint(frame({ title: "Favourites", tab: "home", back: true, body: homeSection("favorites", st) + homeSection("favoriteRefs", st) + homeSection("favoriteGuides", st) +
      '<div class="section">' + UI.SecondaryButton({ label: "Add or arrange favourites", icon: "plus", href: "#/settings/favourites", block: true }) + "</div>" + myNotesSection(st) }), { title: "Favourites" });
  }
  function recentsScreen() {
    var st = Store.get();
    paint(frame({ title: "Recents", tab: "home", back: true, body: '<p class="lede">Only the item and the time are kept on this device, never calculator inputs or names.</p>' +
      homeSection("recentCalc", st) + homeSection("recentRefs", st) + homeSection("recentGuide", st) + homeSection("recentConsent", st) }), { title: "Recents" });
  }
  function notesScreen() {
    var rows = CASE.map(function (x, i) {
      return '<li class="score-card case-row"><a class="open" href="#/calculate/s/' + esc(x.id) + '" data-nav><span class="text"><span class="title">' + esc(x.abbr) + '</span><span class="sub">' + esc(x.line) + "</span></span></a>" +
        UI.IconButton({ icon: "close", label: "Remove " + x.abbr + " from case notes", act: "case-remove", data: { index: i } }) + "</li>"; }).join("");
    var body = UI.InfoBanner({ title: "Kept in memory only", message: "Case notes are cleared when you tap Clear or close the app. Nothing is saved on the phone." }) +
      (CASE.length ? UI.Section({ id: "case-scores", title: CASE.length + " score" + (CASE.length === 1 ? "" : "s") + " in this session", body: '<ul class="card-list">' + rows + "</ul>" }) +
        UI.Section({ id: "case-free-s", title: "Other notes (optional)", body: '<label class="vh" for="case-free">Other notes</label><textarea id="case-free" class="case-free" rows="3" placeholder="e.g. Power: right upper limb 3/5, left 5/5; pupils equal and reactive; plantar extensor on the right">' + esc(CASE_FREE) + "</textarea>" }) +
        UI.Section({ id: "case-note", title: "Note to paste", body: '<pre class="case-note" id="case-text">' + esc(caseText()) + "</pre>" +
          '<div class="btn-row" style="margin-top:var(--space-3)">' + UI.PrimaryButton({ label: "Copy note", icon: "copy", act: "case-copy" }) + UI.SecondaryButton({ label: "Share", icon: "share", act: "case-share" }) +
          UI.SecondaryButton({ label: "Clear", icon: "close", act: "case-clear" }) + "</div>" })
      : '<div class="section">' + UI.EmptyState({ icon: "notes", title: "No scores yet", message: "Calculate a score and tap Add to case notes. Group the scores for one admission (for example GCS, Marshall, Rotterdam and ISS) and copy them as one note.",
          action: UI.SecondaryButton({ label: "Browse calculators", href: "#/calculate", icon: "calculate" }) }) + "</div>") +
      '<div class="section">' + UI.SecondaryButton({ label: "Add a score", icon: "plus", href: "#/calculate", block: true }) + "</div>";
    paint(frame({ title: "Case notes", tab: "home", back: true, body: body }), { title: "Case notes" });
  }
  /* A reference page by its stored id: "t:status" protocol, "d:mannitol" drug, "e:nl-migraine" exam note, "l:cn-vii" library page, "g:gcs" score guide. */
  var REF_KIND = { t: ["Drugs", "#/drugs/t/", "Protocol", "guide"], d: ["Drugs", "#/drugs/d/", "Drug", "pill"], e: ["Exam", "#/exam/t/", "Exam note", "viva"], l: ["Library", "#/library/t/", "Library", "library"], g: [null, "#/guide/s/", "Score guide", "guide"],
    c: ["Consent", "#/consent/p/", "Consent", "consent"], w: ["Documents", "#/documents/t/", "Document template", "doc"], i: ["InfusionNames", "#/infusion/d/", "Infusion", "drip"] };
  window.InfusionNames = (function () { var d = null; return { data: function () { return d; }, load: function (get) { return d ? Promise.resolve(d) : get("content/infusions.json").then(function (x) { x.byId = {}; x.drugs.forEach(function (m) { x.byId[m.id] = m; }); return d = x; }); } }; })();
  /* What can be kept in Favourites, in the order shown: [list key, name, what it is called, icon]. "ref-t" is the "t:" part of favoriteRefs. */
  var FAV_KINDS = [["favorites", "Scores", "calculate"], ["favoriteGuides", "Score guides", "guide"], ["ref-t", "Protocols", "guide"], ["ref-d", "Drugs", "pill"], ["ref-i", "Infusions", "drip"],
    ["ref-c", "Consent procedures", "consent"], ["ref-l", "Library pages", "library"], ["ref-e", "Exam notes", "viva"], ["ref-w", "Document templates", "doc"]];
  function favsOf(st, key) { var k = key.slice(0, 4) === "ref-" && key.slice(4) + ":"; return k ? st.favoriteRefs.filter(function (x) { return x.indexOf(k) === 0; }) : st[key].filter(score); }
  function refOf(href) { var m = /^#\/(drugs|exam|library)\/([td])\/([a-z0-9-]+)$/.exec(href || ""); return m ? (m[1] === "drugs" ? m[2] : m[1] === "exam" ? "e" : "l") + ":" + m[3] : null; }
  function refInfo(ref, names) {
    var k = ref.slice(0, 1), id = ref.slice(2), K = REF_KIND[k], D = window.Drugs; if (!K) return null;
    var dd = K[0] ? window[K[0]].data() : true;
    var x = k === "g" ? score(id) : dd && (k === "d" ? dd.drugById[id] : dd.byId[id]);
    if (dd && !x) return null;
    var nm = !x ? (names || {})[ref] || "Loading…" : k === "t" ? D.topicShort(x) : k === "d" || k === "c" || k === "i" ? x.name : k === "g" ? x.abbreviation : x.title;
    return { href: K[1] + id, name: nm, kind: K[2], icon: K[3] };
  }
  /** Loads the data behind stored references that have no name yet, then runs again(). */
  function needRefs(refs, names, again) {
    var mods = {}; refs.forEach(function (x) { var K = REF_KIND[x.slice(0, 1)]; if (K && K[0] && !window[K[0]].data() && !names[x]) mods[K[0]] = 1; });
    mods = Object.keys(mods); if (mods.length) Promise.all(mods.map(function (m) { return window[m].load(loadJSON); })).then(again).catch(function () {});
  }
  function linkRow(o) {
    return '<li class="score-card home-row"><a class="open" href="' + esc(o.href) + '" data-nav><span class="row-icon" aria-hidden="true">' + UI.icon(o.icon) + '</span><span class="text"><span class="title">' + esc(o.name) +
      '</span><span class="sub">' + esc(o.kind + (o.at ? " · " + relTime(o.at) : "")) + "</span></span>" + UI.icon("chevron", "chev") + "</a></li>";
  }
  function refRow(e, names) { var i = refInfo(e.id, names); i.at = e.at; return linkRow(i); }
  /** The last few things opened, of every kind, newest first. */
  function continueSection(st) {
    var cd = window.Consent.data(), all = [];
    st.recentCalc.forEach(function (e) { var s = score(e.id); if (s) all.push({ href: "#/calculate/s/" + s.id, name: s.abbreviation, kind: "Score", icon: "calculate", at: e.at }); });
    st.recentGuide.forEach(function (e) { var s = score(e.id); if (s) all.push({ href: "#/guide/s/" + s.id, name: s.abbreviation, kind: "Score guide", icon: "guide", at: e.at }); });
    st.recentConsent.forEach(function (e) { var n = e.n || (cd && cd.byId[e.id] && cd.byId[e.id].name); if (n) all.push({ href: "#/consent/p/" + e.id, name: n, kind: "Consent", icon: "consent", at: e.at }); });
    st.recentRefs.forEach(function (e) { if (e.n) { var i = refInfo(e.id, (function (o) { o[e.id] = e.n; return o; })({})); if (i) { i.at = e.at; all.push(i); } } });
    all.sort(function (a, b) { return b.at - a.at; });
    return all.length ? UI.Section({ id: "continue", title: "Continue", action: '<a class="section-action" href="#/recents" data-nav>See all</a>', body: UI.CardList(all.slice(0, 3).map(linkRow), "Continue") }) : "";
  }
  function homeSection(id, st) {
    var meta = HOME_SECTION_META[id], editing = !!homeEdit[id], body, action = "";
    var empty = function () {
      return UI.EmptyState({ compact: true, icon: meta.icon, title: meta.emptyTitle, message: meta.empty,
        action: meta.action ? UI.SecondaryButton({ label: meta.action.label, href: meta.action.href, icon: meta.action.icon }) : "" });
    };
    if (id === "priorityGroups") {
      var hidden = st.hiddenGroups;
      var groups = st.priorityGroups.map(category).filter(function (c) { return c && hidden.indexOf(c.id) < 0; });
      if (!groups.length) body = empty();
      else if (editing) body = '<ul class="card-list">' + groups.map(function (c, i) {
          return '<li class="score-card home-row is-editing"><span class="open"><span class="row-icon" aria-hidden="true">' + UI.icon(c.glyph) + '</span><span class="text"><span class="title">' + esc(c.name) + '</span><span class="sub">' + scoresIn(c.id).length + " items</span></span></span>" +
            UI.IconButton({ icon: "up", label: "Move " + c.name + " up", act: "home-move", disabled: i === 0, data: { key: "priorityGroups", index: st.priorityGroups.indexOf(c.id), delta: -1, to: groups[i - 1] ? st.priorityGroups.indexOf(groups[i - 1].id) : "" } }) +
            UI.IconButton({ icon: "down", label: "Move " + c.name + " down", act: "home-move", disabled: i === groups.length - 1, data: { key: "priorityGroups", index: st.priorityGroups.indexOf(c.id), delta: 1, to: groups[i + 1] ? st.priorityGroups.indexOf(groups[i + 1].id) : "" } }) +
            UI.IconButton({ icon: "close", label: "Remove " + c.name + " from priority groups", act: "home-remove", data: { key: "priorityGroups", id: c.id } }) + "</li>"; }).join("") + "</ul>";
      else body = '<div class="chip-row">' + groups.map(function (c) {
          return '<a class="chip" href="#/calculate/c/' + c.id + '" data-nav>' + UI.icon(c.glyph) + esc(c.name) + ' <span class="n">' + scoresIn(c.id).length + "</span></a>"; }).join("") + "</div>";
      if (groups.length) action = editBtn(id, editing);
    } else if (meta.kind === "ref") {
      var names = {};
      st.recentRefs.forEach(function (e) { if (e.n) names[e.id] = e.n; });
      var list = meta.recent ? st[id] : st[id].map(function (x) { return { id: x }; });
      needRefs(list.map(function (e) { return e.id; }), names, function () { if (route.tab === "favorites") favoritesScreen(); else if (route.tab === "recents") recentsScreen(); });
      list = list.filter(function (e) { return refInfo(e.id, names); });
      body = list.length ? UI.CardList(list.map(function (e) { return refRow(e, names); }), meta.title) : empty();
      if (list.length && meta.recent) action = '<button class="section-action" type="button" data-act="clear-recent" data-key="' + id + '">Clear</button>';
    } else if (meta.kind === "consent") {
      var cd = window.Consent.data();
      if (!cd) {
        window.Consent.load(loadJSON).then(function () { if (route.tab === "recents") recentsScreen(); }).catch(function () {});
        body = UI.LoadingState({ message: "Loading…" });
      } else {
        var ce = st.recentConsent.filter(function (r) { return cd.byId[r.id]; });
        body = ce.length ? UI.CardList(ce.map(function (e) {
          var cp = cd.byId[e.id];
          return '<li class="score-card home-row"><a class="open" href="#/consent/p/' + esc(cp.id) + '" data-nav><span class="row-icon" aria-hidden="true">' + UI.icon("consent") + '</span><span class="text"><span class="title">' + esc(cp.name) +
            '</span><span class="sub">' + esc(cd.specById[cp.specialty].name) + '</span><span class="row-meta">Opened ' + esc(relTime(e.at)) + "</span></span></a></li>"; }), meta.title) : empty();
        if (ce.length) action = '<button class="section-action" type="button" data-act="clear-recent" data-key="recentConsent">Clear</button>';
      }
    } else {
      var entries = meta.recent ? st[id].filter(function (r) { return score(r.id); }) : st[id].filter(function (x) { return score(x); }).map(function (x) { return { id: x }; });
      if (!entries.length) body = empty();
      else body = UI.CardList(entries.map(function (e, i) {
          var verb = id === "recentCalc" ? "Calculated " : "Opened ";
          return homeRow(score(e.id), meta.kind, { edit: editing && meta.editable, key: id, index: st[id].map(function (x) { return typeof x === "string" ? x : x.id; }).indexOf(e.id), count: entries.length,
            sectionTitle: meta.title.toLowerCase(), time: meta.recent && e.at ? verb + relTime(e.at) : "" });
        }), meta.title);
      if (entries.length) action = meta.recent ? '<button class="section-action" type="button" data-act="clear-recent" data-key="' + id + '">Clear</button>' : editBtn(id, editing);
    }
    return UI.Section({ id: "home-" + id, title: meta.title, action: action, body: body });
  }
  function editBtn(id, editing) {
    return '<button class="section-action" type="button" data-act="home-edit" data-key="' + id + '" aria-pressed="' + editing + '">' + (editing ? "Done" : "Edit") + "</button>";
  }

  /* ---------------- CALCULATE / GUIDE lists ---------------- */
  function rootListScreen(tab) {
    var all = orderedCategories(false), hiddenN = Store.get().hiddenGroups.length;
    var quick = all.filter(function (c) { return c.collection; }), cats = all.filter(function (c) { return !c.collection; });
    var card = function (c) { return UI.CategoryCard({ category: c, href: "#/" + tab + "/c/" + c.id, count: scoresIn(c.id).length, noun: "score" }); };
    resetSearchUI();
    var body = searchBlock("search", tab === "calculate" ? "Search scores and grades" : "Search everything") + '<div id="page-body">' +
      '<nav class="segmented view-switch" aria-label="Scores view">' + [["calculate", "Calculate"], ["guide", "Read the guide"]].map(function (v) {
        return '<a href="#/' + v[0] + '" data-nav data-replace' + (tab === v[0] ? ' aria-current="page"' : "") + ">" + v[1] + "</a>"; }).join("") + "</nav>" +
      (quick.length ? UI.Section({ id: "quick", title: "Quick groups", body: '<div class="category-grid">' + quick.map(card).join("") + "</div>" }) : "") +
      UI.Section({ id: "cats", title: "All groups", body: cats.length ? '<div class="category-grid">' + cats.map(card).join("") + "</div>"
        : UI.EmptyState({ title: "All groups are hidden", message: "Show groups again in Settings.", action: UI.SecondaryButton({ label: "Manage groups", href: "#/settings/groups", icon: "settings" }) }) }) +
      (hiddenN ? '<p class="lede" style="margin-top:var(--space-4)">' + hiddenN + " hidden group" + (hiddenN > 1 ? "s" : "") + '. <a href="#/settings/groups" data-nav>Manage groups</a></p>' : "") + "</div>";
    paint(frame({ title: "Scores", tab: tab, body: body, wide: true, search: "search" }), { title: tab === "calculate" ? "Scores" : "Score guides" });
  }
  function categoryScreen(tab, catId) {
    var c = category(catId);
    if (!c) return notFound("This score group does not exist.");
    var list = scoresIn(c.id), st = Store.get(), onHome = st.priorityGroups.indexOf(c.id) >= 0, isHidden = st.hiddenGroups.indexOf(c.id) >= 0;
    var controls = '<div class="btn-row" style="margin-bottom:var(--space-2)">' +
      UI.SecondaryButton({ label: onHome ? "On Home (priority)" : "Add group to Home", icon: "pin", act: "promote-group", data: { id: c.id } }) +
      UI.SecondaryButton({ label: isHidden ? "Show group in lists" : "Hide group from lists", icon: isHidden ? "eye" : "close", act: "hide-group", data: { id: c.id } }) + "</div>" +
      (isHidden ? UI.InfoBanner({ title: "This group is hidden", message: "It does not appear in the Scores lists or on Home. Its scores remain searchable." }) : "");
    var listHtml;
    if (list.length && c.groups && c.groups.length) {
      var placed = {};
      var parts = c.groups.map(function (g) {
        var members = g.members.map(score).filter(function (s) { return s && list.indexOf(s) >= 0; });
        members.forEach(function (s) { placed[s.id] = 1; });
        return members.length ? '<h3 class="sub-h group-h">' + esc(g.title) + "</h3>" + UI.CardList(members.map(function (s) { return scoreCard(s, tab); }), g.title) : "";
      });
      var rest = list.filter(function (s) { return !placed[s.id]; });
      if (rest.length) parts.push('<h3 class="sub-h group-h">Other</h3>' + UI.CardList(rest.map(function (s) { return scoreCard(s, tab); }), "Other"));
      listHtml = parts.join("");
    } else listHtml = list.length ? UI.CardList(list.map(function (s) { return scoreCard(s, tab); }), c.name) : UI.EmptyState({ title: "No scores in this group yet" });
    var body = '<p class="lede">' + esc(c.description) + "</p>" + UI.Section({ id: "scores", title: list.length + " score" + (list.length === 1 ? "" : "s"), body: listHtml }) + '<div class="section">' + controls + "</div>";
    paint(frame({ title: c.name, tab: tab, back: true, body: body }), { title: c.name });
  }

  /* ---------------- SCORE DETAIL (shared shell, Calculate | Guide) ---------------- */
  function detailScreen(tab, id) {
    var s = score(id);
    if (!s) return notFound("This score is not in the catalogue.");
    if (tab === "guide") Store.pushRecent("recentGuide", id);   // calculators are recorded when a result is completed
    var fk = favKey(tab);
    var st = Store.get(), fav = st[fk].indexOf(id) >= 0, prio = st.priorityScores.indexOf(id) >= 0, c = category(s.category);
    var implemented = s.status === "implemented";
    var badge = badgeFor(s);
    var routeTabs = { key: "view", label: "Score view", active: tab, items: [{ id: "calculate", label: "Calculate", href: "#/calculate/s/" + id }, { id: "guide", label: "Guide", href: "#/guide/s/" + id }] };
    var head = UI.PageHead({ cls: "detail-head", kicker: c.name, title: s.abbreviation, titleCls: "abbr", sub: s.name !== s.abbreviation ? s.name : "",
      meta: badge + '<span id="version-label"></span>', tabs: routeTabs });
    var toggle = "";
    var prioBtn = UI.SecondaryButton({ label: prio ? "On Home (priority)" : "Add to Home priority", icon: "pin", act: "toggle-priority", data: { id: id } });
    var inner = implemented ? '<div id="score-host">' + UI.LoadingState({ message: "Loading " + s.abbreviation + "…", rows: 3 }).replace("loading-state", "loading-state delayed") + "</div>" : (tab === "calculate" ? calcShell(s) : guideShell(s));
    var body = head + toggle + inner + '<div class="section btn-row">' + prioBtn + "</div>" + (tab === "guide" ? noteBlock("g:" + id, s.abbreviation) : "");
    var favNoun = tab === "guide" ? "favourite guides" : "favourite scores";
    var favBtn = UI.IconButton({ icon: "star", label: (fav ? "Remove from " : "Add to ") + favNoun, act: "toggle-favorite", pressed: fav, data: { id: id, key: fk } });
    paint(frame({ title: s.abbreviation, tab: tab, back: true, body: body, actions: [favBtn], wide: tab === "calculate" }), { title: s.abbreviation + (tab === "guide" ? " guide" : "") });
    if (!implemented) return;
    var routeAtLoad = location.hash, restoreY = goingBackY;
    loadScore(id).then(function (sc) {
      if (location.hash !== routeAtLoad) return;
      var host = document.getElementById("score-host"); if (!host) return;
      document.getElementById("version-label").textContent = sc.version.label;
      if (tab === "calculate") {
        var answers = SESSION_ANSWERS[id] || (SESSION_ANSWERS[id] = window.InsulaEngine.engine.initialAnswers(sc));
        var recorded = false;
        window.Calculator.mount(host, sc, answers, { links: scoreLinks("calculate"), toast: toast, guideHref: "#/guide/s/" + id,
          caseSaved: function (sid) { return CASE.filter(function (x) { return x.id === sid && x.site; }).map(function (x) { return { label: x.site, value: x.value, opt: x.opt }; }); },
          caseRemove: function (sid, site) { for (var i = CASE.length - 1; i >= 0; i--) if (CASE[i].id === sid && String(CASE[i].site).toLowerCase() === String(site).toLowerCase()) CASE.splice(i, 1); },
          onCase: function (scoreDoc, res, o) {
            var how = caseAdd(scoreDoc, res, o); if (o && o.quiet) return;
            toast(scoreDoc.abbreviation + (o && o.label ? " (" + o.label + ")" : "") + (how === "updated" ? " updated in" : " added to") + " case notes (" + CASE.length + ")", { label: "Open", run: function () { navigate("#/notes"); } });
          }, onResult: function (r) {
          // Record use only for a completed calculation (score id + time only; inputs are never stored).
          if ((r.status === "complete" || r.status === "not-interpretable") && !recorded) { recorded = true; Store.pushRecent("recentCalc", id); }
          if (r.status === "incomplete") recorded = false;
          var j = JSON.stringify(answers), was = SESSION_SEEN[id]; if (!was || was.j !== j) SESSION_SEEN[id] = { j: j, at: Date.now(), blank: j === JSON.stringify(window.InsulaEngine.engine.initialAnswers(sc)) };
        } });
        staleNote();
        document.body.classList.add("has-result-bar");
      } else {
        // Score content is immutable for the session, so the generated Guide is cached per score.
        host.innerHTML = GUIDE_CACHE[id] || (GUIDE_CACHE[id] = window.Calculator.guideHTML(sc, scoreLinks("guide"), "#/calculate/s/" + id, { clusters: RELATED, entry: score }));
        UI.syncAcc(host);
      }
      if (restoreY) window.scrollTo(0, restoreY);
    }).catch(function (e) {
      var host = document.getElementById("score-host");
      if (host) host.innerHTML = UI.ErrorState({ title: s.abbreviation + " could not be loaded", message: e.message, action: UI.SecondaryButton({ label: "Back to " + c.name, href: "#/" + tab + "/c/" + c.id, icon: "back" }) });
    });
  }
  /* Answers stay while the app is open, so a calculator can still hold the last patient's. After five minutes the page says so,
     with a button that clears them. Checked when a calculator opens and when the app comes back to the front. */
  var STALE_MS = 5 * 60000;
  function staleNote() {
    var host = document.getElementById("score-host"), seen = route.tab === "calculate" && route.kind === "s" ? SESSION_SEEN[route.id] : null, old = document.getElementById("stale-note");
    if (old) old.remove();
    if (!host || !seen || seen.blank || Date.now() - seen.at < STALE_MS) return;
    host.insertAdjacentHTML("beforebegin", '<div class="stale-note" id="stale-note" role="status"><p>Answers from ' + esc(relTime(seen.at)) + " are still filled in.</p>" + UI.SecondaryButton({ label: "Start fresh", icon: "reset", act: "calc-fresh" }) + "</div>");
  }
  document.addEventListener("visibilitychange", function () { if (document.visibilityState === "visible") staleNote(); });
  function calcShell(s) {
    var rows = ""; for (var i = 1; i <= 3; i++) rows += '<div class="row"><span class="dot" aria-hidden="true"></span>Component ' + i + " (pending verification)</div>";
    var why = UI.WarningBanner({ title: "Calculator not available yet", message: "This is a placeholder in the app shell. Scoring criteria are added only after the published version, sources and licensing are verified." });
    return '<div class="section">' + why + "</div>" +
      '<div class="detail-grid two"><div>' + UI.Section({ id: "inputs", title: "Inputs", body: '<div class="input-shell" aria-label="Input placeholders">' + rows + "</div>" }) + "</div>" +
      '<div class="aside">' + UI.Section({ id: "result", title: "Result", body: UI.ResultCard({ tone: "incomplete", label: "Not available", value: "–", meta: s.abbreviation + " · placeholder", summary: "No calculation in this build." }) +
        '<div class="btn-row" style="margin-top:var(--space-3)">' + UI.SecondaryButton({ label: "Reset", icon: "reset", disabled: true }) +
        UI.SecondaryButton({ label: "Open guide", icon: "guide", href: "#/guide/s/" + s.id, replace: true }) + "</div>" }) + "</div></div>";
  }
  function guideShell(s) {
    var reviewNote = "";
    var toc = '<nav class="toc" aria-label="Guide sections">' + GUIDE_SECTIONS.map(function (t, i) { return '<a href="#" data-jump="g-' + t[0] + '">' + (i + 1) + ". " + esc(t[1]) + "</a>"; }).join("") + "</nav>";
    var groups = RELATED.filter(function (c) { return c.members.indexOf(s.id) >= 0; });
    var relatedHtml = groups.length ? groups.map(function (c) {
      return '<div class="g-cluster" data-cluster="' + esc(c.id) + '"><h4 class="sub-h">' + esc(c.title) + '</h4><ul class="card-list">' + c.members.filter(function (m) { return m !== s.id && score(m); }).map(function (m) {
        var e = score(m); return '<li class="score-card related-row" data-related="' + esc(m) + '"><a class="open" href="#/guide/s/' + m + '" data-nav><span class="text"><span class="title">' + esc(e.abbreviation) + '</span><span class="sub">' + esc(e.name) + "</span></span></a></li>"; }).join("") + "</ul></div>";
    }).join("") : '<p class="lede">None listed.</p>';
    var cards = GUIDE_SECTIONS.map(function (t, i) {
      return UI.SectionCard({ id: "g-" + t[0], number: i + 1, title: t[1], body: t[0] === "related" ? relatedHtml : '<p class="lede" style="margin:0">Content pending verification.</p><div class="placeholder-lines" aria-hidden="true"><i></i><i></i><i></i></div>' });
    }).join("");
    return reviewNote + '<div class="guide-nav top" data-block="guide-nav-top">' + UI.PrimaryButton({ label: "Calculate", icon: "calculate", href: "#/calculate/s/" + s.id, replace: true }) + "</div>" +
      UI.Section({ id: "contents", title: "Contents", body: toc }) + '<div class="section">' + cards + "</div>" +
      '<div class="section guide-nav bottom" data-block="guide-nav-bottom">' + UI.PrimaryButton({ label: "Calculate this score", icon: "calculate", href: "#/calculate/s/" + s.id, replace: true, block: true }) + "</div>";
  }

  /* ---------------- CONSENT ---------------- */
  function consentScreen(r) {
    var C = window.Consent, data = C.data();
    if (!data) {
      paint(frame({ title: "Consent", tab: "consent", back: !!r.kind, body: UI.LoadingState({ message: "Loading consent guide…", rows: 3 }) }), { title: "Consent" });
      var at = location.hash;
      C.load(loadJSON).then(function () { if (location.hash === at) consentScreen(parse()); }).catch(function (e) {
        if (location.hash !== at) return;
        paint(frame({ title: "Consent", tab: "consent", back: !!r.kind, body: UI.ErrorState({ title: "Consent guide could not be loaded", message: e.message, action: UI.PrimaryButton({ label: "Try again", icon: "reset", href: "#/consent" }) }) }), { title: "Consent" });
      });
      return;
    }
    if (!r.kind) return paint(frame({ title: "Consent", tab: "consent", body: C.rootBody(Store), wide: true, search: "consent-search" }), { title: "Consent" });
    if (r.kind === "checklist") return paint(frame({ title: "Before you take consent", tab: "consent", back: true, body: C.checklistBody() }), { title: "Consent checklist" });
    if (r.kind === "c") {
      var sp = data.specById[r.id]; if (!sp) return notFound("This sub-specialty does not exist.");
      return paint(frame({ title: sp.name, tab: "consent", back: true, body: C.specialtyBody(sp) }), { title: sp.name });
    }
    if (r.kind === "p") {
      var p = data.byId[r.id]; if (!p) return notFound("This procedure is not in the consent guide.");
      Store.pushRecent("recentConsent", p.id, 0, p.name);   // procedure id and time only
      return paint(frame({ title: "Consent", tab: "consent", back: true, body: C.procedureBody(p, Store), actions: [refStar("c:" + p.id)] }), { title: p.name });
    }
    notFound("This page does not exist.");
  }

  /* ---------------- MEDICATION REFERENCE (opened from Guide and Home; their own tabs in the bottom bar) ---------------- */
  function linkNames(D) {
    if (CATALOG) { var nm = {}; CATALOG.scores.forEach(function (x) { nm[x.id] = x.abbreviation; }); D.setNames("score", nm); }
    if (window.Consent && window.Consent.data()) { var cn = {}; window.Consent.data().procedures.forEach(function (x) { cn[x.id] = x.name; }); D.setNames("consent", cn); }
  }
  function refStar(ref, name) {
    var on = Store.get().favoriteRefs.indexOf(ref) >= 0;
    return UI.IconButton({ icon: "star", label: (on ? "Remove " : "Add ") + (name ? name + " " : "") + (on ? "from " : "to ") + "favourites", act: "toggle-favorite", pressed: on, data: { id: ref, key: "favoriteRefs" } });
  }
  function drugsScreen(r) {
    var D = window.Drugs, data = D.data(), dtab = ["protocols", "t", "c"].indexOf(r.kind) >= 0 ? "protocols" : "drugs", dname = dtab === "protocols" ? "Protocols" : "Drugs";
    if (!data) {
      paint(frame({ title: dname, tab: dtab, back: !!r.id, body: UI.LoadingState({ message: "Loading…", rows: 3 }) }), { title: "Drugs" });
      var at = location.hash;
      D.load(loadJSON).then(function () { if (location.hash === at) drugsScreen(parse()); }).catch(function (e) {
        if (location.hash !== at) return;
        paint(frame({ title: "Drugs", tab: dtab, back: true, body: UI.ErrorState({ title: "Drugs could not be loaded", message: e.message, action: UI.PrimaryButton({ label: "Try again", icon: "reset", href: "#/drugs" }) }) }), { title: "Drugs" });
      });
      return;
    }
    if (!r.kind || r.kind === "monographs") return paint(frame({ title: "Drugs", tab: dtab, body: D.monographsBody(), wide: true, search: "drug-search" }), { title: "Drugs" });
    if (r.kind === "protocols") return paint(frame({ title: "Protocols", tab: dtab, body: D.protocolsBody(), wide: true, search: "drug-search" }), { title: D.titles.protocols });
    if (r.kind === "az") return paint(frame({ title: "Drugs", tab: dtab, body: D.azBody(), wide: true, search: "drug-search" }), { title: "Drugs A to Z" });
    if (r.kind === "f") {
      var f = data.familyById[r.id]; if (!f) return notFound("This drug family does not exist.");
      return paint(frame({ title: "Drugs", tab: dtab, back: true, body: D.familyBody(f), wide: true, search: "drug-search" }), { title: f.title });
    }
    if (r.kind === "t") {
      var t = data.byId[r.id]; if (!t) return notFound("This protocol does not exist.");
      linkNames(D); Store.pushRecent("recentRefs", "t:" + t.id, 0, D.topicShort(t));   // page id, name and time only
      if (t.consent.length && !window.Consent.data()) { var tat = location.hash; window.Consent.load(loadJSON).then(function () { if (location.hash !== tat) return; linkNames(D); var b = document.querySelector("[id=acc-related] .acc-body"), tpl = document.createElement("template"); tpl.innerHTML = D.topicBody(t); if (b) b.innerHTML = tpl.content.querySelector("[id=acc-related] .acc-body").innerHTML; }).catch(function () {}); }
      return paint(frame({ title: "Protocols", tab: dtab, back: true, body: D.topicBody(t) + noteBlock("t:" + t.id, D.topicShort(t)), actions: [refStar("t:" + t.id)] }), { title: t.title });
    }
    if (r.kind === "c") {
      var tp = D.toolPage(r.id); if (!tp) return notFound("This calculator does not exist.");
      return paint(frame({ title: "Protocols", tab: dtab, back: true, body: tp }), { title: "Calculator" });
    }
    if (r.kind === "d") {
      var m = data.drugById[r.id]; if (!m) return notFound("This medicine is not in the reference.");
      linkNames(D); Store.pushRecent("recentRefs", "d:" + m.id, 0, m.name);
      if (!D.page(m.id)) {
        var dat = location.hash;
        D.loadPage(m.id, loadJSON).then(function () { if (location.hash === dat) drugsScreen(parse()); }).catch(function (e) {
          if (location.hash !== dat) return;
          paint(frame({ title: "Drugs", tab: dtab, back: true, body: UI.ErrorState({ title: "This drug page could not be loaded", message: e.message, action: UI.PrimaryButton({ label: "Try again", icon: "reset", href: dat }) }) }), { title: m.name });
        });
      }
      return paint(frame({ title: "Drugs", tab: dtab, back: true, body: D.drugBody(m) + noteBlock("d:" + m.id, m.name), actions: [refStar("d:" + m.id)] }), { title: m.name });
    }
    notFound("This page does not exist.");
  }

  /* ---------------- EXAM & VIVA (opened from Home and Guide; the Guide tab stays highlighted) ---------------- */
  function examNames(E) {
    if (CATALOG) { var nm = {}; CATALOG.scores.forEach(function (x) { nm[x.id] = x.abbreviation; }); E.setNames("scores", nm); }
    var dd = window.Drugs && window.Drugs.data(), cd = window.Consent && window.Consent.data();
    if (dd) { var dn = {}, tn = {}; dd.drugs.forEach(function (m) { dn[m.id] = m.name; }); dd.topics.forEach(function (t) { tn[t.id] = t.title.split(":")[0]; }); E.setNames("drugs", dn); E.setNames("protocols", tn); }
    if (cd) { var cn = {}; cd.procedures.forEach(function (p) { cn[p.id] = p.name; }); E.setNames("consent", cn); }
    [["exam", window.Exam], ["library", window.Library]].forEach(function (x) { var d = x[1].data(), m = {}; if (d) { d.topics.forEach(function (t) { m[t.id] = t.title; }); E.setNames(x[0], m); } });
  }
  /** Exam & viva and the Library: the same three screens over different content. */
  function examScreen(r) {
    var lib = r.tab === "library", E = lib ? window.Library : window.Exam, C = E.cfg, data = E.data(), at = location.hash;
    var show = function (o, t) { paint(frame(Object.assign({ tab: "home", back: true }, o)), { title: t || o.title }); };
    var redraw = function () { if (location.hash === at) { examNames(E); var y = window.scrollY; examScreen(parse()); window.scrollTo(0, y); } };
    if (!data) {
      show({ title: C.title, body: UI.LoadingState({ message: "Loading…", rows: 3 }) });
      E.load(loadJSON).then(function () { if (location.hash === at) examScreen(parse()); }).catch(function (e) {
        if (location.hash !== at) return;
        show({ title: C.title, body: UI.ErrorState({ title: C.title + " could not be loaded", message: e.message, action: UI.PrimaryButton({ label: "Try again", icon: "reset", href: C.base }) }) });
      });
      return;
    }
    if (!r.kind) return show({ title: C.title, body: E.rootBody(), wide: true, search: C.search });
    if (r.kind === "s") {
      var sp = data.specById[r.id]; if (!sp) return notFound("This section is not in " + C.title + ".");
      examNames(E);
      // the ranked lists show drug and protocol names: load the drug data once, then redraw
      if (sp.essentials && !window.Drugs.data()) window.Drugs.load(loadJSON).then(redraw).catch(function () {});
      return show({ title: C.title, body: E.specialtyBody(sp), wide: true, search: C.search }, sp.name);
    }
    if (r.kind === "t") {
      var t = data.byId[r.id]; if (!t) return notFound("This page is not in " + C.title + ".");
      examNames(E);
      Store.pushRecent("recentRefs", (lib ? "l:" : "e:") + t.id, 0, t.title);
      // names of linked drugs, protocols, consent procedures and notes come from their own data: load it once, then redraw
      var rel = t.related || {}, need = [];
      [["Drugs", ["drugs", "protocols"]], ["Consent", ["consent"]], ["Exam", ["exam"]], ["Library", ["library"]]].forEach(function (m) {
        if (!window[m[0]].data() && m[1].some(function (k) { return (rel[k] || []).length; }) || m[0] === "Drugs" && !window.Drugs.data()) need.push(window[m[0]].load(loadJSON)); });
      if (need.length) Promise.all(need).then(redraw).catch(function () {});
      var ref = (lib ? "l:" : "e:") + t.id;
      return show({ title: C.title, body: E.topicBody(t) + noteBlock(ref, t.title), actions: [refStar(ref)] }, t.title);
    }
    notFound("This page does not exist.");
  }

  /* ---------------- DOCUMENTS ---------------- */
  function documentsScreen(r, edit) {
    var X = window.Documents, at = location.hash;
    if (!X.data()) {
      paint(frame({ title: "Documents", tab: "home", back: true, body: UI.LoadingState({ message: "Loading…", rows: 3 }) }), { title: "Documents" });
      X.load(loadJSON).then(function () { if (location.hash === at) documentsScreen(parse()); }).catch(function (e) {
        if (location.hash === at) paint(frame({ title: "Documents", tab: "home", back: true, body: UI.ErrorState({ title: "Templates could not be loaded", message: e.message, action: UI.PrimaryButton({ label: "Try again", icon: "reset", href: at }) }) }), { title: "Documents" }); });
      return;
    }
    if (!r.kind) return paint(frame({ title: "Documents", tab: "home", back: true, body: X.listBody() }), { title: "Documents" });
    var b = r.kind === "t" && X.page(r.id, edit, CASE.length > 0); if (!b) return notFound("This template does not exist.");
    paint(frame({ title: "Documents", tab: "home", back: true, body: b, actions: [refStar("w:" + r.id)] }), { title: X.data().byId[r.id].title }); X.after();
  }
  document.addEventListener("click", function (ev) {
    var b = ev.target.closest && ev.target.closest(".doc [data-doc], .doc [data-act]");
    if (b) window.Documents.click(b, { toast: toast, caseText: caseText, open: function (id, edit) { documentsScreen({ kind: "t", id: id }, edit); } });
  });
  window.Timers.hook({ mark: function (msg) { toast(msg); announce(msg); } }); window.Timers.start();

  document.addEventListener("change", function (ev) { if (ev.target.id === "timer-buzz") window.Timers.setBuzz(ev.target.checked); });

  /* ---------------- PERSONAL NOTES on reference pages ----------------
     The user's own study notes, one per page, saved on this phone and included in the settings backup. */
  function noteBlock(ref, name) {
    var v = Store.get().pageNotes[ref];
    return '<div class="acc-page note-page">' + UI.AccGroup(UI.Acc("mynote", "My note", '<label class="vh" for="my-note">My note on ' + esc(name) + '</label><textarea id="my-note" class="case-free" rows="4" maxlength="' + Store.NOTE_MAX + '" data-ref="' + esc(ref) + '" data-name="' + esc(name) +
      '" placeholder="Your own study note on this page">' + esc(v ? v.t : "") + '</textarea><p class="field-help">Saved on this phone as you type. Keep patient details out of it.</p>', !!v), false) + "</div>";
  }
  var noteT = 0, notePending = null;
  function saveNote() {
    clearTimeout(noteT); var p = notePending; notePending = null; if (!p) return;
    Store.update(function (x) { if (p.t.trim()) x.pageNotes[p.ref] = { t: p.t, at: Date.now(), n: p.n }; else delete x.pageNotes[p.ref]; return x; });
  }
  document.addEventListener("input", function (ev) {
    if (!ev.target || ev.target.id !== "my-note") return;
    notePending = { ref: ev.target.dataset.ref, n: ev.target.dataset.name, t: ev.target.value };
    clearTimeout(noteT); noteT = setTimeout(saveNote, 400);
  });
  window.addEventListener("hashchange", saveNote, true);
  document.addEventListener("visibilitychange", function () { if (document.visibilityState === "hidden") saveNote(); });
  function myNotesSection(st) {
    var refs = Object.keys(st.pageNotes).sort(function (a, b) { return st.pageNotes[b].at - st.pageNotes[a].at; }), names = {};
    refs.forEach(function (k) { names[k] = st.pageNotes[k].n; });
    var rows = refs.map(function (k) { var K = { t: "#/drugs/t/", d: "#/drugs/d/", e: "#/exam/t/", l: "#/library/t/", g: "#/guide/s/" }[k.slice(0, 1)], one = st.pageNotes[k].t.replace(/\s+/g, " ").trim();
      return linkRow({ href: K + k.slice(2), name: names[k] || k.slice(2), kind: one.length > 90 ? one.slice(0, 88) + "…" : one, icon: "notes" }); });
    return UI.Section({ id: "home-mynotes", title: "My notes", body: rows.length ? UI.CardList(rows, "My notes") : UI.EmptyState({ compact: true, icon: "notes", title: "No notes yet.", message: "Open My note at the end of any protocol, drug, library, exam or score guide page." }) });
  }

  /* ---------------- SETTINGS ---------------- */
  function reorderRow(o) {
    var b = '<div class="reorder-row' + (o.hidden ? " is-hidden" : "") + (o.moved ? " is-moved" : "") + '"><span class="text"><span class="label">' + esc(o.label) + "</span>" + (o.desc ? '<span class="desc">' + esc(o.desc) + "</span>" : "") + "</span>" +
      UI.IconButton({ icon: "up", label: "Move " + o.label + " up", act: "move", disabled: o.index === 0, data: { key: o.key, index: o.index, delta: -1 } }) +
      UI.IconButton({ icon: "down", label: "Move " + o.label + " down", act: "move", disabled: o.index === o.count - 1, data: { key: o.key, index: o.index, delta: 1 } });
    if (o.remove) b += UI.IconButton({ icon: "close", label: "Remove " + o.label, act: "remove", data: { key: o.key, id: o.id } });
    if (o.visibility != null) b += '<span class="toggle"><input type="checkbox" role="switch" aria-label="Show ' + esc(o.label) + '" data-act="' + o.visibilityAct + '" data-id="' + esc(o.id) + '"' + (o.visibility ? " checked" : "") + '><span class="track"></span></span>';
    return "<li>" + b + "</div></li>";
  }
  var lastMoved = null;
  function managedList(key, items, labelOf, descOf, addLabel, emptyMsg) {
    var list = items.length ? '<ul class="settings-list">' + items.map(function (x, i) {
      return reorderRow({ key: key, id: x.id, index: i, count: items.length, label: labelOf(x), desc: descOf(x), remove: true, moved: lastMoved && lastMoved.key === key && lastMoved.index === i });
    }).join("") + "</ul>" : UI.EmptyState({ compact: true, icon: "inbox", title: "None selected", message: emptyMsg });
    return list + '<div style="margin-top:var(--space-3)">' + UI.SecondaryButton({ label: addLabel, icon: "plus", href: "#/settings/pick/" + key, block: true }) + "</div>";
  }
  function favSec(key) { return { favorites: "s-favorites", favoriteGuides: "s-favguides" }[key] || "s-fav-" + key.slice(4); }
  /** Settings, Favourites: one row for every kind of page, then a list, in order, for each kind that has something in it. */
  function favSections(st) {
    needRefs(st.favoriteRefs, {}, function () { if (route.tab === "settings" && route.kind === "favourites") settingsScreen(); });
    var add = '<ul class="card-list settings-index">' + FAV_KINDS.map(function (k) { var n = favsOf(st, k[0]).length;
      return '<li class="score-card"><a class="open" href="#/settings/pick/' + k[0] + '" data-nav><span class="row-icon" aria-hidden="true">' + UI.icon(k[2]) + '</span><span class="text"><span class="title">' + k[1] + '</span><span class="sub">' + (n ? n + " saved" : "None yet") + "</span></span>" + UI.icon("plus", "chev") + "</a></li>"; }).join("") + "</ul>";
    return UI.Section({ id: "s-favadd", title: "Add favourites", body: '<p class="lede">Choose from a list here, or tap the star at the top of any page.</p>' + add }) +
      FAV_KINDS.map(function (k) {
        var ref = k[0].slice(0, 4) === "ref-", list = favsOf(st, k[0]); if (!list.length) return "";
        var rows = list.map(function (id, i) { var x = ref ? refInfo(id) : score(id); if (!x) return "";
          return reorderRow({ key: k[0], id: id, index: i, count: list.length, label: ref ? x.name : x.abbreviation, desc: ref ? "" : sub(x), remove: true, moved: lastMoved && lastMoved.key === k[0] && lastMoved.index === i }); }).join("");
        return rows && UI.Section({ id: favSec(k[0]), title: k[1], body: '<ul class="settings-list">' + rows + "</ul>" });
      }).join("");
  }
  var SETTINGS_PAGES = [
    { id: "appearance", title: "Appearance", icon: "eye", sub: "Theme, high contrast and which units show first", sections: ["s-appearance", "s-units"] },
    { id: "home", title: "Home and startup", icon: "home", sub: "Startup screen, Home layout, priority scores and groups", sections: ["s-startup", "s-home", "s-priority", "s-pgroups"] },
    { id: "favourites", title: "Favourites", icon: "star", sub: "Scores, protocols, drugs, consent, library and more", sections: ["s-favadd"].concat(FAV_KINDS.map(function (k) { return favSec(k[0]); })) },
    { id: "groups", title: "Score groups", icon: "list", sub: "Order and show or hide groups in Scores", sections: ["s-groups"] },
    { id: "consent", title: "Consent forms", icon: "consent", sub: "Languages, hospitals with their headers, doctors", sections: ["s-consent-langs", "s-consent-names"] },
    { id: "data", title: "History and data", icon: "clock", sub: "Recent items, my notes, back up or move settings, reset", sections: ["s-history", "s-notes", "s-backup", "s-data"] },
    { id: "about", title: "About", icon: "info", sub: "Version, share, updates, what is inside, privacy", sections: ["s-about", "s-share", "s-updates", "s-contents", "s-privacy", "s-more"] }
  ];
  /* Settings backup: Android saves the file through the system "Save to" picker (Android.saveFile); a browser downloads it. */
  function backupName() { var d = new Date(); return "insula-neuro-score-settings-" + d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2) + ".json"; }
  function exportSettings() {
    var text = Store.exportJSON(), name = backupName();
    try { if (window.Android && window.Android.saveFile) { window.__insSaved = function (ok) { window.__insSaved = null; toast(ok ? "Settings saved to the file you chose" : "Settings were not saved"); }; window.Android.saveFile(name, text); return; } } catch (e) {}
    var a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([text], { type: "application/json" })); a.download = name;
    document.body.appendChild(a); a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
    toast("Settings exported");
  }
  function importSettingsFile(file) {
    if (!file) return;
    if (file.size > 30000000) { toast("This file is too large to be a settings backup"); return; }
    var rd = new FileReader();
    rd.onload = function () {
      if (!window.confirm("Replace all your current settings, saved names and letterheads with the ones in this file?")) return;
      var r = Store.importJSON(String(rd.result || ""));
      if (!r.ok) { toast(r.error); return; }
      applyTheme(); window.Timers.start(); settingsScreen(); toast("Settings imported");
    };
    rd.onerror = function () { toast("The file could not be read"); };
    rd.readAsText(file);
  }
  document.addEventListener("change", function (ev) { if (ev.target && ev.target.id === "import-file") importSettingsFile(ev.target.files && ev.target.files[0]); });
  function settingsScreen() {
    var st = Store.get();
    var appearance = UI.Segmented({ label: "Appearance", act: "set-pref", key: "theme", value: st.theme, options: [{ value: "system", label: "System" }, { value: "light", label: "Light" }, { value: "dark", label: "Dark" }] }) +
      '<ul class="settings-list" style="margin-top:var(--space-3)"><li>' + UI.Toggle({ id: "hc", label: "High contrast", description: "Stronger borders and text", checked: st.highContrast, act: "toggle-contrast" }) + "</li></ul>" +
      '<p class="lede" style="margin-top:var(--space-2)">Text size follows your device font size setting.</p>';
    var unitPref = UI.Segmented({ label: "Units shown first", act: "set-pref", key: "units", value: st.units, options: [{ value: "si", label: "International (SI)" }, { value: "cv", label: "Conventional" }] }) +
      '<p class="lede" style="margin-top:var(--space-2)">For normal values and the Numbers pages, for example mmol/L or mg/dL. Both are always shown. Drug doses and calculators do not change.</p>';
    var startup = UI.Segmented({ label: "Startup screen", act: "set-pref", key: "startup", value: st.startup, options: [{ value: "home", label: "Home" }, { value: "calculate", label: "Scores" }, { value: "protocols", label: "Protocols" }, { value: "drugs", label: "Drugs" }, { value: "consent", label: "Consent" }].concat(st.startup === "guide" ? [{ value: "guide", label: "Guides" }] : []) });
    var homeLayout = '<ul class="settings-list">' + st.homeSections.map(function (h, i) {
      return reorderRow({ key: "homeSections", id: h.id, index: i, count: st.homeSections.length, label: HOME_SECTION_META[h.id].title, hidden: !h.visible,
        visibility: h.visible, visibilityAct: "toggle-section", moved: lastMoved && lastMoved.key === "homeSections" && lastMoved.index === i });
    }).join("") + "</ul>";
    var sc = function (x) { return x.abbreviation; }, sd = function (x) { return sub(x); };
    var prio = managedList("priorityScores", st.priorityScores.map(score).filter(Boolean), sc, sd, "Choose priority scores", "Priority scores appear first on Home.");
    var groups = managedList("priorityGroups", st.priorityGroups.map(category).filter(Boolean), function (c) { return c.name; }, function (c) { return scoresIn(c.id).length + " items"; }, "Choose priority groups", "Priority groups appear as shortcuts on Home.");
    var allCats = orderedCategories(true);
    var groupVis = '<ul class="settings-list">' + allCats.map(function (c, i) {
      return reorderRow({ key: "groupOrder", id: c.id, index: i, count: allCats.length, label: c.name, desc: scoresIn(c.id).length + " items", hidden: st.hiddenGroups.indexOf(c.id) >= 0,
        visibility: st.hiddenGroups.indexOf(c.id) < 0, visibilityAct: "toggle-group-visible", moved: lastMoved && lastMoved.key === "groupOrder" && lastMoved.index === i });
    }).join("") + "</ul>";
    lastMoved = null;
    var all =
      UI.Section({ id: "s-appearance", title: "Appearance", body: appearance }) +
      UI.Section({ id: "s-units", title: "Units shown first", body: unitPref }) +
      UI.Section({ id: "s-startup", title: "Startup screen", body: startup }) +
      UI.Section({ id: "s-consent-langs", title: "Consent languages", body: consentLangsBody(st) }) +
      UI.Section({ id: "s-consent-names", title: "Consent forms: hospitals and doctors", body: '<p class="lede">Names saved here can be picked from a list on the consent and refusal forms; the default is filled in for you. Each hospital can have its own header image (letterhead), printed at the top of the PDF. Only these names and headers are saved, never patients\' details.</p>' +
        namesList("savedHospitals", "defaultHospital", "Hospital", st) + namesList("savedDoctors", "defaultDoctor", "Doctor", st) }) +
      UI.Section({ id: "s-home", title: "Home layout", body: '<p class="lede">Order and show or hide the sections below the tiles on Home. Favourites and recents have their own tiles.</p>' + homeLayout }) +
      favSections(st) +
      UI.Section({ id: "s-priority", title: "Priority scores", body: prio }) +
      UI.Section({ id: "s-pgroups", title: "Priority groups", body: groups }) +
      UI.Section({ id: "s-groups", title: "Score groups", body: '<p class="lede">Order the groups and choose which are visible. Hidden groups are also left out of Home.</p>' + groupVis }) +
      UI.Section({ id: "s-history", title: "History", body: '<p class="lede">Kept only on this device: the item and the time. Calculator inputs and names are never stored.</p>' +
        '<ul class="settings-list">' +
        '<li class="reorder-row"><span class="text"><span class="label">Recently used calculators</span><span class="desc">' + st.recentCalc.length + " item" + (st.recentCalc.length === 1 ? "" : "s") + "</span></span>" +
          UI.SecondaryButton({ label: "Clear", act: "clear-recent", data: { key: "recentCalc" }, disabled: !st.recentCalc.length }) + "</li>" +
        '<li class="reorder-row"><span class="text"><span class="label">Recently viewed guides</span><span class="desc">' + st.recentGuide.length + " item" + (st.recentGuide.length === 1 ? "" : "s") + "</span></span>" +
          UI.SecondaryButton({ label: "Clear", act: "clear-recent", data: { key: "recentGuide" }, disabled: !st.recentGuide.length }) + "</li>" +
        '<li class="reorder-row"><span class="text"><span class="label">Recently opened consents</span><span class="desc">' + st.recentConsent.length + " item" + (st.recentConsent.length === 1 ? "" : "s") + "</span></span>" +
          UI.SecondaryButton({ label: "Clear", act: "clear-recent", data: { key: "recentConsent" }, disabled: !st.recentConsent.length }) + "</li>" +
        '<li class="reorder-row"><span class="text"><span class="label">Recently opened pages</span><span class="desc">' + st.recentRefs.length + " item" + (st.recentRefs.length === 1 ? "" : "s") + "</span></span>" +
          UI.SecondaryButton({ label: "Clear", act: "clear-recent", data: { key: "recentRefs" }, disabled: !st.recentRefs.length }) + "</li></ul>" +
        '<div style="margin-top:var(--space-3)">' + UI.SecondaryButton({ label: "Clear all history", icon: "clock", act: "clear-recent", data: { key: "all" }, block: true, disabled: !st.recentCalc.length && !st.recentGuide.length && !st.recentConsent.length && !st.recentRefs.length }) + "</div>" }) +
      UI.Section({ id: "s-notes", title: "My notes and templates", body: '<ul class="settings-list"><li class="reorder-row"><span class="text"><span class="label">Notes on pages</span><span class="desc">' + Object.keys(st.pageNotes).length + ' saved. They are listed in Favourites.</span></span></li><li class="reorder-row"><span class="text"><span class="label">Document templates you changed</span><span class="desc">' + Object.keys(st.docTemplates).length + '</span></span></li></ul>' +
        (Object.keys(st.pageNotes).length ? '<div class="btn-row" style="margin-top:var(--space-3)">' + UI.SecondaryButton({ label: "Delete all my notes", icon: "close", act: "clear-notes" }) + "</div>" : "") }) +
      UI.Section({ id: "s-backup", title: "Back up or move settings", body: '<p class="lede">Save your settings to a file, then import it on a new phone or after reinstalling. The file holds your preferences, saved hospitals and doctors with their letterheads, favourites, recent items, your notes and your own document templates. The app adds no patient details to it. Android backups do not include this app, so keep the file somewhere safe.</p>' +
        '<div class="btn-stack">' + UI.SecondaryButton({ label: "Export settings", icon: "down", act: "export-settings", block: true }) +
        UI.SecondaryButton({ label: "Import settings", icon: "reset", act: "import-settings", block: true }) + "</div>" +
        '<input type="file" id="import-file" accept="application/json,.json" hidden>' }) +
      UI.Section({ id: "s-data", title: "Data on this device", body: '<div class="btn-row">' +
        UI.SecondaryButton({ label: "Reset all settings", icon: "reset", act: "reset-all" }) + "</div>" +
        (Store.storageAvailable() ? "" : '<div style="margin-top:var(--space-3)">' + UI.WarningBanner({ title: "Settings cannot be saved", message: "Device storage is unavailable. Changes will last only until the app closes." }) + "</div>") }) +
      UI.Section({ id: "s-about", title: "About", body: aboutCard() }) +
      UI.Section({ id: "s-share", title: "Share", body: '<p class="lede">Send a colleague a short message about the app, with the download link. You can change the words before you send it.</p>' +
        '<blockquote class="share-msg">' + shareMessage().split("\n\n").map(function (x) { return "<p>" + esc(x) + "</p>"; }).join("") + "</blockquote>" +
        UI.PrimaryButton({ label: "Share with a colleague", icon: "share", act: "share-app", block: true }) }) +
      UI.Section({ id: "s-updates", title: "Updates", body: updatesBody() }) +
      UI.Section({ id: "s-contents", title: "What is inside", body: contentsBody() }) +
      UI.Section({ id: "s-privacy", title: "Privacy and safety", body: '<div class="about"><p>A clinical calculation tool and reference guide. It does not diagnose and does not make treatment decisions. Check every result against the patient and your hospital protocols.</p>' +
        "<p>Works offline. Preferences, saved hospital and doctor names, letterheads, your own page notes and changed templates are stored only on this device. Patient details typed into forms, documents and calculators are not saved. Keep them out of your notes and templates.</p>" +
        "<p>The app goes online only when you tap Check for updates, to read the latest version number from the app's public release page on GitHub. Nothing about you or your patients is sent.</p><p class='field-help'>ASPECTS slices: Insula illustration library, from BodyParts3D, © The Database Center for Life Science, CC BY 4.0. Level above the basal ganglia: MNI ICBM152 template, © 1993-2009 Louis Collins, McConnell Brain Imaging Centre, Montreal Neurological Institute, McGill University, and the arterial atlas of Liu CF et al., Sci Data 2023;10:74, CC BY-SA 4.0.</p></div>" }) +
      UI.Section({ id: "s-more", title: "More", body: '<div class="btn-stack">' + UI.SecondaryButton({ label: "Release notes and source code", icon: "guide", act: "open-releases", block: true }) +
        UI.SecondaryButton({ label: "Design system", icon: "eye", href: "#/settings/gallery", block: true }) + "</div>" });
    // Settings are grouped into pages: the index lists them; each page shows its own sections.
    var page = SETTINGS_PAGES.filter(function (x) { return x.id === route.kind; })[0];
    if (!page) {
      var idx = '<ul class="card-list settings-index">' + SETTINGS_PAGES.map(function (x) {
        return '<li class="score-card"><a class="open" href="#/settings/' + x.id + '" data-nav><span class="row-icon" aria-hidden="true">' + UI.icon(x.icon) + '</span><span class="text"><span class="title">' + esc(x.title) +
          '</span><span class="sub">' + esc(x.sub) + "</span></span>" + UI.icon("chevron", "chev") + "</a></li>"; }).join("") + "</ul>";
      paint(frame({ title: "Settings", tab: "", back: true, noSettings: true, body: idx }), { title: "Settings", focusMain: false });
      return;
    }
    var tpl = document.createElement("template"); tpl.innerHTML = all;
    var body = page.sections.map(function (id) { var el = tpl.content.getElementById(id); return el ? el.outerHTML : ""; }).join("");
    paint(frame({ title: page.title, tab: "", back: true, noSettings: true, body: body }), { title: page.title, focusMain: false });
  }
  /* ---------------- About: version, update check, contents ---------------- */
  var APP_VERSION = "0.51.0";   // fallback when the page runs outside the Android app; tools/consistency_check.py keeps it equal to the manifest
  var REPO = "jemishmayani/Insula-Neuro-Score", RELEASES_URL = "https://github.com/" + REPO + "/releases";
  var UPDATE = { state: "idle" };   // idle | checking | latest | available | error (memory only)
  function appVersion() { try { var v = window.Android && window.Android.appVersion && window.Android.appVersion(); if (v) return String(v); } catch (e) {} return APP_VERSION; }
  /* Compares dotted versions ("v0.27.0" vs "0.26.0"): >0 when a is newer. */
  function cmpVersion(a, b) {
    var pa = String(a).replace(/^v/i, "").split(/[.+-]/), pb = String(b).replace(/^v/i, "").split(/[.+-]/);
    for (var i = 0; i < 3; i++) { var x = parseInt(pa[i], 10) || 0, y = parseInt(pb[i], 10) || 0; if (x !== y) return x - y; }
    return 0;
  }
  function shareMessage() {
    return "Have a look at Insula Neuro Score. It is an Android app for neurology, neurosurgery, neuroanaesthesia and neurocritical care, with bedside scores, protocols, drug doses, " +
      "consent forms in English, Hindi, Marathi and Gujarati, and exam notes. It works offline and is free.\n\nDownload: " + RELEASES_URL + "/latest";
  }
  function aboutCard() {
    return '<div class="about-app"><img class="about-mark" src="img/mark.svg" alt="" width="56" height="56"><div class="about-id"><b>Insula Neuro Score</b>' +
      '<span>Insula Neurosciences</span><span class="about-ver">Version ' + esc(appVersion()) + "</span></div></div>";
  }
  function updateMessage() {
    var u = UPDATE;
    if (u.state === "checking") return '<p class="update-msg" role="status">Checking for updates…</p>';
    if (u.state === "latest") return '<p class="update-msg is-ok" role="status">' + UI.icon("success") + "<span>You have the latest version (" + esc(appVersion()) + ").</span></p>";
    if (u.state === "available") return '<p class="update-msg is-new" role="status">' + UI.icon("info") + "<span>Version " + esc(u.version) + " is available" + (u.date ? ", released " + esc(u.date) : "") +
      ". You have " + esc(appVersion()) + ".</span></p>" + '<div class="btn-stack">' + UI.PrimaryButton({ label: "Download version " + u.version, icon: "down", act: "open-update", data: { url: u.apk || u.page }, block: true }) +
      UI.SecondaryButton({ label: "What's new", icon: "guide", act: "open-update", data: { url: u.page }, block: true }) + "</div>" +
      '<p class="lede">The download is an APK file. Open it to install the update over the current app; your settings stay.</p>';
    if (u.state === "error") return '<p class="update-msg is-error" role="status">' + UI.icon("warning") + "<span>" + esc(u.message) + "</span></p>";
    return '<p class="update-msg">Checks the app\'s public release page for a newer version. Needs an internet connection.</p>';
  }
  function updatesBody() {
    return '<div class="update-box" id="update-box">' + updateMessage() + "</div>" + (UPDATE.state === "available" ? "" : '<div style="margin-top:var(--space-3)">' +
      UI.SecondaryButton({ label: UPDATE.state === "checking" ? "Checking…" : "Check for updates", icon: "reset", act: "check-update", block: true, disabled: UPDATE.state === "checking" }) + "</div>");
  }
  function paintUpdates() {
    var sec = document.getElementById("s-updates"); if (!sec) return;
    var head = sec.querySelector(".section-head"); sec.innerHTML = ""; if (head) sec.appendChild(head);
    var tpl = document.createElement("template"); tpl.innerHTML = updatesBody(); sec.appendChild(tpl.content);
  }
  /* The release page's latest-release JSON, read by the Android app (the page itself has no network access)
     or by fetch in a browser. Calls done(status, text). */
  function fetchLatest(done) {
    var url = "https://api.github.com/repos/" + REPO + "/releases/latest", finished = false;
    var once = function (code, text) { if (finished) return; finished = true; window.__insUpdate = null; done(code, text); };
    setTimeout(function () { once(0, ""); }, 20000);
    if (window.Android && window.Android.checkUpdate) { window.__insUpdate = function (text, code) { once(code, text); }; try { window.Android.checkUpdate(url); } catch (e) { once(0, ""); } return; }
    if (!window.fetch) return once(0, "");
    fetch(url, { headers: { Accept: "application/vnd.github+json" } }).then(function (r) { return r.text().then(function (t) { once(r.status, t); }); }).catch(function () { once(0, ""); });
  }
  function checkUpdate() {
    if (UPDATE.state === "checking") return;
    UPDATE = { state: "checking" }; paintUpdates();
    fetchLatest(function (code, text) {
      var rel = null; try { rel = JSON.parse(text); } catch (e) {}
      if (code === 200 && rel && rel.tag_name) {
        var v = String(rel.tag_name).replace(/^v/i, ""), apk = (rel.assets || []).filter(function (a) { return /\.apk$/i.test(a.name || ""); })[0];
        var page = /^https:\/\/github\.com\//.test(rel.html_url || "") ? rel.html_url : RELEASES_URL;
        var date = rel.published_at ? new Date(rel.published_at) : null;
        UPDATE = cmpVersion(v, appVersion()) > 0
          ? { state: "available", version: v, page: page, apk: apk && /^https:\/\/github\.com\//.test(apk.browser_download_url || "") ? apk.browser_download_url : null,
              date: date && !isNaN(date) ? date.toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric" }) : "" }
          : { state: "latest" };
      } else if (code === 0) UPDATE = { state: "error", message: "Could not reach the release page. Check your internet connection and try again." };
      else if (code === 403 || code === 429) UPDATE = { state: "error", message: "Too many checks from this network just now. Try again in a while." };
      else UPDATE = { state: "error", message: "Could not read the latest version (error " + code + "). Try again later." };
      paintUpdates();
      announce(UPDATE.state === "available" ? "Version " + UPDATE.version + " is available" : UPDATE.state === "latest" ? "You have the latest version" : "Update check failed");
      var b = document.querySelector('#s-updates [data-act="check-update"], #s-updates [data-act="open-update"]'); if (b) b.focus({ preventScroll: true });
    });
  }
  function openExternal(url) {
    if (!/^https:\/\//.test(url || "")) return;
    try { if (window.Android && window.Android.openUrl) { window.Android.openUrl(url); return; } } catch (e) {}
    window.open(url, "_blank", "noopener");
  }
  function contentsBody() {
    var C = window.Consent && window.Consent.data(), D = window.Drugs && window.Drugs.data(), rows = [];
    if (!C || !D) {
      Promise.all([window.Consent.load(loadJSON), window.Drugs.load(loadJSON)]).then(function () {
        var sec = document.getElementById("s-contents"); if (route.tab === "settings" && route.kind === "about" && sec) { var tpl = document.createElement("template"); tpl.innerHTML = UI.Section({ id: "s-contents", title: "What is inside", body: contentsBody() }); sec.replaceWith(tpl.content); }
      }).catch(function () {});
    }
    var n = CATALOG ? CATALOG.scores.length : 0;
    rows.push(["Scores and grades", n + " calculators and grading systems"]);
    if (C) rows.push(["Consent guide", C.procedures.length + " procedures in " + C.languages.length + " languages, with refusal of treatment / LAMA"]);
    if (D) {
      var calcs = window.Drugs.toolCount ? window.Drugs.toolCount() : 0;
      rows.push(["Drug protocols", D.topics.length + " protocols" + (calcs ? " and " + calcs + " calculators" : "")]);
      rows.push(["Drug monographs", D.drugs.length + " drugs in " + D.families.length + " groups"]);
      rows.push(["Library and tools", "Examination, trials, comparisons, laboratory, instruments and leaflets, with infusions, document templates and timers"]);
    }
    return '<ul class="settings-list about-contents">' + rows.map(function (r) { return '<li class="reorder-row"><span class="text"><span class="label">' + esc(r[0]) + '</span><span class="desc">' + esc(r[1]) + "</span></span></li>"; }).join("") + "</ul>" +
      (C && D ? "" : '<p class="lede">Counting the consent guide and drugs…</p>') +
      '<p class="lede">Every item is checked against its cited sources and is pending independent clinician and pharmacist review.</p>';
  }
  function namesList(key, defKey, noun, st) {
    var list = st[key], inputId = "add-" + key;
    var rows = list.length ? '<ul class="settings-list">' + list.map(function (n) {
      var isDef = st[defKey] === n, hdr = noun === "Hospital" ? st.hospitalHeaders[n] : null;
      var header = noun !== "Hospital" ? "" : '<div class="hdr-row">' + (hdr ? '<img class="hdr-thumb" src="' + hdr + '" alt="Header for ' + esc(n) + '">' : '<span class="hdr-none">No header image: the printed sheet starts with the details box.</span>') +
        '<div class="btn-row"><label class="btn btn-secondary hdr-upload">' + UI.icon("plus") + "<span>" + (hdr ? "Replace header" : "Upload header") + '</span><input type="file" accept="image/png,image/jpeg,image/webp" class="vh" data-header="' + esc(n) + '"></label>' +
        (hdr ? UI.SecondaryButton({ label: "Remove header", icon: "close", act: "header-remove", data: { name: n } }) : "") + "</div></div>";
      return '<li class="names-item"><div class="reorder-row"><span class="text"><span class="label">' + (noun === "Doctor" ? "Dr. " : "") + esc(n) + "</span>" + (isDef ? '<span class="desc">Default: filled in on new forms</span>' : "") + "</span>" +
        UI.IconButton({ icon: "star", label: (isDef ? "Default " : "Make default ") + noun.toLowerCase() + ": " + n, act: "names-default", pressed: isDef, data: { key: key, def: defKey, name: n } }) +
        UI.IconButton({ icon: "close", label: "Remove " + n, act: "names-remove", data: { key: key, def: defKey, name: n } }) + "</div>" + header + "</li>"; }).join("") + "</ul>"
      : UI.EmptyState({ compact: true, icon: noun === "Doctor" ? "consent" : "home", title: "No " + noun.toLowerCase() + "s saved", message: "Add one below to pick it from a list on the forms." });
    return '<h3 class="sub-h">' + noun + "s</h3>" + rows + '<div class="names-add"><label class="vh" for="' + inputId + '">' + noun + " name</label>" +
      (noun === "Doctor" ? '<span class="cs-pre" aria-hidden="true">Dr.</span>' : "") + '<input type="text" id="' + inputId + '" autocomplete="off" maxlength="120" placeholder="' + (noun === "Doctor" ? "Doctor's name" : "Hospital name") + '">' +
      UI.SecondaryButton({ label: "Add", icon: "plus", act: "names-add", data: { key: key, def: defKey, input: inputId } }) + "</div>";
  }
  function consentLangsBody(st) {
    var C = window.Consent, data = C.data();
    if (!data) {
      C.load(loadJSON).then(function () { if (route.tab === "settings" && route.kind === "consent") { var y = window.scrollY; settingsScreen(); window.scrollTo(0, y); } }).catch(function () {});
      return UI.LoadingState({ message: "Loading languages…" });
    }
    var off = st.consentLangsOff, onCount = data.languages.filter(function (l) { return off.indexOf(l.code) < 0; }).length;
    return '<p class="lede">Languages that are off are hidden from the consent language toggle. At least one stays on. Languages added in future updates appear here.</p>' +
      '<ul class="settings-list">' + data.languages.map(function (l) {
        var on = off.indexOf(l.code) < 0;
        return "<li>" + UI.Toggle({ id: "cl-" + l.code, label: l.native, description: l.name + (on && onCount === 1 ? " · always on while it is the only one" : ""), checked: on, act: "toggle-consent-lang", data: { code: l.code } }) + "</li>";
      }).join("") + "</ul>";
  }
  /** The list to choose favourites from, for one kind of page, with a filter box. */
  function refPicker(k) {
    var c = k[0].slice(4), M = window[REF_KIND[c][0]], d = M.data(), st = Store.get(), groups = [], body, D = window.Drugs;
    if (!d) { M.load(loadJSON).then(function () { if (route.kind === "pick" && route.id === k[0]) refPicker(k); }).catch(function () {}); body = UI.LoadingState({ message: "Loading…" }); }
    else {
      var by = function (list, name, text) { var at = {}; list.forEach(function (x) { var g = name(x); if (!at[g]) groups.push(at[g] = { t: g, l: [] }); at[g].l.push([x.id, text(x)]); }); };
      var nm = function (x) { return x.name; }, ti = function (x) { return x.title; }, sp = function (x) { return (d.specById[x.specialty] || {}).name || ""; };
      if (c === "t") d.clusters.forEach(function (g) { groups.push({ t: g.title, l: g.topics.map(function (id) { return [id, D.topicShort(d.byId[id])]; }) }); });
      else if (c === "d") by(Object.keys(d.drugById).map(function (id) { return d.drugById[id]; }).sort(function (a, b) { return a.name.localeCompare(b.name); }), function (x) { return x.name.charAt(0).toUpperCase(); }, nm);
      else if (c === "i") by(d.drugs, function (x) { return x.group; }, nm);
      else if (c === "c") by(d.procedures, sp, nm);
      else if (c === "w") by(d.templates, function (x) { return x.section; }, ti);
      else by(d.topics, sp, ti);
      body = UI.SearchBar({ id: "fav-filter", placeholder: "Filter " + k[1].toLowerCase(), label: "Filter " + k[1].toLowerCase() }) + '<p class="field-help" id="fav-none" role="status" hidden>Nothing matches.</p>' + groups.map(function (g, i) {
        return UI.Section({ id: "pk-" + i, title: g.t, body: '<ul class="settings-list">' + g.l.map(function (x) { var id = c + ":" + x[0];
          return "<li>" + UI.Toggle({ id: "p-" + i + "-" + x[0], label: x[1], checked: st.favoriteRefs.indexOf(id) >= 0, act: "pick", data: { key: "favoriteRefs", id: id } }) + "</li>"; }).join("") + "</ul>" }); }).join("");
    }
    paint(frame({ title: k[1], tab: "", back: true, noSettings: true, body: '<p class="lede">Selected items appear in Favourites.</p>' + body }), { title: k[1], focusMain: false });
    var f = document.getElementById("fav-filter");
    if (f) f.addEventListener("input", function () {
      var q = f.value.trim().toLowerCase(), any = false, cl = document.querySelector(".searchbar .clear"); if (cl) cl.hidden = !q;
      document.querySelectorAll('main [id^="pk-"]').forEach(function (sec) { if (!sec.querySelector("li")) return; var n = 0; sec.querySelectorAll("li").forEach(function (li) { li.hidden = !!q && li.textContent.toLowerCase().indexOf(q) < 0; li.classList.toggle("is-first", !li.hidden && !n); if (!li.hidden) n++; }); sec.hidden = !n; if (n) any = true; });
      document.getElementById("fav-none").hidden = any;
    });
  }
  function pickerScreen(key) {
    var st = Store.get(), titles = { favorites: "Favourite scores", favoriteGuides: "Favourite guides", priorityScores: "Priority scores", priorityGroups: "Priority groups", urgent: "Urgent protocols" }, refKey = /^ref-[a-z]$/.test(key) && FAV_KINDS.filter(function (k) { return k[0] === key; })[0];
    if (refKey) return refPicker(refKey);
    if (!titles[key]) return notFound("Unknown list.");
    var body, D = window.Drugs;
    if (key === "urgent") {
      if (!D.data()) {
        D.load(loadJSON).then(function () { if (route.kind === "pick" && route.id === "urgent") pickerScreen("urgent"); }).catch(function () {});
        body = UI.LoadingState({ message: "Loading protocols…" });
      } else body = D.data().clusters.map(function (c) {
        return UI.Section({ id: "pk-" + c.id, title: c.title, body: '<ul class="settings-list">' + c.topics.map(function (id) { var t = D.data().byId[id];
          return "<li>" + UI.Toggle({ id: "p-" + id, label: D.topicShort(t), checked: st.urgent.some(function (u) { return u.id === id; }), act: "pick-urgent", data: { id: id, glyph: c.glyph } }) + "</li>"; }).join("") + "</ul>" });
      }).join("");
    } else if (key === "priorityGroups") {
      body = '<ul class="settings-list">' + orderedCategories(true).map(function (c) {
        return "<li>" + UI.Toggle({ id: "p-" + c.id, label: c.name, description: scoresIn(c.id).length + " items", checked: st.priorityGroups.indexOf(c.id) >= 0, act: "pick", data: { key: key, id: c.id } }) + "</li>"; }).join("") + "</ul>";
    } else {
      var shown = {};   // a score listed in two groups has a switch in each: each needs its own id, and they move together
      body = orderedCategories(true).map(function (c) {
        return UI.Section({ id: "pk-" + c.id, title: c.name, body: '<ul class="settings-list">' + scoresIn(c.id).map(function (s) {
          var again = shown[s.id]; shown[s.id] = 1;
          return "<li>" + UI.Toggle({ id: "p-" + s.id + (again ? "-in-" + c.id : ""), label: s.abbreviation, description: sub(s), checked: st[key].indexOf(s.id) >= 0, act: "pick", data: { key: key, id: s.id } }) + "</li>"; }).join("") + "</ul>" });
      }).join("");
    }
    paint(frame({ title: titles[key], tab: "", back: true, noSettings: true, body: '<p class="lede">' + (/^favorite/.test(key) ? "Selected items appear in Favourites. " : "Selected items appear on Home. ") + (key === "urgent" ? "Up to " + Store.URGENT_MAX + ". Tap Edit on Home to change their order." : "Reorder them in Settings.") + "</p>" + body }), { title: titles[key], focusMain: false });
  }
  function galleryScreen() {
    var tones = ["normal", "low", "mild", "moderate", "high", "critical", "info", "incomplete"];
    var g = function (t, h) { return '<div class="gallery-item"><h3>' + esc(t) + "</h3>" + h + "</div>"; };
    var demo = CATALOG.scores[0];
    var body = '<p class="lede">Every screen is built from these components. Colours come only from semantic tokens.</p>' +
      g("Semantic colours", '<div class="gallery-swatches">' + ["success", "warning", "concern", "error", "info", "neutral", "primary"].map(function (t) {
        return '<div class="swatch tone-' + t + '"><i></i><span>' + esc(t === "concern" ? "high concern" : t) + "</span></div>"; }).join("") + "</div>") +
      g("StatusBadge", '<div class="chip-row">' + tones.map(function (t) { return UI.StatusBadge({ tone: t }); }).join("") + "</div>") +
      g("ResultCard", '<div class="detail-grid">' + [["normal", "15", "No impairment measured"], ["moderate", "10", "Moderate range"], ["high", "7", "High concern example"], ["critical", "3", "Very high concern example"], ["info", "Grade II", "Classification result"], ["incomplete", "–", "Complete all inputs"]].map(function (x) {
        return UI.ResultCard({ tone: x[0], value: x[1], meta: "Example only", summary: x[2] }); }).join("") + "</div>") +
      g("SearchBar", UI.SearchBar({ id: "demo-search", placeholder: "Search scores" })) +
      g("ScoreCard", UI.CardList([UI.ScoreCard({ score: demo, href: "#/settings/gallery", badge: placeholderBadge(), favorite: true }), UI.ScoreCard({ score: CATALOG.scores[5], href: "#/settings/gallery", badge: placeholderBadge(), favorite: false })])) +
      g("CategoryCard", '<div class="category-grid">' + CATALOG.categories.slice(0, 2).map(function (c) { return UI.CategoryCard({ category: c, href: "#/settings/gallery", count: scoresIn(c.id).length }); }).join("") + "</div>") +
      g("SectionCard", UI.SectionCard({ number: 1, title: "What is this score?", body: "<p>Section content.</p>" })) +
      g("Buttons", '<div class="btn-row">' + UI.PrimaryButton({ label: "Primary action", icon: "calculate" }) + UI.SecondaryButton({ label: "Secondary action", icon: "guide" }) + UI.SecondaryButton({ label: "Disabled", disabled: true }) + "</div>") +
      g("Toggle and segmented control", '<ul class="settings-list"><li>' + UI.Toggle({ id: "demo-t", label: "Toggle", description: "Switch with label", checked: true }) + "</li></ul><div style=\"margin-top:var(--space-3)\">" + UI.Segmented({ label: "Demo", act: "noop", value: "a", options: [{ value: "a", label: "Option A" }, { value: "b", label: "Option B" }] }) + "</div>") +
      g("InfoBanner", UI.InfoBanner({ title: "Information", message: "Neutral contextual information." })) +
      g("WarningBanner", UI.WarningBanner({ title: "Warning", message: "Something needs attention before relying on this." })) +
      g("EmptyState", UI.EmptyState({ title: "Nothing here yet", message: "Explains what to do next.", action: UI.SecondaryButton({ label: "Take action", icon: "plus" }) })) +
      g("ErrorState", UI.ErrorState({ title: "Something went wrong", message: "Explains what happened and how to fix it.", action: UI.PrimaryButton({ label: "Try again", icon: "reset" }) })) +
      g("LoadingState", UI.LoadingState({ message: "Loading scores…", rows: 2 })) +
      g("Input controls (live engine, non-clinical demo)", UI.InfoBanner({ title: "Not a clinical score", message: "Exercises single choice, dropdown, yes/no, multiple choice, integer, decimal, number, clinical measurement and not-testable inputs." }) + '<div id="demo-host" style="margin-top:var(--space-3)"></div>');
    paint(frame({ title: "Design system", tab: "", back: true, noSettings: true, body: body, wide: true }), { title: "Design system", focusMain: false });
    loadJSON("content/dev/demo-inputs.json").then(function (sc) {
      var host = document.getElementById("demo-host"); if (!host) return;
      window.Calculator.mount(host, sc, SESSION_ANSWERS.__demo || (SESSION_ANSWERS.__demo = {}), { links: function () { return null; }, toast: toast, noBar: true }); document.body.classList.add("has-result-bar");
    }).catch(function (e) { var host = document.getElementById("demo-host"); if (host) host.innerHTML = UI.ErrorState({ title: "Demo could not be loaded", message: e.message }); });
  }

  /* ---------------- events ---------------- */
  /* Touch ripple, drawn over the pressed row or button in its own layer, so the pressed element is never changed.
     It waits a moment, and a scroll cancels it. */
  var RIPPLE = ".score-card .open, .category-card, .urgent-card, .home-tile, .btn, .chip, .chip-link, .rank-row, details.acc > summary, .bottomnav a, .icon-button, .segmented > *, label.choice", rippleT = 0;
  function rippleStop() { clearTimeout(rippleT); }
  document.addEventListener("pointerdown", function (ev) {
    var t = ev.target.closest && ev.target.closest(RIPPLE); rippleStop();
    if (!t || t.disabled || (reduceMotion && reduceMotion.matches)) return;
    var x = ev.clientX, y = ev.clientY;
    rippleT = setTimeout(function () {
      var row = t.classList.contains("open") && t.closest(".score-card") || t, r = row.getBoundingClientRect(), h = document.createElement("div"), d = 2 * Math.hypot(Math.max(x - r.left, r.right - x), Math.max(y - r.top, r.bottom - y));
      h.className = "ripple"; h.setAttribute("aria-hidden", "true");
      h.style.cssText = "left:" + r.left + "px;top:" + r.top + "px;width:" + r.width + "px;height:" + r.height + "px;border-radius:" + getComputedStyle(row).borderRadius;
      var i = document.createElement("i"); i.style.cssText = "width:" + d + "px;height:" + d + "px;left:" + (x - r.left - d / 2) + "px;top:" + (y - r.top - d / 2) + "px"; h.appendChild(i);
      document.body.appendChild(h); setTimeout(function () { h.remove(); }, 420);
    }, 50);
  }, { passive: true });
  ["pointercancel", "scroll"].forEach(function (n) { window.addEventListener(n, rippleStop, { passive: true, capture: true }); });
  /* Home tiles: the section grows out of the tapped tile (zoom), then the route changes. Reduced motion: no zoom. */
  var reduceMotion = window.matchMedia ? window.matchMedia("(prefers-reduced-motion: reduce)") : null;
  document.addEventListener("click", function (ev) {
    var t = ev.target.closest && ev.target.closest("a[data-zoom]");
    if (!t || ev.defaultPrevented || (reduceMotion && reduceMotion.matches)) return;
    ev.preventDefault(); ev.stopPropagation();
    var rc = t.getBoundingClientRect(), v = document.createElement("div");
    v.className = "zoom-veil"; v.setAttribute("aria-hidden", "true");
    v.style.left = rc.left + "px"; v.style.top = rc.top + "px"; v.style.width = rc.width + "px"; v.style.height = rc.height + "px";
    document.body.appendChild(v); void v.offsetWidth; v.classList.add("is-open");
    var href = t.getAttribute("href"), done = false;
    var go = function () {
      if (done) return; done = true; navigate(href);
      requestAnimationFrame(function () { v.classList.add("is-done"); setTimeout(function () { v.remove(); }, 260); });
    };
    v.addEventListener("transitionend", function (e) { if (e.propertyName === "height") go(); });
    setTimeout(go, 420);
  }, true);
  document.addEventListener("click", function (ev) {
    var a = ev.target.closest("a");
    if (a && a.hasAttribute("data-jump")) {
      ev.preventDefault(); var t = document.getElementById(a.getAttribute("data-jump"));
      if (t) { if (a.closest(".jumpbar")) { jumpHeld = t.id; markSection(); } UI.reveal(t); t.scrollIntoView({ block: "start" }); var h = t.querySelector("summary") || t.querySelector("h3"); if (h) { if (h.tagName !== "SUMMARY") h.setAttribute("tabindex", "-1"); h.focus({ preventScroll: true }); } }
      return;
    }
    if (a && a.hasAttribute("data-replace")) { tabTap = true; ev.preventDefault(); replaceTo(a.getAttribute("href")); return; }
    if (a && a.hasAttribute("data-nav")) {
      ev.preventDefault();
      var href = a.getAttribute("href");
      if (a.hasAttribute("data-tab")) { haptic(); tabTap = true; depth = 0; if (href !== location.hash) replaceTo(href); else window.scrollTo(0, 0); return; }
      navigate(href); return;
    }
    var b = ev.target.closest("button[data-act]"); if (!b || b.disabled) return;
    var act = b.getAttribute("data-act"), d = b.dataset;
    switch (act) {
      case "back": if (!window.handleBack()) replaceTo(startHash()); break;
      case "search-dock": {
        var sInp = document.getElementById(d.for); if (!sInp) break;
        var smooth = !(reduceMotion && reduceMotion.matches);
        window.scrollTo({ top: 0, behavior: smooth ? "smooth" : "auto" });
        setTimeout(function () { sInp.focus({ preventScroll: true }); }, smooth ? 380 : 0); break;
      }
      case "clear-search": var inp = document.getElementById(d.for); inp.value = ""; if (d.for === "fav-filter") { inp.dispatchEvent(new Event("input")); inp.focus(); break; } if (d.for === "consent-search") window.Consent.renderSearch(""); else if (d.for === "drug-search") window.Drugs.renderSearch(""); else if (d.for === "exam-search" || d.for === "library-search") (d.for === "exam-search" ? window.Exam : window.Library).renderSearch("", route.kind === "s" ? route.id : null); else renderSearch(""); inp.focus(); break;
      case "search-filter": {
        SEARCH_UI.filter = d.value; var sq = document.getElementById("search"); renderSearch(sq ? sq.value : "");
        var fc = document.querySelector('[data-act="search-filter"][data-value="' + d.value + '"]'); if (fc) fc.focus({ preventScroll: true });
        break;
      }
      case "search-spec": {
        SEARCH_UI.spec = d.value; SEARCH_UI.filter = "all"; var sq3 = document.getElementById("search"); renderSearch(sq3 ? sq3.value : "");
        var fs = document.querySelector('[data-act="search-spec"][data-value="' + d.value + '"]'); if (fs) fs.focus({ preventScroll: true });
        break;
      }
      case "search-more": {
        SEARCH_UI.more[d.kind] = true; var mq2 = document.getElementById("search"); renderSearch(mq2 ? mq2.value : "");
        var sec = SEARCH_KINDS.filter(function (k) { return k.id === d.kind; })[0], nxt = sec && document.querySelectorAll("#" + sec.sec + " .card-list > li a.open")[SEARCH_CAP];
        if (nxt) nxt.focus({ preventScroll: true });
        break;
      }
      case "toggle-favorite": {
        var key = d.key || "favorites", on = Store.get()[key].indexOf(d.id) < 0, noun = key === "favoriteGuides" ? "favourite guides" : key === "favoriteRefs" ? "favourites" : "favourite scores";
        Store.toggleIn(key, d.id); haptic();
        document.querySelectorAll('[data-act="toggle-favorite"][data-id="' + d.id + '"][data-key="' + key + '"]').forEach(function (el) {
          var sc = score(d.id); el.setAttribute("aria-pressed", String(on));
          el.setAttribute("aria-label", (on ? "Remove " : "Add ") + (el.closest(".appbar") || !sc ? "" : sc.abbreviation + " ") + (on ? "from " : "to ") + noun);
        });
        toast(on ? "Added to " + noun : "Removed from " + noun); break;
      }
      case "toggle-priority": {
        var on2 = Store.get().priorityScores.indexOf(d.id) < 0; Store.toggleIn("priorityScores", d.id);
        b.querySelector("span").textContent = on2 ? "On Home (priority)" : "Add to Home priority";
        toast(on2 ? "Added to Home priority" : "Removed from Home priority"); break;
      }
      case "set-pref": Store.update(function (s) { s[d.key] = d.value; return s; }); applyTheme(); refocusAfterRender(function () { settingsScreen(); }, '[data-act="set-pref"][data-key="' + d.key + '"][data-value="' + d.value + '"]'); announce("Saved"); break;
      case "move": {
        var key = d.key, i = Number(d.index), delta = Number(d.delta), sel;
        if (key === "groupOrder") Store.update(function (s) { var order = orderedCategories(true).map(function (c) { return c.id; }); var j = i + delta; var t = order[i]; order[i] = order[j]; order[j] = t; s.groupOrder = order; return s; });
        else if (key.slice(0, 4) === "ref-") Store.update(function (s) { var l = favsOf(s, key), a = s.favoriteRefs.indexOf(l[i]), b = s.favoriteRefs.indexOf(l[i + delta]); s.favoriteRefs[a] = l[i + delta]; s.favoriteRefs[b] = l[i]; return s; });
        else Store.move(key, i, delta);
        lastMoved = { key: key, index: i + delta };
        sel = '[data-act="move"][data-key="' + key + '"][data-index="' + (i + delta) + '"][data-delta="' + delta + '"]';
        refocusAfterRender(settingsScreen, sel, '[data-act="move"][data-key="' + key + '"][data-index="' + (i + delta) + '"][data-delta="' + (-delta) + '"]');
        announce("Moved to position " + (i + delta + 1)); break;
      }
      case "remove": { var isRef = d.key.slice(0, 4) === "ref-"; Store.removeFrom(isRef ? "favoriteRefs" : d.key, d.id); refocusAfterRender(settingsScreen, "#" + (isRef || /^favorite/.test(d.key) ? favSec(d.key) : d.key === "priorityScores" ? "s-priority" : "s-pgroups") + "-h", "#s-favadd-h"); } toast("Removed"); break;
      case "clear-recent": {
        var keys = d.key === "all" ? ["recentCalc", "recentGuide", "recentConsent", "recentRefs"] : [d.key], snap = Store.snapshot(keys);
        Store.update(function (x) { keys.forEach(function (k) { x[k] = []; }); return x; });
        var redraw = function () { if (route.tab === "home") homeScreen(); else if (route.tab === "recents") recentsScreen(); else if (route.tab === "settings" && route.kind === "data") refocusAfterRender(settingsScreen, "#s-history-h"); };
        redraw();
        toast(d.key === "all" ? "History cleared" : d.key === "recentCalc" ? "Recent calculators cleared" : d.key === "recentConsent" ? "Recent consents cleared" : d.key === "recentRefs" ? "Recently opened pages cleared" : "Recent guides cleared", { label: "Undo", run: function () { Store.restore(snap); redraw(); announce("History restored"); } });
        break;
      }
      case "home-edit": homeEdit[d.key] = !homeEdit[d.key]; refocusAfterRender(homeScreen, '[data-act="home-edit"][data-key="' + d.key + '"]'); announce(homeEdit[d.key] ? "Editing " + HOME_SECTION_META[d.key].title : "Done"); break;
      case "home-move": {
        var i0 = Number(d.index), j0 = d.to !== undefined && d.to !== "" ? Number(d.to) : i0 + Number(d.delta);
        Store.update(function (x) { var arr = x[d.key]; if (j0 < 0 || j0 >= arr.length) return x; var t = arr[i0]; arr[i0] = arr[j0]; arr[j0] = t; return x; });
        var movedId = Store.get()[d.key][j0]; movedId = typeof movedId === "string" ? movedId : movedId && movedId.id;
        refocusAfterRender(homeScreen, '[data-act="home-move"][data-key="' + d.key + '"][data-index="' + j0 + '"][data-delta="' + d.delta + '"]', '[data-act="home-move"][data-key="' + d.key + '"][data-index="' + j0 + '"]');
        announce("Moved to position " + (j0 + 1)); break;
      }
      case "home-remove": {
        var snap2 = Store.snapshot([d.key]), label = d.key === "priorityGroups" ? category(d.id).name : d.key === "urgent" ? Store.get().urgent.filter(function (u) { return u.id === d.id; })[0].n : score(d.id).abbreviation;
        Store.removeFrom(d.key, d.id);
        if (!Store.get()[d.key].length && d.key !== "urgent") homeEdit[d.key] = false;
        refocusAfterRender(homeScreen, "#home-" + d.key + "-h");
        toast(label + " removed", { label: "Undo", run: function () { Store.restore(snap2); homeScreen(); } }); break;
      }
      case "urgent-reset": {
        var usnap = Store.snapshot(["urgent"]);
        Store.update(function (x) { x.urgent = Store.URGENT; return x; }); refocusAfterRender(homeScreen, "#home-urgent-h");
        toast("Original shortcuts restored", { label: "Undo", run: function () { Store.restore(usnap); homeScreen(); } }); break;
      }
      case "promote-group": {
        var onG = Store.get().priorityGroups.indexOf(d.id) < 0; Store.toggleIn("priorityGroups", d.id);
        b.querySelector("span").textContent = onG ? "On Home (priority)" : "Add group to Home";
        toast(onG ? category(d.id).name + " added to Home" : category(d.id).name + " removed from Home"); break;
      }
      case "hide-group": {
        var hiding = Store.get().hiddenGroups.indexOf(d.id) < 0, cname = category(d.id).name;
        Store.toggleIn("hiddenGroups", d.id); categoryScreen(route.tab, d.id);
        toast(hiding ? cname + " hidden from lists" : cname + " shown in lists", hiding ? { label: "Undo", run: function () { Store.toggleIn("hiddenGroups", d.id); categoryScreen(route.tab, d.id); } } : null); break;
      }
      case "consent-lang": {
        Store.update(function (x) { x.consentLang = d.value; return x; });
        var yy = window.scrollY; consentScreen(route); window.scrollTo(0, yy);   // the toggle's thumb slides on its own (ui.js)
        var nb = document.querySelector('[data-act="consent-lang"][data-value="' + d.value + '"]'); if (nb) nb.focus({ preventScroll: true });
        announce("Language: " + window.Consent.langOf(d.value).name); break;
      }
      case "check-update": checkUpdate(); break;
      case "open-update": openExternal(d.url); break;
      case "open-releases": openExternal(RELEASES_URL); break;
      case "timer-start": case "timer-hold": case "timer-again": case "timer-off":
        if (window.Timers.click(act, d) === false) { toast("Up to " + window.Timers.MAX + " timers can run. Remove one first."); announce("Not started. Remove a timer first."); break; }
        refocusAfterRender(function () { paint(frame({ title: "Timers", tab: "home", back: true, body: window.Timers.body() }), { title: "Timers" }); }, act === "timer-start" ? "#timers-on-h" : '[data-act="' + act + '"][data-id="' + d.id + '"]'); if (act === "timer-start") window.scrollTo(0, 0); break;
      case "clear-notes": {
        var nsnap = Store.snapshot(["pageNotes"]);
        Store.update(function (x) { x.pageNotes = {}; return x; }); refocusAfterRender(settingsScreen, "#s-notes-h");
        toast("My notes deleted", { label: "Undo", run: function () { Store.restore(nsnap); settingsScreen(); } }); break;
      }
      case "share-app": UI.shareText(shareMessage(), function (ok) { toast(ok ? "Message copied" : "Could not share or copy the message"); }); break;
      case "calc-fresh": { var rs = document.querySelector('#score-host [data-act="calc-reset"]'), sn = document.getElementById("stale-note"); if (sn) sn.remove(); if (rs) rs.click(); break; }
      case "consent-clear": {
        var undoC = window.Consent.clearForm(d.id); announce("Cleared");
        toast("Form cleared", { label: "Undo", run: function () { undoC(); announce("Restored"); } }); break;
      }
      case "consent-copy": {
        var cp2 = window.Consent.data().byId[d.id], txt = window.Consent.paperText(cp2, window.Consent.currentLang(Store), d.kind || "consent");
        UI.copyText(txt, function (ok) { toast(ok ? (d.kind === "refusal" ? "Refusal text copied" : "Consent text copied") : "Copy failed"); });
        break;
      }
      case "case-copy": case "case-share": {
        var ct = caseText();
        var said = function (ok) { toast(ok ? "Case note copied" : "Copy failed"); };
        if (act === "case-share") UI.shareText(ct, said); else UI.copyText(ct, said);
        break;
      }
      case "case-remove": CASE.splice(Number(d.index), 1); refocusAfterRender(notesScreen, "#case-scores-h", "#main"); announce("Removed"); break;
      case "case-clear": {
        var keep = CASE.slice(), keepFree = CASE_FREE; CASE = []; CASE_FREE = ""; notesScreen();
        toast("Case notes cleared", { label: "Undo", run: function () { CASE = keep; CASE_FREE = keepFree; notesScreen(); } }); break;
      }
      case "names-add": {
        var inpN = document.getElementById(d.input), nm = inpN ? (d.key === "savedDoctors" ? window.Consent.cleanDoctor(inpN.value) : inpN.value.trim()).slice(0, 120) : "";
        if (!nm) { if (inpN) inpN.focus(); break; }
        Store.update(function (x) { if (x[d.key].indexOf(nm) < 0) x[d.key].push(nm); if (!x[d.def]) x[d.def] = nm; return x; });
        refocusAfterRender(settingsScreen, "#" + d.input); toast("Saved"); break;
      }
      case "header-remove": Store.update(function (x) { delete x.hospitalHeaders[d.name]; return x; }); refocusAfterRender(settingsScreen, "#s-consent-names-h"); toast("Header removed"); break;
      case "names-remove": Store.update(function (x) { x[d.key] = x[d.key].filter(function (n) { return n !== d.name; }); if (x[d.def] === d.name) x[d.def] = x[d.key][0] || ""; if (d.key === "savedHospitals") delete x.hospitalHeaders[d.name]; return x; });
        refocusAfterRender(settingsScreen, "#s-consent-names-h"); toast("Removed"); break;
      case "names-default": Store.update(function (x) { x[d.def] = d.name; return x; });
        refocusAfterRender(settingsScreen, '[data-act="names-default"][data-name="' + d.name.replace(/"/g, '\\"') + '"]'); announce(d.name + " is the default"); break;
      case "export-settings": exportSettings(); break;
      case "import-settings": { var fi = document.getElementById("import-file"); if (fi) { fi.value = ""; fi.click(); } break; }
      case "reset-all":
        if (window.confirm("Reset everything to defaults? This also deletes favourites, my notes and your own document templates.")) { Store.reset(); applyTheme(); window.Timers.start(); settingsScreen(); toast("Settings reset"); }   // Timers.start also clears the vibrations already set on the phone
        break;
    }
  });
  function refocusAfterRender(fn, selector, fallback) {
    var y = window.scrollY; fn(); window.scrollTo(0, y);
    var el = document.querySelector(selector); if (!el || el.disabled) el = fallback ? document.querySelector(fallback) : null;
    if (el) { if (el.tagName === "H2") el.setAttribute("tabindex", "-1"); el.focus({ preventScroll: true }); }
  }
  /* Hospital letterhead: the chosen image opens in a cropper (drag the box, drag a corner to resize); the cropped
     part is scaled to at most 1800 px wide and kept as a JPEG in the app's own storage. */
  function cropHeader(src, done) {
    var img = new Image();
    img.onload = function () {
      var W = img.naturalWidth, H = img.naturalHeight;
      // start with the whole width and a letterhead-shaped band from the top (at most the whole image)
      var box = { x: 0, y: 0, w: 1, h: Math.min(1, (W / 4) / H) };
      var m = document.createElement("div"); m.className = "crop-modal"; m.setAttribute("role", "dialog"); m.setAttribute("aria-modal", "true"); m.setAttribute("aria-labelledby", "crop-h");
      m.innerHTML = '<div class="crop-card"><h2 id="crop-h">Crop the header</h2><p>Drag the box over the letterhead. Drag a corner to resize it.</p>' +
        '<div class="crop-stage"><img alt="" src="' + src + '"><div class="crop-box"><span class="crop-h tl" data-h="tl"></span><span class="crop-h tr" data-h="tr"></span><span class="crop-h bl" data-h="bl"></span><span class="crop-h br" data-h="br"></span></div></div>' +
        '<div class="btn-row">' + UI.SecondaryButton({ label: "Cancel", act: "crop-cancel" }) + UI.SecondaryButton({ label: "Whole image", act: "crop-all" }) + UI.PrimaryButton({ label: "Save header", icon: "plus", act: "crop-save" }) + "</div></div>";
      document.body.appendChild(m);
      var stage = m.querySelector(".crop-stage"), el = m.querySelector(".crop-box");
      var draw = function () { el.style.left = box.x * 100 + "%"; el.style.top = box.y * 100 + "%"; el.style.width = box.w * 100 + "%"; el.style.height = box.h * 100 + "%"; };
      draw();
      var drag = null, MIN = 0.06;
      stage.addEventListener("pointerdown", function (e) {
        if (!e.target.closest(".crop-box")) return;
        e.preventDefault(); stage.setPointerCapture(e.pointerId);
        var r = stage.getBoundingClientRect();
        drag = { h: e.target.getAttribute("data-h"), sx: e.clientX, sy: e.clientY, b: Object.assign({}, box), rw: r.width, rh: r.height };
      });
      stage.addEventListener("pointermove", function (e) {
        if (!drag) return;
        var dx = (e.clientX - drag.sx) / drag.rw, dy = (e.clientY - drag.sy) / drag.rh, b = drag.b, n = Object.assign({}, b);
        if (!drag.h) { n.x = Math.max(0, Math.min(1 - b.w, b.x + dx)); n.y = Math.max(0, Math.min(1 - b.h, b.y + dy)); }
        else {
          if (drag.h.indexOf("l") > 0) { n.x = Math.max(0, Math.min(b.x + b.w - MIN, b.x + dx)); n.w = b.x + b.w - n.x; }
          if (drag.h.indexOf("r") > 0) { n.w = Math.max(MIN, Math.min(1 - b.x, b.w + dx)); }
          if (drag.h[0] === "t") { n.y = Math.max(0, Math.min(b.y + b.h - MIN, b.y + dy)); n.h = b.y + b.h - n.y; }
          if (drag.h[0] === "b") { n.h = Math.max(MIN, Math.min(1 - b.y, b.h + dy)); }
        }
        box = n; draw();
      });
      var end = function () { drag = null; };
      stage.addEventListener("pointerup", end); stage.addEventListener("pointercancel", end);
      var close = function () { m.remove(); };
      m.addEventListener("click", function (e) {
        var b = e.target.closest("button[data-act]"); if (!b) return;
        e.stopPropagation();
        var act = b.getAttribute("data-act");
        if (act === "crop-cancel") return close();
        if (act === "crop-all") box = { x: 0, y: 0, w: 1, h: 1 };
        var sx = Math.round(box.x * W), sy = Math.round(box.y * H), sw = Math.max(1, Math.round(box.w * W)), sh = Math.max(1, Math.round(box.h * H));
        var w = Math.min(1800, sw), h = Math.round(sh * w / sw);
        var c = document.createElement("canvas"); c.width = w; c.height = h;
        var g = c.getContext("2d"); g.fillStyle = "white"; g.fillRect(0, 0, w, h); g.drawImage(img, sx, sy, sw, sh, 0, 0, w, h);
        var q = 0.9, url = c.toDataURL("image/jpeg", q);
        while (url.length > 900000 && q > 0.4) { q -= 0.12; url = c.toDataURL("image/jpeg", q); }
        close(); done(url);
      });
      m.addEventListener("keydown", function (e) { if (e.key === "Escape") close(); });
      var first = m.querySelector('[data-act="crop-save"]'); if (first) first.focus();
    };
    img.onerror = function () { toast("This image could not be read"); };
    img.src = src;
  }
  function readHeader(file, done) {
    if (!file || !/^image\//.test(file.type)) { toast("Choose an image file (PNG or JPEG)"); return; }
    var fr = new FileReader();
    fr.onload = function () { cropHeader(fr.result, done); };
    fr.readAsDataURL(file);
  }
  document.addEventListener("change", function (ev) {
    var t = ev.target;
    if (t.type === "file" && t.hasAttribute("data-header")) {
      var hname = t.getAttribute("data-header");
      readHeader(t.files && t.files[0], function (url) {
        if (!Store.tryUpdate(function (x) { x.hospitalHeaders[hname] = url; return x; })) {
          toast(Store.storageAvailable() ? "Not enough space to save this header. Crop it smaller or remove another header." : "The image is too large to save on this device");
          return;
        }
        refocusAfterRender(settingsScreen, "#s-consent-names-h"); toast("Header saved for " + hname);
      });
      return;
    }
    var act = t.getAttribute("data-act"); if (!act) return;
    if (act === "toggle-contrast") { Store.update(function (s) { s.highContrast = t.checked; return s; }); applyTheme(); }
    else if (act === "toggle-section") { Store.update(function (s) { s.homeSections.forEach(function (h) { if (h.id === t.dataset.id) h.visible = t.checked; }); return s; }); t.closest(".reorder-row").classList.toggle("is-hidden", !t.checked); }
    else if (act === "toggle-group-visible") { Store.update(function (s) { var id = t.dataset.id; s.hiddenGroups = s.hiddenGroups.filter(function (x) { return x !== id; }); if (!t.checked) s.hiddenGroups.push(id); return s; }); t.closest(".reorder-row").classList.toggle("is-hidden", !t.checked); }
    else if (act === "pick-urgent") {
      var uid = t.dataset.id, full = false;
      Store.update(function (x) {
        if (!t.checked) x.urgent = x.urgent.filter(function (u) { return u.id !== uid; });
        else if (x.urgent.length >= Store.URGENT_MAX) full = true;
        else { var base = Store.URGENT.filter(function (u) { return u.id === uid; })[0]; x.urgent.push(base || { id: uid, n: window.Drugs.topicShort(window.Drugs.data().byId[uid]), g: t.dataset.glyph || "guide" }); }
        return x;
      });
      if (full) { t.checked = false; toast("Up to " + Store.URGENT_MAX + " shortcuts fit. Turn one off first."); }
    }
    else if (act === "pick") {
      Store.update(function (x) { var a = x[t.dataset.key], i = a.indexOf(t.dataset.id); if (t.checked && i < 0) a.push(t.dataset.id); if (!t.checked && i >= 0) a.splice(i, 1); return x; });
      document.querySelectorAll('[data-act="pick"][data-id="' + t.dataset.id + '"]').forEach(function (o) { o.checked = t.checked; });
    }
    else if (act === "toggle-consent-lang") {
      var code = t.dataset.code, langs = window.Consent.data().languages, off = Store.get().consentLangsOff.slice();
      if (!t.checked && langs.filter(function (l) { return off.indexOf(l.code) < 0; }).length <= 1) { t.checked = true; toast("At least one language stays on"); return; }
      off = off.filter(function (c) { return c !== code; }); if (!t.checked) off.push(code);
      Store.update(function (x) { x.consentLangsOff = off; return x; });
      refocusAfterRender(settingsScreen, "#cl-" + code);
    }
    announce("Saved");
  });
  document.addEventListener("input", function (ev) {
    if (ev.target.id === "search") renderSearch(ev.target.value);
    else if (ev.target.id === "consent-search") window.Consent.renderSearch(ev.target.value);
    else if (ev.target.id === "drug-search") window.Drugs.renderSearch(ev.target.value);
    else if (ev.target.id === "exam-search" || ev.target.id === "library-search") (ev.target.id === "exam-search" ? window.Exam : window.Library).renderSearch(ev.target.value, route.kind === "s" ? route.id : null);
    else if (ev.target.id === "case-free") { CASE_FREE = ev.target.value; var ctx2 = document.getElementById("case-text"); if (ctx2) ctx2.textContent = caseText(); }
  });
  window.addEventListener("ins-config", function () { /* system font scale or orientation changed natively; layout is fluid */ });

  /* ---------------- boot ---------------- */
  applyTheme();
  root.innerHTML = '<div class="shell">' + UI.AppBar({ title: "Insula Neuro Score", brand: true }) + '<main class="content">' + UI.LoadingState({ message: "Loading scores…", rows: 4 }) + "</main></div>";
  function boot() {
    Promise.all([loadJSON("content/catalog.json"), loadJSON("content/related.json").catch(function () { return { clusters: [] }; })])
      .then(function (both) { RELATED = both[1].clusters || []; return both[0]; })
      .then(function (c) {
        if (!c || !Array.isArray(c.scores) || !Array.isArray(c.categories)) throw new Error("Catalogue format is invalid");
        CATALOG = c; IDX = buildIndex(c); setTimeout(syncShortcuts, 1500);
        Store.prune(c.scores.map(function (s) { return s.id; }), c.categories.map(function (x) { return x.id; }));
        if (!location.hash || location.hash === "#" || location.hash === "#/") location.replace(startHash());
        render();
        // Once the first screen is up and the phone is idle, read the drugs and protocols so those tabs open at once.
        var warm = function () { window.Drugs.load(loadJSON).catch(function () {}); };
        setTimeout(function () { if (window.requestIdleCallback) window.requestIdleCallback(warm, { timeout: 4000 }); else warm(); }, 1500);
      })
      .catch(function (e) {
        root.innerHTML = '<div class="shell">' + UI.AppBar({ title: "Insula Neuro Score", brand: true }) + '<main class="content">' +
          UI.ErrorState({ title: "Scores could not be loaded", message: "The bundled score catalogue could not be read (" + e.message + "). Reinstalling the app usually fixes this.", action: UI.PrimaryButton({ label: "Try again", icon: "reset", act: "retry" }) }) + "</main></div>";
      });
  }
  document.addEventListener("click", function (ev) { var b = ev.target.closest('[data-act="retry"]'); if (b) { root.innerHTML = '<div class="shell"><main class="content">' + UI.LoadingState({ message: "Loading scores…" }) + "</main></div>"; boot(); } });
  boot();
})();
