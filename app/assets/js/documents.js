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
  /* ---- dates and times: found from the words of the label, so they work in the user's own templates too ---- */
  function whenOf(label) {   // {kind, range, rest: the label asks for something else as well, first: the date is named first}
    var l = label.toLowerCase(), date = /\bdate\b/.test(l), time = /\btime\b/.test(l) && !/time[- ]?out|\btime (from|in|since|to|for)\b|same time|each time/.test(l);
    if (!date && !time) return null;
    var range = /start.*\bend\b/.test(l), rest = l.replace(/\b(date|time|start|end|finished|and|of|the)\b|[,/&]/g, " ").trim();
    return { kind: date && time ? "datetime" : date ? "date" : "time", range: range, rest: !!rest, first: /^\W*(date|time)/.test(l) };
  }
  function whenValue(w) { var s = UI.whenText((w || {}).s), e = UI.whenText((w || {}).e); return s && e ? s + " to " + e : s || (e ? "ended " + e : ""); }
  /* ---- vitals: number boxes with the unit already there ---- */
  var VITALS = [
    { id: "pulse", re: /^(pulse|pulse rate|heart rate|hr)$/, n: "Pulse", u: ["/min"] }, { id: "bp", re: /^(bp|blood pressure)$/, n: "BP", u: ["mmHg"], two: true },
    { id: "spo2", re: /^(spo2|oxygen saturation|saturation)$/, n: "SpO2", u: ["%"], on: ["on room air", "on oxygen", "on ventilator"] }, { id: "temp", re: /^(temperature|temp)$/, n: "Temperature", u: ["°F", "°C"] },
    { id: "rr", re: /^(respiratory rate|rr|respiration|respirations)$/, n: "Respiratory rate", u: ["/min"] }, { id: "map", re: /^(map|mean arterial pressure)$/, n: "MAP", u: ["mmHg"] },
    { id: "glucose", re: /^(blood )?(glucose|sugar)( at the same time)?$|^rbs$/, n: "Blood glucose", u: ["mg/dL", "mmol/L"] }, { id: "gcs", re: /^$/, n: "GCS", u: ["/15"] }, { id: "pain", re: /^$/, n: "Pain score", u: ["/10"] },
    { id: "icp", re: /^icp$/, n: "ICP", u: ["mmHg", "cmH2O"] }, { id: "cpp", re: /^cpp$/, n: "CPP", u: ["mmHg"] }, { id: "etco2", re: /^etco2$/, n: "EtCO2", u: ["mmHg"] }, { id: "cvp", re: /^cvp$/, n: "CVP", u: ["cmH2O", "mmHg"] },
    { id: "urine", re: /^urine output$/, n: "Urine output", u: ["mL/h", "mL/24 h", "mL/kg/h"] }, { id: "weight", re: /^(body )?weight$/, n: "Weight", u: ["kg"] }, { id: "height", re: /^height$/, n: "Height", u: ["cm"] }
  ], CORE = ["pulse", "bp", "spo2", "temp", "rr"], VBY = {};
  VITALS.forEach(function (v) { VBY[v.id] = v; });
  /** The vitals a label asks for, when it asks for nothing else: "Pulse, BP and SpO2", "Vitals". Otherwise null. */
  function vitalsOf(label) {
    var ids = [], ok = label.toLowerCase().replace(/₂/g, "2").split(/,|\band\b|\/|&/).map(function (x) { return x.trim(); }).filter(Boolean).every(function (p) {
      if (/^(vitals|vital signs)$/.test(p)) { ids = ids.concat(CORE); return true; }
      return VITALS.some(function (v) { if (v.re.test(p) && p) { ids.push(v.id); return true; } }); });
    return ok && ids.length ? ids : null;
  }
  /** Written with a point for decimals and no thousands comma: "37,2" is 37.2 and "1,500" is 1500. */
  function NOTE(s) { return global.Num.note(s); }
  function vitalText(id, x, blanks) {
    var v = VBY[id], u = (x && x.u) || v.u[0], sep = /^(%|\/1)/.test(u) ? "" : " ", a = x && NOTE(x.a), b = x && NOTE(x.b);
    if (!a && !b) return blanks ? v.n + " ______" + (v.two ? " / ______" : "") + sep + u : "";
    return v.n + " " + (v.two ? (a || "?") + "/" + (b || "?") : a) + sep + u + (x.on ? " " + x.on : "");
  }
  /* ---- drains: asked for only once "in place" is chosen; as many as there are ---- */
  var DRAIN_PER = ["in 24 h", "since surgery", "per hour", "this shift"], DRAIN_LOOK = ["clear", "serous", "blood-stained", "bloody", "CSF-like", "pus"];
  var PLACED = /^(in place|placed|yes|present|open|clamped)\b/i;
  function isDrain(x) { return x.k === "f" && (/\bdrains?\b/i.test(x.label) && x.options.some(function (o) { return /^(in place|placed|yes|present)\b/i.test(o); }) || /^EVD\b/.test(x.label) && x.options.some(function (o) { return PLACED.test(o); })); }
  function drainOn(v) { return (v.c || []).some(function (o) { return PLACED.test(o); }); }
  function drainText(v) {
    if (!drainOn(v)) return [];
    var L = (v.d || []).filter(function (d) { return d.site || d.ml || d.look; });
    var one = L.map(function (d, i) { var a = [d.ml ? NOTE(d.ml) + " mL " + (d.per || DRAIN_PER[0]) : "", d.look].filter(Boolean).join(", "), n = (d.site || "").trim(); return (L.length > 1 ? (i + 1) + ") " : "") + n + (n && a ? ": " : "") + a; });
    return one.length ? [one.join("; ")] : [];
  }
  function drainHTML(i, v, noun) {
    if (!drainOn(v)) return "";
    var L = v.d = v.d && v.d.length ? v.d : [{}], pick = function (n, k, list, cur, first, l) { return '<select aria-label="' + l + '" data-row="' + i + '" data-dr="' + n + '" data-k="' + k + '">' + (first ? '<option value="" hidden>' + first + "</option>" : "") + list.map(function (o) { return "<option" + (o === cur ? " selected" : "") + ">" + o + "</option>"; }).join("") + "</select>"; };
    return L.map(function (d, n) {
      return '<div class="vit dr"><div class="dr-h"><span>' + noun + (L.length > 1 ? " " + (n + 1) : "") + "</span>" + (L.length > 1 ? '<button type="button" class="dr-x" data-doc="drain-less" data-i="' + i + '" data-n="' + n + '" aria-label="Remove drain ' + (n + 1) + '">' + UI.icon("close") + "</button>" : "") + '</div><div class="vit-r"><span class="vit-n">Site or type</span><span class="vit-i"><input type="text" class="is-wide" autocomplete="off" maxlength="60" placeholder="' + (noun === "EVD" ? "Right frontal, level 10 cm" : "Subgaleal, left") + '" aria-label="Site or type" data-row="' + i + '" data-dr="' + n + '" data-k="site" value="' + esc(d.site || "") + '"></span></div>' +
        '<div class="vit-r"><span class="vit-n">Amount</span><span class="vit-i"><input type="text" inputmode="decimal" maxlength="9" autocomplete="off" aria-label="Amount in mL" data-row="' + i + '" data-dr="' + n + '" data-k="ml" value="' + esc(d.ml || "") + '"><span class="vit-u">mL</span>' + pick(n, "per", DRAIN_PER, d.per, "", "Over what time") + '</span></div><div class="vit-r"><span class="vit-n">Fluid</span><span class="vit-i">' + pick(n, "look", DRAIN_LOOK, d.look, "Choose", "Fluid") + "</span></div></div>";
    }).join("") + (L.length < 6 ? '<button type="button" class="btn-link dr-add" data-doc="drain-more" data-i="' + i + '">' + UI.icon("plus") + "Add another drain</button>" : "");
  }
  function drawDrains(id, i) { var h = document.querySelector('.doc [data-drains="' + i + '"]'); if (h) h.innerHTML = drainHTML(i, ((FILLED[id] || {})[i]) || {}, h.dataset.noun); }
  function vitalsIn(v, asked) { return asked.concat(((v || {}).x || []).filter(function (id) { return asked.indexOf(id) < 0; })); }
  function vitalsHTML(i, v, asked) {
    var t = v.t || {}, show = vitalsIn(v, asked), more = asked.length > 1;
    return '<div class="vit" role="group">' + show.map(function (id) {
      var d = VBY[id], x = t[id] || {}, box = function (k, l) { return '<input type="text" inputmode="decimal" maxlength="' + (d.two ? 7 : 6) + '" autocomplete="off" aria-label="' + l + '" data-vit="' + id + '" data-k="' + k + '" data-row="' + i + '" value="' + esc(x[k] || "") + '">'; };
      var sel = function (k, opts, cur, l) { return '<select aria-label="' + l + '" data-vit="' + id + '" data-k="' + k + '" data-row="' + i + '">' + opts.map(function (o) { return '<option value="' + esc(o[0]) + '"' + (o[0] === (cur || "") ? " selected" : "") + ">" + esc(o[1]) + "</option>"; }).join("") + "</select>"; };
      return '<div class="vit-r"><span class="vit-n">' + d.n + '</span><span class="vit-i">' + (d.two ? box("a", "Systolic") + '<span class="vit-s" aria-hidden="true">/</span>' + box("b", "Diastolic") : box("a", d.n)) +
        (d.u.length > 1 ? sel("u", d.u.map(function (u) { return [u, u]; }), x.u || d.u[0], d.n + " unit") : '<span class="vit-u">' + d.u[0] + "</span>") + (d.on ? sel("on", [["", "Air or oxygen?"]].concat(d.on.map(function (o) { return [o, o.charAt(0).toUpperCase() + o.slice(1)]; })), x.on, "Breathing") : "") + "</span></div>";
    }).join("") + (more ? '<select class="vit-add" data-vit-add data-row="' + i + '" aria-label="Add a vital"><option value="" hidden>+ Add a vital</option>' + VITALS.filter(function (d) { return show.indexOf(d.id) < 0; }).map(function (d) { return '<option value="' + d.id + '">' + d.n + " (" + d.u[0] + ")</option>"; }).join("") + "</select>" : "") + "</div>";
  }
  function value(id, i, x, blanks) {
    var v = (FILLED[id] || {})[i] || {}, typed = v.v && v.v.trim() ? [v.v.trim()] : [], w = whenValue(v.w), asked = x && vitalsOf(x.label);
    if (asked && !x.options.length) return vitalsIn(v, asked).map(function (k) { return vitalText(k, (v.t || {})[k], blanks); }).filter(Boolean).map(function (s) { return asked.length === 1 && !(v.x || []).length ? s.slice(VBY[asked[0]].n.length + 1) : s; }).join(blanks ? "    " : ", ");
    var first = x && w && whenOf(x.label).first;
    return (first ? [w] : []).concat(v.c || [], x && isDrain(x) ? drainText(v) : [], typed, w && !first ? [w] : []).join(", ");
  }
  function used(id) { return Object.keys(FILLED[id] || {}).some(function (i) { var v = FILLED[id][i], t = v.t || {}; return value(id, i) || Object.keys(t).some(function (k) { return t[k].a || t[k].b; }); }); }
  /** The finished note. Empty fields are left out of a copied note and kept as blank lines on paper. */
  function compose(id, blanks) {
    var L = parse(textOf(id)), out = [], held = null;
    L.forEach(function (x, i) {
      if (x.k === "h") { held = x.text; return; }
      var v = x.k === "f" ? value(id, i, x) || (blanks ? value(id, i, x, true) : "") : null; if (x.k === "f" && !v && !blanks) return;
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
      var v = F[i] || {}, asked = !x.options.length && vitalsOf(x.label), W = whenOf(x.label), w = v.w || {};
      if (asked) return '<div class="doc-f"><span class="doc-l">' + esc(x.label) + "</span>" + vitalsHTML(i, v, asked) + "</div>";
      var when = !W ? "" : W.range ? '<div class="when-2"><span class="when-l">Start</span>' + UI.WhenField({ kind: W.kind, value: w.s, label: "Start", attrs: ' data-row="' + i + '" data-end="s"' }) + '<span class="when-l">End</span>' + UI.WhenField({ kind: W.kind === "date" ? "date" : "time", value: w.e, label: "End", attrs: ' data-row="' + i + '" data-end="e"' }) + "</div>" :
        UI.WhenField({ kind: W.kind, value: w.s, label: x.label, attrs: ' data-row="' + i + '" data-end="s"' });
      if (W && !W.rest && !x.options.length) return '<div class="doc-f"><span class="doc-l">' + esc(x.label) + "</span>" + when + "</div>";
      var chips = x.options.length ? '<div class="chip-row doc-chips" role="group" aria-label="' + esc(x.label) + '">' + x.options.map(function (o) { return '<button type="button" class="chip" data-doc="choose" data-i="' + i + '" data-v="' + esc(o) + '" aria-pressed="' + ((v.c || []).indexOf(o) >= 0) + '">' + esc(o) + "</button>"; }).join("") + "</div>" : "";
      return '<div class="doc-f"><label for="doc-' + i + '">' + esc(x.label) + "</label>" + (W && W.first ? when : "") + chips + (x.options.length && x.options.every(function (o) { return /^(yes|no)$/.test(o); }) ? "</div>" : '<textarea id="doc-' + i + '" rows="1" data-i="' + i + '" autocomplete="off" placeholder="' + (chips ? "Add more" : W && W.first ? (/place/i.test(x.label) ? "Place" : "Add more") : "") + '">' + esc(v.v || "") + "</textarea>" + (W && !W.first ? when : "") + (isDrain(x) ? '<div class="drains" data-drains="' + i + '" data-noun="' + (/^EVD/.test(x.label) ? "EVD" : "Drain") + '">' + drainHTML(i, v, /^EVD/.test(x.label) ? "EVD" : "Drain") + "</div>" : "") + "</div>");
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
    var t = ev.target, d = t && t.closest && t.closest(".doc"); if (!d) return;
    if (t.dataset.row) return rowInput(d.dataset.id, t);
    if (!t.dataset.i) return;
    var id = d.dataset.id, F = FILLED[id] = FILLED[id] || {}; (F[t.dataset.i] = F[t.dataset.i] || {}).v = t.value; grow(t);
  });
  /** Dates and vitals write to the same in-memory record as the text boxes. */
  function rowInput(id, t) {
    var F = FILLED[id] = FILLED[id] || {}, v = F[t.dataset.row] = F[t.dataset.row] || {}, o = t.dataset;
    if (o.end) { (v.w = v.w || {})[o.end] = t.value; return; }
    if ("vitAdd" in o) {
      if (!t.value) return; var added = t.value; (v.x = v.x || []).push(added);
      var x = parse(textOf(id))[o.row], box = t.closest(".vit"), host = box.parentNode; box.outerHTML = vitalsHTML(+o.row, v, vitalsOf(x.label));
      var f = host.querySelector('[data-vit="' + added + '"]'); if (f) f.focus(); return;
    }
    if (o.dr) { if (o.k === "ml") { var mm = t.value.replace(/[^\d.,\u2013-]/g, ""); if (mm !== t.value) t.value = mm; } v.d[+o.dr][o.k] = t.value; return; }
    var r = (v.t = v.t || {})[o.vit] = v.t[o.vit] || {};
    if (o.k === "a" && VBY[o.vit].two && t.value.indexOf("/") >= 0) {   // "120/80" typed or pasted in the first box fills both
      var pr = t.value.split("/"), dia = t.parentNode.querySelector('[data-k="b"]'); t.value = pr[0]; if (pr[1].replace(/\D/g, "") || !dia.value) { dia.value = pr[1].replace(/\D/g, ""); r.b = dia.value; } dia.focus();
    }
    if (o.k === "a" || o.k === "b") { var c = t.value.replace(/[^\d.,]/g, ""); if (c !== t.value) t.value = c; }
    r[o.k] = t.value;
    // 37 is never Fahrenheit and 99 is never Celsius: the unit follows the number
    if (o.vit === "temp" && o.k === "a" && t.value) { var n = +NOTE(t.value), u = n >= 25 && n <= 45 ? "°C" : n >= 77 && n <= 115 ? "°F" : null; if (u) { r.u = u; t.parentNode.querySelector('[data-k="u"]').value = u; } }
  }
  /** After a template changes, moves what was filled in to the lines that still ask for it. Returns how many filled lines have no place now. */
  function carry(id, before) {
    var F = FILLED[id]; if (!F) return 0;
    var next = parse(textOf(id)), taken = {}, out = {}, lost = 0;
    Object.keys(F).forEach(function (i) {
      var was = before[i], v = F[i], had = value(id, i, was); if (!was || !had) return;
      var j = next.map(function (x, k) { return k; }).filter(function (k) { return !taken[k] && next[k].k === "f" && next[k].label.toLowerCase() === was.label.toLowerCase(); })[0];
      if (j == null) { lost++; return; }
      taken[j] = 1; if (v.c) v.c = v.c.filter(function (o) { return next[j].options.indexOf(o) >= 0; }); out[j] = v;
    });
    if (Object.keys(out).length) FILLED[id] = out; else delete FILLED[id];
    return lost;
  }
  /** Clicks on a document page; api = {id's page redraw, toast, caseText} from app.js. Returns true when handled. */
  function click(b, api) {
    var d = b.closest(".doc"); if (!d) return false; var id = d.dataset.id, a = b.dataset.doc || b.dataset.act;
    if (a === "view") api.open(id, b.dataset.v === "edit");
    else if (a === "choose") {
      var F = FILLED[id] = FILLED[id] || {}, v = F[b.dataset.i] = F[b.dataset.i] || {}, c = v.c = v.c || [], k = c.indexOf(b.dataset.v);
      if (k >= 0) c.splice(k, 1); else c.push(b.dataset.v); b.setAttribute("aria-pressed", String(k < 0)); drawDrains(id, b.dataset.i);
    } else if (a === "drain-more" || a === "drain-less") {
      var dv = FILLED[id][b.dataset.i]; if (a === "drain-more") dv.d.push({}); else dv.d.splice(+b.dataset.n, 1); drawDrains(id, b.dataset.i);
      if (a === "drain-more") { var all = d.querySelectorAll('[data-drains="' + b.dataset.i + '"] [data-k="site"]'); all[all.length - 1].focus(); }
    } else if (a === "doc-copy" || a === "doc-share") {
      if (!used(id) && !parse(textOf(id)).some(function (x) { return x.k === "t"; })) { api.toast("Fill in at least one line first"); return true; }
      UI[a === "doc-copy" ? "copyText" : "shareText"](plain(id), function (ok) { api.toast(ok ? "Copied" : "Copy failed"); });
    } else if (a === "doc-print") UI.printHTML(printHTML(id), DATA.byId[id].title);
    else if (a === "doc-case") UI.copyText(api.caseText(), function (ok) { api.toast(ok ? "Case notes copied. Paste them where you need them." : "Copy failed"); });
    else if (a === "doc-clear") { var keep = FILLED[id]; delete FILLED[id]; api.open(id, false); api.toast("Cleared", { label: "Undo", run: function () { FILLED[id] = keep; api.open(id, false); } }); }
    else if (a === "doc-save") {
      var txt = document.getElementById("doc-text").value.trim(); if (!txt) { api.toast("The template is empty"); return true; }
      var pre = parse(textOf(id)); global.Store.update(function (x) { if (txt === DATA.byId[id].text) delete x.docTemplates[id]; else x.docTemplates[id] = txt; return x; });
      var gone = carry(id, pre); api.open(id, false); api.toast("Template saved" + (gone ? ". " + gone + " filled line" + (gone === 1 ? " is" : "s are") + " no longer in it" : ""));
    } else if (a === "doc-original") {
      var old = global.Store.get().docTemplates[id], mineL = parse(textOf(id)), snap = FILLED[id] && JSON.parse(JSON.stringify(FILLED[id])); global.Store.update(function (x) { delete x.docTemplates[id]; return x; }); carry(id, mineL); api.open(id, true);
      api.toast("Original template restored", old ? { label: "Undo", run: function () { global.Store.update(function (x) { x.docTemplates[id] = old; return x; }); if (snap) FILLED[id] = snap; api.open(id, true); } } : null);
    } else return false;
    return true;
  }
  global.Documents = { whenOf: whenOf, vitalsOf: vitalsOf, vitalText: vitalText, load: load, data: function () { return DATA; }, listBody: listBody, page: page, click: click, after: after, parse: parse, plain: plain, printHTML: printHTML };
})(window);
