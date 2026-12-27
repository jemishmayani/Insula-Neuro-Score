/* =========================================================================
   Insula Neuro Score: the dose calculator panel, one for every drug page.
   Opens from the "Dose calculator" button in the page header, so the page itself stays the same length.
   What is typed stays in this panel only: never saved, and cleared when the page is left.
   ========================================================================= */
(function (global) {
  "use strict";
  var UI = global.UI, D = global.DoseText, esc = UI.esc;
  var cur = null, P = blank(), btn = null;
  function blank() { return { age: "", ageU: "y", kg: "", cm: "", sex: "", cr: "", crU: "mg", sA: "", sU: "mg", sV: "" }; }
  function n(v) { var s = String(v == null ? "" : v).trim().replace(",", "."); return /^\d+(\.\d+)?$/.test(s) ? parseFloat(s) : null; }
  function el() {
    var d = document.getElementById("dose-sheet"); if (d) return d;
    d = document.createElement("dialog"); d.id = "dose-sheet"; d.className = "alert-dialog dose-sheet"; d.setAttribute("aria-labelledby", "dose-sheet-h");
    d.addEventListener("click", function (ev) { if (ev.target === d || ev.target.closest("[data-dose-close]")) close(); });
    d.addEventListener("input", read); d.addEventListener("change", read);
    document.body.appendChild(d); return d;
  }
  function field(id, label, unit) {
    return '<div class="ds-f"><label for="ds-' + id + '">' + label + '</label><div class="ds-in"><input id="ds-' + id + '" data-ds="' + id + '" type="text" inputmode="decimal" autocomplete="off" spellcheck="false" value="' + esc(P[id]) + '">' + (unit || "") + "</div></div>";
  }
  function pick(id, label, opts) {
    return '<select id="ds-' + id + '" data-ds="' + id + '" aria-label="' + label + '">' + opts.map(function (o) { return '<option value="' + o[0] + '"' + (P[id] === o[0] ? " selected" : "") + ">" + o[1] + "</option>"; }).join("") + "</select>";
  }
  function allLines(pg) { var out = []; ["adult", "paeds"].forEach(function (g) { (pg[g] || []).forEach(function (b) { b.routes.forEach(function (r) { r.lines.forEach(function (l) { out.push(l); }); }); }); }); return out; }

  function open(m, pg, names, from) {
    if (!cur || cur.m.id !== m.id) { P = blank(); }
    btn = from; cur = { m: m, pg: pg, names: names };
    var am = allLines(pg).reduce(function (a, l) { return a.concat(D.parse(l, names)); }, []);
    cur.tall = am.some(function (a) { return a.of === "m2" || a.ideal; });
    var kidney = (pg.renal || []).some(function (l) { return D.kidneyBands(l).length; });
    var d = el();
    d.innerHTML = '<div class="alert-dialog-in"><div class="alert-dialog-h">' + UI.icon("calculate") + '<h2 id="dose-sheet-h">' + esc(m.name) + '</h2><button type="button" class="icon-btn" data-dose-close aria-label="Close">' + UI.icon("close") + "</button></div>" +
      '<div class="alert-dialog-body"><div class="ds-grid">' + field("age", "Age", pick("ageU", "Age unit", [["y", "years"], ["m", "months"], ["d", "days"]])) + field("kg", "Weight", "<span>kg</span>") + (cur.tall ? field("cm", "Height", "<span>cm</span>") + sex() : "") + "</div>" +
      '<details class="ds-more"><summary>' + "<span>" + (cur.tall ? "" : "Height, sex, ") + (kidney ? "<b>kidney function</b>" : "kidney function") + ", strength</span></summary><div class=\"ds-grid\">" + (cur.tall ? "" : field("cm", "Height", "<span>cm</span>") + sex()) +
      field("cr", "Creatinine", pick("crU", "Creatinine unit", [["mg", "mg/dL"], ["um", "µmol/L"]])) +
      '<div class="ds-f ds-wide"><label for="ds-sA">Strength in hand</label><div class="ds-in"><input id="ds-sA" data-ds="sA" type="text" inputmode="decimal" autocomplete="off" value="' + esc(P.sA) + '">' + pick("sU", "Strength unit", [["mg", "mg"], ["micrograms", "micrograms"], ["g", "g"], ["units", "units"], ["IU", "IU"], ["mmol", "mmol"]]) +
      '<span>in</span><input id="ds-sV" data-ds="sV" type="text" inputmode="decimal" autocomplete="off" aria-label="Volume in mL" value="' + esc(P.sV) + '"><span>mL</span></div></div></div></details>' +
      '<div class="ds-out" aria-live="polite"></div><p class="ds-foot">Arithmetic on the doses printed on this page. Not a prescription. Nothing you type is saved.</p></div></div>';
    render(); if (d.showModal) { try { d.showModal(); } catch (e) { d.setAttribute("open", ""); } } else d.setAttribute("open", "");
    var f = d.querySelector("#ds-age"); if (f) f.focus();
  }
  function sex() { return '<div class="ds-f"><label for="ds-sex">Sex</label><div class="ds-in">' + pick("sex", "Sex", [["", "Choose"], ["f", "Female"], ["m", "Male"]]) + "</div></div>"; }
  function close() {
    var d = document.getElementById("dose-sheet"); if (!d || !d.hasAttribute("open")) return false;
    if (d.close) d.close(); else d.removeAttribute("open");
    if (btn && document.contains(btn)) btn.focus(); return true;
  }
  function forget() { close(); cur = null; P = blank(); var d = document.getElementById("dose-sheet"); if (d) d.innerHTML = ""; }
  function read(ev) { var k = ev.target.getAttribute && ev.target.getAttribute("data-ds"); if (!k) return; P[k] = ev.target.value; render(); }

  /* ---- results ---- */
  function msg(t, bad) { return '<p class="ds-msg' + (bad ? " is-error" : "") + '">' + t + "</p>"; }
  function rowsHTML(rows) { return rows.map(function (r) { return '<div class="ds-row"><span>' + esc(r.label) + "</span><b>" + esc(r.value) + "</b></div>"; }).join(""); }
  function patient() {
    var a = n(P.age), kg = n(P.kg), o = { bad: "" };
    if (P.age.trim() && a == null || P.kg.trim() && kg == null) { o.bad = "Use numbers only."; return o; }
    if (a == null || kg == null) return o;
    o.months = P.ageU === "y" ? a * 12 : P.ageU === "m" ? a : a / 30.4375; o.kg = kg;
    if (o.months > 1440) o.bad = "Check the age."; else if (kg < 0.3 || kg > 300) o.bad = "Weight must be between 0.3 and 300 kg.";
    var cm = n(P.cm), cr = n(P.cr); o.sex = P.sex;
    if (P.cm.trim()) { if (cm == null || cm < 30 || cm > 230) o.bad = "Height must be between 30 and 230 cm."; else o.cm = cm; }
    if (P.cr.trim()) { var mg = cr == null ? null : P.crU === "mg" ? cr : cr / 88.4; if (mg == null || mg < 0.1 || mg > 25) o.bad = "Check the creatinine and its unit."; else o.cr = mg; }
    var sA = n(P.sA), sV = n(P.sV); if (sA > 0 && sV > 0) o.strength = { unit: P.sU, per: sA / sV };
    o.child = o.months < 216; return o.bad ? { bad: o.bad } : (o.ok = true, o);
  }
  function lineHTML(line, p, band, adultForChild, caps) {
    var am = D.parse(line, cur.names).filter(function (a) { return !(a.equiv && !p.child); }), prior = null, any = false, shown = 0;
    if (!am.length) {
      if (p.child ? !D.fits(D.both(band, D.bandOf(D.lead(line, line.length))), p) : !D.fits(adultBand(D.bandOf(D.lead(line, line.length))), p)) return "";
      return '<div class="ds-line"><p>' + esc(line) + "</p></div>";
    }
    var h = am.map(function (a) {
      var b = p.child && !adultForChild ? D.both(band, a.band) : adultBand(D.both(band, a.band));
      if (!D.fits(b, p)) return ""; any = true;
      a.teen = band.a0 >= 144 || adultForChild;
      var r = D.work(a, p, p.child, p.strength, prior); prior = r.ratio == null ? null : r.ratio;
      var t = (a.who ? a.who + ": " : "") + (a.about ? a.about + " " : "") + a.text;
      if (r.need) return '<div class="ds-amt"><em>' + esc(t) + "</em>" + msg("Add " + r.need + " to work this out.") + "</div>";
      if (r.stop) return '<div class="ds-amt"><em>' + esc(t) + "</em>" + msg(esc(r.stop.charAt(0).toUpperCase() + r.stop.slice(1)) + ".") + "</div>";
      shown++; var over = D.above(a, r, caps || [], p);
      return '<div class="ds-amt">' + (am.length > 1 || a.who ? "<em>" + esc(t) + "</em>" : "") + rowsHTML(r.rows) + (r.capped ? '<div class="dose-cap">' + esc(r.capped) + "</div>" : "") + (over ? '<div class="dose-cap">Above the page maximum of ' + esc(over.text) + ": give no more than that</div>" : "") + (r.limit ? '<div class="dose-cap">Page maximum: ' + esc(r.limit) + "</div>" : "") + (r.note ? '<div class="ds-note">' + esc(r.note) + "</div>" : "") + "</div>";
    }).join("");
    return any ? '<div class="ds-line' + (shown ? " has-dose" : "") + '"><p>' + esc(line) + "</p>" + h + "</div>" : "";
  }
  function adultBand(b) { return { a0: b.a0 >= 216 ? b.a0 : 0, a1: b.a1 > 216 ? b.a1 : Infinity, k0: b.k0, k1: b.k1 }; }   // a children's age in an adult line never hides it
  var SAME = /same .*adults?\b|same IU\/kg|\badult (?:mg|micrograms|mL|mmol)\/kg|per kg as for adults|similar to adults/i, NOT_SAME = /within the adult|often higher/i;
  function blocks(list, p, adultForChild) {
    var out = [], hid = 0;
    (list || []).forEach(function (b) {
      var h = "";
      b.routes.forEach(function (r) {
        var rb = (r.route.match(/\([^)]*\)/g) || []).filter(function (x) { return !/liquid/i.test(x); }).join(" "), band = D.both(D.bandOf(b["for"]), D.bandOf(rb)), ls = "";
        if (adultForChild) band = D.bandOf("");
        if (!D.fits(p.child && !adultForChild ? band : adultBand(band), p)) { hid += r.lines.length; return; }
        var caps = D.blockCaps(r.lines.filter(function (l) { return !D.parse(l, cur.names).length; }));
        r.lines.forEach(function (l) {
          var x = lineHTML(l, p, band, adultForChild, caps);
          if (x && p.child && !adultForChild && SAME.test(l) && !NOT_SAME.test(l) && !D.parse(l, cur.names).length) { var a = blocks(cur.pg.adult, p, true); x += a.perKg ? '<div class="ds-same"><p class="ds-note">Adult per-kg doses, which this page also uses for children:</p>' + a.perKg + "</div>" : ""; }
          if (x) ls += x; else hid++;
        });
        if (ls) h += '<p class="ds-route">' + esc(r.route) + "</p>" + ls;
      });
      if (h) out.push({ t: b["for"], h: h, dose: h.indexOf("has-dose") >= 0 });
    });
    out.sort(function (a, b) { return b.dose - a.dose; });
    var open = out.length <= 3, html = out.map(function (o, i) { return '<details class="ds-ind"' + (open || i === 0 ? " open" : "") + "><summary>" + esc(o.t) + "</summary>" + o.h + "</details>"; }).join("");
    return { html: html, n: out.length, hid: hid, dose: out.some(function (o) { return o.dose; }), perKg: out.filter(function (o) { return o.dose; }).map(function (o) { return '<p class="ds-route">' + esc(o.t) + "</p>" + o.h; }).join("") };
  }
  function curated(p) {
    var rules = (cur.m.calc || []).filter(function (c) { return c.group === "both" || c.group === (p.child ? "paediatric" : "adult"); }).filter(function (c) { var b = D.bandOf(c.label.split("(")[0]); if (c.maxKg != null) b.k1 = Infinity; return D.fits(p.child ? b : adultBand(b), p); });
    return rules.map(function (c) {
      var k = c, f = p.strength && ({ mg: { mg: 1, micrograms: 0.001, g: 1000 }, IU: { IU: 1, units: 1 } })[/^mg/.test(c.unit || "mg") ? "mg" : c.unit];
      if (f && f[p.strength.unit] && c.kind !== "volume") { k = Object.assign({}, c, { conc: p.strength.per * f[p.strength.unit], concLabel: "the strength you entered" }); }
      var r = global.DoseCalc.compute(k, p.kg);
      return '<div class="ds-line has-dose"><p>' + esc(c.label) + '</p><div class="ds-amt">' + (r.ok ? rowsHTML(r.lines.map(function (l) { return { label: l.label, value: l.value.replace(/\d+(\.\d+)?/g, function (x) { return D.show(+x); }) + " " + l.unit }; })) + (r.capped ? '<div class="dose-cap">Maximum applied: ' + esc(c.max + " " + c.unit) + "</div>" : "") + (k.concLabel ? '<div class="ds-note">Volume uses ' + esc(k.concLabel) + (k === c ? ". Check your vial or bag." : "") + "</div>" : "") : msg(esc(r.error))) + "</div></div>";
    }).join("");
  }
  function kidneyHTML(p) {
    var L = cur.pg.renal || []; if (!L.length) return "";
    var v = null, how = "", need = "";
    if (p.cr) {
      if (p.child) { if (p.months < 12) need = "The kidney estimate is not reliable under 1 year."; else if (p.cm) { v = D.schwartz(p.cm, p.cr); how = "eGFR " + D.show(v) + " mL/min/1.73 m² (bedside Schwartz)"; } else need = "Add height to estimate kidney function in a child."; }
      else if (p.sex) { v = D.crcl(p.months / 12, p.kg, p.sex, p.cr); how = "CrCl " + D.show(Math.max(v, 1)) + " mL/min (Cockcroft-Gault, actual weight)"; } else need = "Add sex to estimate creatinine clearance.";
    }
    var hit = [], rest = [], bands = 0;
    L.forEach(function (l) { var f = v == null || p.child ? "always" : D.kidneyFit(l, v); if (D.kidneyBands(l).length) bands++; if (f === "match") hit.push(l); else if (f !== "no") rest.push(l); });
    function ul(a, c) { return a.length ? '<ul class="ds-list' + (c || "") + '">' + a.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>" : ""; }
    var body = (how ? '<p class="ds-kid">' + esc(how) + "</p>" : "") + (need ? msg(need) : "") + ul(hit, " is-hit") + (v != null && !p.child && bands && !hit.length ? msg("No single kidney line on this page matches this value.") : "") + ul(rest) +
      (how ? '<p class="ds-note">Not reliable while creatinine is changing quickly, or in very low or high body weight.</p>' : bands && !need ? '<p class="ds-note">Add creatinine above to pick the matching line.</p>' : "");
    return '<details class="ds-ind ds-kidney"' + (hit.length || how || need ? " open" : "") + "><summary>Kidney function</summary>" + body + "</details>";
  }
  function render() {
    var out = el().querySelector(".ds-out"); if (!out || !cur) return;
    var p = patient();
    if (p.bad) { out.innerHTML = msg(esc(p.bad), true); return; }
    if (!p.ok) { out.innerHTML = msg("Enter age and weight."); return; }
    var pg = cur.pg, h = "", c = curated(p), b = blocks(p.child ? pg.paeds : pg.adult, p);
    if (D.odd(p.months, p.kg)) h += msg("Check: this weight is unusual for this age.", true);
    if (p.cm) h += '<p class="ds-facts">Body surface area ' + D.show(D.bsa(p.cm, p.kg)) + " m²</p>";
    if (p.child && pg.paeds_note && (c || b.n)) h += '<p class="ds-note">' + esc(pg.paeds_note) + "</p>";
    if (c) h += c + (b.n ? '<details class="ds-ind ds-all"><summary>All doses on this page for this patient</summary>' + b.html + "</details>" : "");
    else if (b.n) h += (b.dose ? "" : msg("The doses here are fixed, not worked out by weight.")) + b.html;
    else h += msg(p.child ? "This page has no dose for a child of this age and weight." + (pg.paeds_note ? " " + esc(pg.paeds_note) : "") : "This page has no dose for this age and weight.");
    if (p.child && p.months >= 144 && b.n) h += '<p class="ds-note">Some labels use adult doses from 12 years. Check the page.</p>';
    var keep = {}; out.querySelectorAll("details").forEach(function (d) { keep[d.className + d.querySelector("summary").textContent] = d.open; });
    out.innerHTML = h + kidneyHTML(p);
    out.querySelectorAll("details").forEach(function (d) { var k = d.className + d.querySelector("summary").textContent; if (k in keep && !d.classList.contains("ds-kidney")) d.open = keep[k]; });
  }
  global.DoseSheet = { open: open, close: close, forget: forget };
})(window);
