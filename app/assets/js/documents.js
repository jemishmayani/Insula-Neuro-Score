/* =========================================================================
   Insula Neuro Score — Documents: templates for ward writing.
   A template (content/documents.json, or the user's own changed copy in Settings storage) is plain text. Fill in turns it into
   fields and choices; what is typed there stays in memory only, and goes when the app closes or Clear is tapped.
   Edit template changes the template itself, which is saved, so that view says to keep patient details out.
   ========================================================================= */
(function (global) {
  "use strict";
  var UI = global.UI, esc = UI.esc, DATA = null, LOADING = null, FILLED = {};   // template id → {line index: {v, c: [choices]}}
  function load(loadJSON) {
    if (DATA) return Promise.resolve(DATA);
    if (!LOADING) LOADING = loadJSON("content/documents.json").then(function (d) { d.byId = {}; d.templates.forEach(function (t) { d.byId[t.id] = t; }); DATA = d; return d; }).catch(function (e) { LOADING = null; throw e; });
    return LOADING;
  }
  function textOf(id) { return global.Store.get().docTemplates[id] || DATA.byId[id].text; }
  /** One entry per line: {k: "h"|"f"|"t", label, options, text} */
  function parse(text) {
    return text.split("\n").map(function (l) {
      l = l.replace(/\s+$/, ""); if (!l.trim()) return null;
      if (l.indexOf("# ") === 0) return { k: "h", text: l.slice(2) };
      var opts = [], bare = l.replace(/\[([^\]]*)\]/g, function (m, x) { opts = opts.concat(x.split("|").map(function (o) { return o.trim(); }).filter(Boolean)); return ""; }).replace(/\s+/g, " ").trim(), c = bare.indexOf(":");
      if (c > 0 && (c === bare.length - 1 || opts.length)) return { k: "f", label: (bare.slice(0, c) + bare.slice(c + 1).replace(/^\s+/, ", ")).replace(/, $/, ""), options: opts };
      return { k: "t", text: l };
    }).filter(Boolean);
  }
  function value(id, i) { var v = (FILLED[id] || {})[i]; return v ? (v.c || []).concat(v.v && v.v.trim() ? [v.v.trim()] : []).join(", ") : ""; }
  function used(id) { return Object.keys(FILLED[id] || {}).some(function (i) { return value(id, i); }); }
  /** The finished note. Empty fields are left out of a copied note and kept as blank lines on paper. */
  function compose(id, blanks) {
    var L = parse(textOf(id)), out = [], held = null;
    L.forEach(function (x, i) {
      if (x.k === "h") { held = x.text; return; }
      var v = x.k === "f" ? value(id, i) : null; if (x.k === "f" && !v && !blanks) return;
      if (held) { out.push({ h: held }); held = null; }
      out.push(x.k === "f" ? { l: x.label, v: v } : { t: x.text });
    });
    return out;
  }
  function plain(id) { return [DATA.byId[id].title.toUpperCase()].concat(compose(id, false).map(function (x) { return x.h ? "\n" + x.h.toUpperCase() : x.l ? x.l + ": " + x.v : x.t; })).join("\n"); }

  function listBody() {
    var mine = global.Store.get().docTemplates;
    return '<p class="lede">Fill in, then copy, share or print. Anything you type about a patient stays in memory and is never saved.</p>' + DATA.sections.map(function (s) {
      var ts = DATA.templates.filter(function (t) { return t.section === s; });
      return UI.Section({ id: "doc-" + s.toLowerCase().replace(/ /g, "-"), title: s, body: UI.CardList(ts.map(function (t) {
        return '<li class="score-card"><a class="open" href="#/documents/t/' + t.id + '" data-nav><span class="row-icon" aria-hidden="true">' + UI.icon("doc") + '</span><span class="text"><span class="title">' + esc(t.title) + '</span><span class="sub">' + esc(used(t.id) ? "Started in this session" : mine[t.id] ? "Your version" : t.summary) + "</span></span>" + UI.icon("chevron", "chev") + "</a></li>"; }), s) });
    }).join("");
  }
  function page(id, edit, caseText) {
    var t = DATA.byId[id]; if (!t) return null;
    var tabs = '<nav class="segmented doc-views" aria-label="View">' + [["", "Fill in"], ["edit", "Edit template"]].map(function (v) { return '<button type="button" data-doc="view" data-v="' + v[0] + '" aria-pressed="' + ((v[0] === "edit") === !!edit) + '">' + v[1] + "</button>"; }).join("") + "</nav>";
    var head = '<header class="doc-head"><h2 class="page-h">' + esc(t.title) + "</h2></header>" + tabs;
    if (edit) return '<div class="doc" data-id="' + id + '">' + head + '<p class="lede">This is the template itself, saved on this phone. Keep patient details out of it.</p><label class="vh" for="doc-text">Template text</label><textarea id="doc-text" class="case-free doc-text" rows="22" spellcheck="false">' + esc(textOf(id)) +
      '</textarea><p class="field-help">A line that ends in a colon becomes a field. Put choices in square brackets: Pupils: [equal | unequal]. Start a heading with # and a space.</p><div class="btn-row">' + UI.PrimaryButton({ label: "Save template", icon: "target", act: "doc-save" }) + UI.SecondaryButton({ label: "Use the original", icon: "reset", act: "doc-original" }) + "</div></div>";
    var F = FILLED[id] || {}, form = parse(textOf(id)).map(function (x, i) {
      if (x.k === "h") return '<h3 class="sub-h doc-h">' + esc(x.text) + "</h3>";
      if (x.k === "t") return '<p class="doc-t">' + esc(x.text) + "</p>";
      var v = F[i] || {}, chips = x.options.length ? '<div class="chip-row doc-chips" role="group" aria-label="' + esc(x.label) + '">' + x.options.map(function (o) { return '<button type="button" class="chip" data-doc="choose" data-i="' + i + '" data-v="' + esc(o) + '" aria-pressed="' + ((v.c || []).indexOf(o) >= 0) + '">' + esc(o) + "</button>"; }).join("") + "</div>" : "";
      return '<div class="doc-f"><label for="doc-' + i + '">' + esc(x.label) + "</label>" + chips + (x.options.length && x.options.every(function (o) { return /^(yes|no)$/.test(o); }) ? "</div>" : '<textarea id="doc-' + i + '" rows="1" data-i="' + i + '" autocomplete="off" placeholder="' + (chips ? "Add more" : "") + '">' + esc(v.v || "") + "</textarea></div>");
    }).join("");
    return '<div class="doc" data-id="' + id + '">' + head + '<p class="field-help doc-priv">Kept in memory only. Nothing here is saved.</p>' + (caseText ? '<div class="btn-row">' + UI.SecondaryButton({ label: "Copy my case notes", icon: "notes", act: "doc-case" }) + "</div>" : "") + form +
      '<div class="doc-actions btn-row">' + UI.PrimaryButton({ label: "Copy", icon: "copy", act: "doc-copy" }) + UI.SecondaryButton({ label: "Share", icon: "share", act: "doc-share" }) + UI.SecondaryButton({ label: "Print / PDF", icon: "print", act: "doc-print" }) + UI.SecondaryButton({ label: "Clear", icon: "close", act: "doc-clear" }) + "</div></div>";
  }
  function printHTML(id) {
    var st = global.Store.get(), hosp = st.defaultHospital, letter = hosp && st.hospitalHeaders[hosp];
    return '<article class="print-sheet doc-sheet">' + (letter ? '<header class="ps-letter"><img src="' + letter + '" alt=""></header>' : hosp ? '<p class="doc-hosp">' + esc(hosp) + "</p>" : "") + '<h1 class="ps-title">' + esc(DATA.byId[id].title) + "</h1>" + compose(id, true).map(function (x) {
      return x.h ? '<h2 class="doc-ph">' + esc(x.h) + "</h2>" : x.l ? '<div class="ps-f"><span class="ps-l">' + esc(x.l) + '</span><span class="ps-v">' + esc(x.v) + "</span></div>" : '<p class="doc-pt">' + esc(x.t) + "</p>"; }).join("") + "</article>";
  }
  function grow(t) { t.style.height = "auto"; t.style.height = Math.max(48, t.scrollHeight + 2) + "px"; }
  function after() { document.querySelectorAll(".doc-f textarea").forEach(function (t) { if (t.value) grow(t); }); }
  document.addEventListener("input", function (ev) {
    var t = ev.target, d = t && t.closest && t.closest(".doc"); if (!d || !t.dataset.i) return;
    var id = d.dataset.id, F = FILLED[id] = FILLED[id] || {}; (F[t.dataset.i] = F[t.dataset.i] || {}).v = t.value; grow(t);
  });
  /** Clicks on a document page; api = {id's page redraw, toast, caseText} from app.js. Returns true when handled. */
  function click(b, api) {
    var d = b.closest(".doc"); if (!d) return false; var id = d.dataset.id, a = b.dataset.doc || b.dataset.act;
    if (a === "view") api.open(id, b.dataset.v === "edit");
    else if (a === "choose") {
      var F = FILLED[id] = FILLED[id] || {}, v = F[b.dataset.i] = F[b.dataset.i] || {}, c = v.c = v.c || [], k = c.indexOf(b.dataset.v);
      if (k >= 0) c.splice(k, 1); else c.push(b.dataset.v); b.setAttribute("aria-pressed", String(k < 0));
    } else if (a === "doc-copy" || a === "doc-share") {
      if (!used(id) && !parse(textOf(id)).some(function (x) { return x.k === "t"; })) { api.toast("Fill in at least one line first"); return true; }
      UI[a === "doc-copy" ? "copyText" : "shareText"](plain(id), function (ok) { api.toast(ok ? "Copied" : "Copy failed"); });
    } else if (a === "doc-print") UI.printHTML(printHTML(id), DATA.byId[id].title);
    else if (a === "doc-case") UI.copyText(api.caseText(), function (ok) { api.toast(ok ? "Case notes copied. Paste them where you need them." : "Copy failed"); });
    else if (a === "doc-clear") { var keep = FILLED[id]; delete FILLED[id]; api.open(id, false); api.toast("Cleared", { label: "Undo", run: function () { FILLED[id] = keep; api.open(id, false); } }); }
    else if (a === "doc-save") {
      var txt = document.getElementById("doc-text").value.trim(); if (!txt) { api.toast("The template is empty"); return true; }
      global.Store.update(function (x) { if (txt === DATA.byId[id].text) delete x.docTemplates[id]; else x.docTemplates[id] = txt; return x; }); delete FILLED[id]; api.open(id, false); api.toast("Template saved");
    } else if (a === "doc-original") {
      var old = global.Store.get().docTemplates[id]; global.Store.update(function (x) { delete x.docTemplates[id]; return x; }); delete FILLED[id]; api.open(id, true);
      api.toast("Original template restored", old ? { label: "Undo", run: function () { global.Store.update(function (x) { x.docTemplates[id] = old; return x; }); api.open(id, true); } } : null);
    } else return false;
    return true;
  }
  global.Documents = { load: load, data: function () { return DATA; }, listBody: listBody, page: page, click: click, after: after, parse: parse, plain: plain, printHTML: printHTML };
})(window);
