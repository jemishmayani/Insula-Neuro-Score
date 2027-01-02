/* =========================================================================
   Insula Neuro Score — Local persistence (schema v3)
   One versioned record in localStorage. Stores preferences, score ids and
   timestamps only — never calculator inputs or any patient data. (Hospital and doctor names and hospital
   letterhead images saved in Settings are preferences, not patient data. Personal notes on reference pages and the
   user's own document templates are the user's study text: both say on screen that patient details do not belong there.)
   ========================================================================= */
(function (global) {
  "use strict";
  var KEY = "ins.store.v3", V2_KEY = "ins.store.v2", LEGACY_KEY = "ins.prefs", VERSION = 3, RECENT_MAX = 10;
  /* Home order: search is fixed on top; these sections follow. v0.11: priority groups first, so the
     default quick groups (Quick Clinical Examination, Neurotrauma, Vascular) are the top level on Home. */
  /* v0.18: Home is the tiles plus these sections; favourites and recents have their own screens (Home tiles). */
  var HOME_SECTIONS = ["priorityGroups", "priorityScores"];
  var V2_DEFAULT_ORDER = ["priorityScores", "priorityGroups", "favorites", "recentCalc", "recentGuide"];

  /* Urgent shortcuts on Home: protocol id, short name and icon. The user can remove, add and reorder them. */
  var URGENT = [["status", "Status epilepticus", "seizure"], ["icp-tiers", "Raised ICP", "tbi"], ["ais-reperfusion", "Ischaemic stroke", "stroke"], ["ich-management", "Brain haemorrhage", "ich"],
    ["sah-management", "Subarachnoid haemorrhage", "sah"], ["tbi-initial", "Head injury", "skull"], ["sci-acute", "Spinal cord injury", "spine"], ["reversal", "Reverse anticoagulants", "flask"]]
    .map(function (u) { return { id: u[0], n: u[1], g: u[2] }; });
  var URGENT_MAX = 12, NOTE_MAX = 4000, NOTES_MAX = 300;
  function defaults() {
    return {
      v: VERSION,
      theme: "system", highContrast: false, units: "si",   // units: which system shows first in tables (si, cv)
       startup: "home",
      favorites: [],            // favourite scores (open calculator; guide also one tap away)
      favoriteGuides: [],       // favourite guides
      recentCalc: [],           // [{id, at}] completed calculations, newest first
      recentGuide: [],          // [{id, at}] opened guides, newest first
      favoriteRefs: [],         // favourite protocols and drugs ("t:status", "d:mannitol")
      recentRefs: [],           // [{id, at, n}] opened protocols and drugs, newest first; n is the page's name
      recentConsent: [],        // [{id, at}] opened consent procedures (procedure ids only), newest first
      priorityScores: [],       // user-selected scores promoted to Home
      priorityGroups: ["quick-exam", "neurotrauma", "vascular"],   // groups promoted to Home; defaults = catalog.defaultPriorityGroups
      hiddenGroups: [], groupOrder: [],
      homeSections: HOME_SECTIONS.map(function (id) { return { id: id, visible: true }; }),
      urgent: URGENT.map(function (u) { return { id: u.id, n: u.n, g: u.g }; }),
      pageNotes: {},            // personal notes on reference pages: { "t:status": {t: text, at, n: page name} }
      docTemplates: {},         // document templates the user has changed: { "admission": text }
      timerBuzz: true,          // vibrate when a timer reaches its next mark
      timers: [],               // running timers: [{id, p: preset id, start, held}] (no typed text)
      consentLang: "en",        // language for consent wording (a code from content/consent.json)
      consentLangsOff: [],      // consent languages switched off in Settings (codes); at least one stays on
      savedDoctors: [], savedHospitals: [],   // names typed in Settings for the consent forms (never patient details)
      defaultDoctor: "", defaultHospital: "",
      hospitalHeaders: {}       // hospital name → its letterhead image (data URL), printed at the top of the PDF
    };
  }

  function isStrArr(a) { return Array.isArray(a) && a.every(function (x) { return typeof x === "string"; }); }
  function uniq(a) { return a.filter(function (x, i) { return a.indexOf(x) === i; }); }
  function recents(a) {
    if (!Array.isArray(a)) return [];
    var seen = {}, out = [];
    a.forEach(function (r) {
      var e = typeof r === "string" ? { id: r, at: 0 } : r;
      if (e && typeof e.id === "string" && !seen[e.id]) { seen[e.id] = 1; out.push({ id: e.id, at: typeof e.at === "number" && isFinite(e.at) ? e.at : 0 });
        if (typeof e.n === "string" && e.n) out[out.length - 1].n = e.n.slice(0, 120); }
    });
    return out.slice(0, RECENT_MAX);
  }

  /* Coerce any stored object into a valid v3 state. */
  function sanitize(raw) {
    var s = defaults();
    if (!raw || typeof raw !== "object") return s;
    if (["system", "light", "dark"].indexOf(raw.theme) >= 0) s.theme = raw.theme;
    s.highContrast = raw.highContrast === true;
    if (raw.units === "cv") s.units = "cv";
    if (["home", "calculate", "guide", "protocols", "drugs", "consent"].indexOf(raw.startup) >= 0) s.startup = raw.startup;
    if (typeof raw.consentLang === "string" && /^[a-z]{2,3}$/.test(raw.consentLang)) s.consentLang = raw.consentLang;
    var names = function (a) { return isStrArr(a) ? uniq(a.map(function (x) { return x.trim().slice(0, 120); }).filter(Boolean)).slice(0, 30) : []; };
    s.savedDoctors = names(raw.savedDoctors); s.savedHospitals = names(raw.savedHospitals);
    s.defaultDoctor = typeof raw.defaultDoctor === "string" && s.savedDoctors.indexOf(raw.defaultDoctor) >= 0 ? raw.defaultDoctor : "";
    if (raw.hospitalHeaders && typeof raw.hospitalHeaders === "object") Object.keys(raw.hospitalHeaders).forEach(function (k) {
      var v = raw.hospitalHeaders[k];
      if (s.savedHospitals.indexOf(k) >= 0 && typeof v === "string" && /^data:image\/(png|jpeg|webp);base64,/.test(v) && v.length < 2000000) s.hospitalHeaders[k] = v;
    });
    s.defaultHospital = typeof raw.defaultHospital === "string" && s.savedHospitals.indexOf(raw.defaultHospital) >= 0 ? raw.defaultHospital : "";
    if (isStrArr(raw.consentLangsOff)) s.consentLangsOff = uniq(raw.consentLangsOff.filter(function (c) { return /^[a-z]{2,3}$/.test(c); }));
    ["favorites", "favoriteGuides", "favoriteRefs", "priorityScores", "priorityGroups", "hiddenGroups", "groupOrder"].forEach(function (k) { if (isStrArr(raw[k])) s[k] = uniq(raw[k]); });
    s.recentCalc = recents(raw.recentCalc); s.recentGuide = recents(raw.recentGuide); s.recentConsent = recents(raw.recentConsent); s.recentRefs = recents(raw.recentRefs);
    if (Array.isArray(raw.urgent)) {
      var us = {};
      s.urgent = raw.urgent.filter(function (u) { var ok = u && typeof u.id === "string" && /^[a-z0-9-]{1,60}$/.test(u.id) && typeof u.n === "string" && u.n && !us[u.id]; if (ok) us[u.id] = 1; return ok; })
        .slice(0, URGENT_MAX).map(function (u) { return { id: u.id, n: u.n.slice(0, 80), g: typeof u.g === "string" && /^[a-z]{1,20}$/.test(u.g) ? u.g : "guide" }; });
    }
    if (raw.pageNotes && typeof raw.pageNotes === "object") Object.keys(raw.pageNotes).slice(0, NOTES_MAX).forEach(function (k) {
      var v = raw.pageNotes[k];
      if (/^[a-z]:[a-z0-9-]{1,80}$/.test(k) && v && typeof v.t === "string" && v.t.trim()) s.pageNotes[k] = { t: v.t.slice(0, NOTE_MAX), at: typeof v.at === "number" && isFinite(v.at) ? v.at : 0, n: typeof v.n === "string" ? v.n.slice(0, 120) : "" };
    });
    if (raw.docTemplates && typeof raw.docTemplates === "object") Object.keys(raw.docTemplates).slice(0, 60).forEach(function (k) {
      var v = raw.docTemplates[k]; if (/^[a-z0-9-]{1,40}$/.test(k) && typeof v === "string" && v.trim()) s.docTemplates[k] = v.slice(0, 12000);
    });
    if (typeof raw.timerBuzz === "boolean") s.timerBuzz = raw.timerBuzz;
    if (Array.isArray(raw.timers)) s.timers = raw.timers.filter(function (t) { return t && typeof t.id === "string" && /^[a-z0-9-]{1,40}$/.test(t.id) && typeof t.p === "string" && /^[a-z0-9-]{1,40}$/.test(t.p) && typeof t.start === "number" && isFinite(t.start); })
      .slice(0, 6).map(function (t) { return { id: t.id, p: t.p, start: t.start, held: typeof t.held === "number" && isFinite(t.held) ? t.held : null }; });
    if (Array.isArray(raw.homeSections)) {
      var seen = {}, out = [];
      raw.homeSections.forEach(function (h) { if (h && HOME_SECTIONS.indexOf(h.id) >= 0 && !seen[h.id]) { seen[h.id] = 1; out.push({ id: h.id, visible: h.visible !== false }); } });
      HOME_SECTIONS.forEach(function (id) { if (!seen[id]) out.push({ id: id, visible: true }); });
      s.homeSections = out;
    }
    return s;
  }

  /* v2 → v3: favourites stay as favourite scores; recents gain timestamps (unknown = 0);
     Home order moves to the Phase 5 order unless the user had customised it. */
  function migrateV2(old) {
    var s = Object.assign({}, old);
    s.favoriteGuides = [];
    var order = Array.isArray(old.homeSections) ? old.homeSections.map(function (h) { return h.id; }) : null;
    var customised = order && JSON.stringify(order) !== JSON.stringify(V2_DEFAULT_ORDER);
    if (customised) {
      var hs = old.homeSections.slice(), i = order.indexOf("favorites");
      hs.splice(i < 0 ? hs.length : i + 1, 0, { id: "favoriteGuides", visible: true });
      s.homeSections = hs;
    } else {
      var vis = {}; (old.homeSections || []).forEach(function (h) { vis[h.id] = h.visible !== false; });
      s.homeSections = HOME_SECTIONS.map(function (id) { return { id: id, visible: vis[id] !== false }; });
    }
    return sanitize(s);
  }
  /* v0.1 (ins.prefs) → v3. */
  function migrateLegacy(old) {
    var s = {};
    if (["system", "light", "dark"].indexOf(old.theme) >= 0) s.theme = old.theme;
    s.highContrast = old.highContrast === true;
    s.startup = old.startup === "calc" ? "calculate" : old.startup;
    s.priorityScores = isStrArr(old.pinned) ? old.pinned : [];
    s.favoriteGuides = isStrArr(old.favGuides) ? old.favGuides : [];
    s.priorityGroups = isStrArr(old.homeGroups) ? old.homeGroups : [];
    ["recentCalc", "recentGuide", "groupOrder", "hiddenGroups"].forEach(function (k) { if (isStrArr(old[k])) s[k] = old[k]; });
    return sanitize(s);
  }

  var state, listeners = [], storageOk = true;
  function load() {
    try {
      var raw = localStorage.getItem(KEY);
      if (raw) return sanitize(JSON.parse(raw));
      var v2 = localStorage.getItem(V2_KEY);
      if (v2) { var m2 = migrateV2(JSON.parse(v2)); persist(m2); localStorage.removeItem(V2_KEY); return m2; }
      var legacy = localStorage.getItem(LEGACY_KEY);
      if (legacy) { var m1 = migrateLegacy(JSON.parse(legacy)); persist(m1); localStorage.removeItem(LEGACY_KEY); return m1; }
    } catch (e) { storageOk = false; }
    return defaults();
  }
  function persist(s) { try { localStorage.setItem(KEY, JSON.stringify(s)); storageOk = true; } catch (e) { storageOk = false; } }
  state = load();

  var Store = {
    get: function () { return state; },
    update: function (fn) {
      var draft = JSON.parse(JSON.stringify(state));
      var r = fn(draft); state = sanitize(r || draft); persist(state);
      listeners.forEach(function (l) { l(state); });
      return state;
    },
    /* Like update, but for a change that may not fit in device storage (a hospital letterhead image). When storage
       worked before and this save fails, the change is undone and the previous settings stay saved, so one image
       that is too large cannot stop every later setting from saving. Returns true when the change was saved. */
    tryUpdate: function (fn) {
      var before = state, wasOk = storageOk;
      Store.update(fn);
      if (storageOk || !wasOk) return storageOk;
      state = before; persist(state);
      listeners.forEach(function (l) { l(state); });
      return false;
    },
    /* Settings backup (v0.32): the whole settings record as a JSON file the user keeps, so a new phone or a
       reinstall can get it back (Android backups are off). It holds preferences, saved hospital and doctor names,
       letterheads, favourites and recents: never patient details, which the app does not store. */
    exportJSON: function (now) {
      return JSON.stringify({ app: "Insula Neuro Score", kind: "settings", version: VERSION, exported: new Date(now || Date.now()).toISOString(), settings: Object.assign({}, state, { timers: [] }) });   // a running timer belongs to the moment, not to a backup
    },
    /* Replaces the settings with a backup file's. Returns {ok:true} or {ok:false, error}. Every value is checked as on
       start-up (sanitize), so a damaged or edited file cannot store anything the app would not. If the new settings
       do not fit in device storage, the old ones stay. */
    importJSON: function (text) {
      var raw; try { raw = JSON.parse(text); } catch (e) { return { ok: false, error: "This file is not an Insula Neuro Score settings backup." }; }
      if (!raw || raw.app !== "Insula Neuro Score" || raw.kind !== "settings" || !raw.settings || typeof raw.settings !== "object")
        return { ok: false, error: "This file is not an Insula Neuro Score settings backup." };
      if (typeof raw.version === "number" && raw.version > VERSION) return { ok: false, error: "This backup is from a newer version of the app. Update the app, then import it." };
      var before = state, wasOk = storageOk;
      state = sanitize(Object.assign({}, raw.settings, { timers: before.timers })); persist(state);   // the timers running now stay; old ones in the file never come back
      if (!storageOk && wasOk) { state = before; persist(state); return { ok: false, error: "Not enough space on this device for these settings. Remove a letterhead and try again." }; }
      listeners.forEach(function (l) { l(state); });
      return { ok: true };
    },
    subscribe: function (fn) { listeners.push(fn); },
    reset: function () { state = defaults(); persist(state); listeners.forEach(function (l) { l(state); }); },
    storageAvailable: function () { return storageOk; },
    prune: function (scoreIds, groupIds) {
      var S = {}, G = {}; scoreIds.forEach(function (x) { S[x] = 1; }); groupIds.forEach(function (x) { G[x] = 1; });
      var okS = function (x) { return S[typeof x === "string" ? x : x.id] === 1; }, okG = function (x) { return G[x] === 1; };
      Store.update(function (d) {
        ["favorites", "favoriteGuides", "priorityScores", "recentCalc", "recentGuide"].forEach(function (k) { d[k] = d[k].filter(okS); });
        ["priorityGroups", "hiddenGroups", "groupOrder"].forEach(function (k) { d[k] = d[k].filter(okG); });
        return d;
      });
    },
    has: function (key, id) { return state[key].indexOf(id) >= 0; },
    toggleIn: function (key, id) { return Store.update(function (d) { var i = d[key].indexOf(id); if (i >= 0) d[key].splice(i, 1); else d[key].push(id); return d; }); },
    removeFrom: function (key, id) { return Store.update(function (d) { d[key] = d[key].filter(function (x) { return (typeof x === "string" ? x : x.id) !== id; }); return d; }); },
    pushRecent: function (key, id, now, name) {
      return Store.update(function (d) { var e = { id: id, at: now || Date.now() }; if (name) e.n = String(name); d[key] = [e].concat(d[key].filter(function (x) { return x.id !== id; })).slice(0, RECENT_MAX); return d; });
    },
    move: function (key, index, delta) {
      return Store.update(function (d) {
        var a = d[key], j = index + delta; if (j < 0 || j >= a.length) return d;
        var t = a[index]; a[index] = a[j]; a[j] = t; return d;
      });
    },
    snapshot: function (keys) { var o = {}; keys.forEach(function (k) { o[k] = JSON.parse(JSON.stringify(state[k])); }); return o; },
    restore: function (snap) { return Store.update(function (d) { Object.keys(snap).forEach(function (k) { d[k] = snap[k]; }); return d; }); },
    HOME_SECTIONS: HOME_SECTIONS, RECENT_MAX: RECENT_MAX, URGENT: URGENT, URGENT_MAX: URGENT_MAX, NOTE_MAX: NOTE_MAX, KEY: KEY, _sanitize: sanitize, _migrateV2: migrateV2, _migrateLegacy: migrateLegacy
  };
  global.Store = Store;
})(window);
