/* =========================================================================
   Insula Neuro Score: the dose calculator panel, one for every drug page.
   Opens from the "Dose calculator" button in the page header, so the page itself stays the same length.
   What is typed stays in this panel only: never saved, and cleared when the page is left.
   ========================================================================= */
(function (global) {
  "use strict";
  var UI = global.UI, D = global.DoseText, esc = UI.esc;
  var cur = null, P = blank(), btn = null;
  function blank() { return { who: "", age: "", ageU: "y", kg: "", cm: "", sex: "", cr: "", crU: "mg", sA: "", sS: "", sU: "mg", sV: "" }; }
  function n(v) { var x = global.Num.read(v); return isNaN(x) ? null : x; }   // "25,000" is refused: it could be 25
  function el() {
    var d = document.getElementById("dose-sheet"); if (d) return d;
    d = document.createElement("dialog"); d.id = "dose-sheet"; d.className = "alert-dialog dose-sheet"; d.setAttribute("aria-labelledby", "dose-sheet-h");
    d.addEventListener("click", function (ev) { if (ev.target === d || ev.target.closest("[data-dose-close]")) return close();
      var w = ev.target.closest("[data-ds-who]"); if (w) { P.who = w.getAttribute("data-ds-who"); render(); var x = d.querySelector('[data-ds-who="' + P.who + '"]'); if (x) x.focus(); } });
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
    // Only weight is asked for. A box is shown only on a drug that uses it.
    var m2 = am.some(function (a) { return a.of === "m2"; }), ideal = am.some(function (a) { return a.ideal; });
    cur.byWeight = am.length > 0 || !!(m.calc && m.calc.length);
    cur.kidney = (pg.renal || []).some(function (l) { return D.kidneyBands(l).length; });
    var liquid = !!(m.calc && m.calc.length) || am.some(function (a) { return a.unit !== "mL" && !a.other; });
    // Marketed strengths to pick from; "Other" opens the boxes to type one. An empty list means the drug has no liquid form.
    var S = cur.S = m.strengths || null; if (S && !S.length) liquid = false; if (S && S.length) liquid = true;
    cur.salt = m.id === "hypertonic-saline";
    var hand = '<div class="ds-hand"' + (S && P.sS !== "x" ? " hidden" : "") + '><label for="ds-sA">' + (S ? "Type the strength" : "Strength in hand, for the volume") + '</label><div class="ds-in"><input id="ds-sA" data-ds="sA" type="text" inputmode="decimal" autocomplete="off" value="' + esc(P.sA) + '">' + pick("sU", "Strength unit", [["mg", "mg"], ["micrograms", "micrograms"], ["g", "g"], ["units", "units"], ["IU", "IU"], ["mmol", "mmol"]]) +
      '<span>in</span><input id="ds-sV" data-ds="sV" type="text" inputmode="decimal" autocomplete="off" aria-label="Volume in mL" value="' + esc(P.sV) + '"><span>mL</span></div></div>';
    var strength = !liquid ? "" : S ? '<div class="ds-f ds-wide"><label for="ds-sS">Strength (optional)</label><div class="ds-in">' + pick("sS", "Strength", [["", cur.salt ? "All strengths" : "Choose, to get the volume"]].concat(S.map(function (x, k) { return [String(k), (x.f === "!" ? "Neat: " : x.f === "o" ? "Oral: " : "") + x.t]; }), cur.salt ? [] : [["x", "Other strength"]])) + "</div>" + (cur.salt ? "" : hand) + "</div>" : "";
    var names2 = [(m2 || ideal) && "height", (ideal || cur.kidney) && "sex", cur.kidney && "creatinine", liquid && !S && "strength"].filter(Boolean), title = names2.join(", ");
    var more = (m2 || ideal ? field("cm", "Height", "<span>cm</span>") : "") + (ideal || cur.kidney ? sex() : "") + (cur.kidney ? field("cr", "Creatinine", pick("crU", "Creatinine unit", [["mg", "mg/dL"], ["um", "µmol/L"]])) : "") + (liquid && !S ? '<div class="ds-f ds-wide">' + hand + "</div>" : "");
    var d = el();
    d.innerHTML = '<div class="alert-dialog-in"><div class="alert-dialog-h">' + UI.icon("calculate") + '<h2 id="dose-sheet-h">' + esc(m.name) + '</h2><button type="button" class="icon-btn" data-dose-close aria-label="Close">' + UI.icon("close") + "</button></div>" +
      '<div class="alert-dialog-body"><div class="ds-grid">' + field("kg", cur.byWeight ? "Weight" : "Weight (optional)", "<span>kg</span>") + field("age", "Age (optional)", pick("ageU", "Age unit", [["y", "years"], ["m", "months"], ["d", "days"]])) + strength + "</div>" +
      (more ? '<details class="ds-more"><summary><span>Optional: ' + title + '</span></summary><div class="ds-grid">' + more + "</div></details>" : "") +
      '<div class="ds-out" aria-live="polite"></div><p class="ds-foot">Arithmetic on the doses printed on this page. Not a prescription. Nothing you type is saved.</p></div></div>';
    render(); if (d.showModal) { try { d.showModal(); } catch (e) { d.setAttribute("open", ""); } } else d.setAttribute("open", "");
    var f = d.querySelector("#ds-kg"); if (f && cur.byWeight) f.focus();
  }
  function sex() { return '<div class="ds-f"><label for="ds-sex">Sex</label><div class="ds-in">' + pick("sex", "Sex", [["", "Choose"], ["f", "Female"], ["m", "Male"]]) + "</div></div>"; }
  function close() {
    var d = document.getElementById("dose-sheet"); if (!d || !d.hasAttribute("open")) return false;
    if (d.close) d.close(); else d.removeAttribute("open");
    if (btn && document.contains(btn)) btn.focus(); return true;
  }
  function forget() { close(); cur = null; P = blank(); var d = document.getElementById("dose-sheet"); if (d) d.innerHTML = ""; }
  function read(ev) { var k = ev.target.getAttribute && ev.target.getAttribute("data-ds"); if (!k || P[k] === ev.target.value) return; P[k] = ev.target.value; if (k === "sS") { var hb = el().querySelector(".ds-hand"); if (hb) hb.hidden = P.sS !== "x"; } render(); }  // leaving a box fires "change" again: redrawing then would swallow the tap

  /* ---- results ---- */
  function msg(t, bad) { return '<p class="ds-msg' + (bad ? " is-error" : "") + '">' + t + "</p>"; }
  function rowsHTML(rows) { return rows.map(function (r) { return '<div class="ds-row"><span>' + esc(r.label) + "</span><b>" + esc(r.value) + "</b></div>"; }).join(""); }
  function patient() {
    var a = n(P.age), kg = n(P.kg), o = { bad: "" };
    var typed = [P.kg, P.age, P.cm, P.cr].concat(!cur.S || P.sS === "x" ? [P.sA, P.sV] : []), unsure = global.Num.hintIn(typed); if (unsure) { o.bad = unsure; return o; }
    if (typed.some(function (v) { return v.trim() && n(v) == null; })) { o.bad = "Use numbers only."; return o; }
    if (kg == null && cur.byWeight) return o;
    o.months = a == null ? null : P.ageU === "y" ? a * 12 : P.ageU === "m" ? a : a / 30.4375; o.kg = kg;
    if (o.months > 1440) o.bad = "Check the age."; else if (kg != null && (kg < 0.3 || kg > 300)) o.bad = "Weight must be between 0.3 and 300 kg.";
    var cm = n(P.cm), cr = n(P.cr); o.sex = P.sex;
    if (P.cm.trim()) { if (cm == null || cm < 30 || cm > 230) o.bad = "Height must be between 30 and 230 cm."; else o.cm = cm; }
    if (P.cr.trim()) { var mg = cr == null ? null : P.crU === "mg" ? cr : cr / 88.4; if (mg == null || mg < 0.1 || mg > 25) o.bad = "Check the creatinine and its unit."; else o.cr = mg; }
    var sA = n(P.sA), sV = n(P.sV), pre = cur.S && P.sS !== "" && P.sS !== "x" ? cur.S[+P.sS] : null;
    if (pre) o.strength = { unit: pre.u, per: pre.a / pre.v, flag: pre.f, name: pre.t }; else if ((!cur.S || P.sS === "x") && sA > 0 && sV > 0) o.strength = { unit: P.sU, per: sA / sV, flag: "", name: "" };
    // age decides; then the person's own choice; then the weight (under 40 kg is taken as a child, and the panel says so)
    o.child = o.months != null ? o.months < 216 : P.who ? P.who === "child" : kg != null && kg < 40; return o.bad ? { bad: o.bad } : (o.ok = true, o);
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
      var st = usable(p.strength, cur.route, a.per === "h" || a.per === "min"), r = D.work(a, p, p.child, st, prior); prior = r.ratio == null ? null : r.ratio;
      var t = (a.who ? a.who + ": " : "") + (a.about ? a.about + " " : "") + a.text;
      if (r.need) return '<div class="ds-amt"><em>' + esc(t) + "</em>" + msg("Add " + r.need + " to work this out.") + "</div>";
      if (r.stop) return '<div class="ds-amt"><em>' + esc(t) + "</em>" + msg(esc(r.stop.charAt(0).toUpperCase() + r.stop.slice(1)) + ".") + "</div>";
      shown++; var over = D.above(a, r, caps || [], p);
      return '<div class="ds-amt">' + (am.length > 1 || a.who ? "<em>" + esc(t) + "</em>" : "") + rowsHTML(st && st.flag === "!" ? r.rows.map(function (x) { return x.label === "Volume" ? { label: NEAT, value: x.value } : x; }) : r.rows) + (r.capped ? '<div class="dose-cap">' + esc(r.capped) + "</div>" : "") + (over ? '<div class="dose-cap">Above the page maximum of ' + esc(over.text) + ": give no more than that</div>" : "") + (r.limit ? '<div class="dose-cap">Page maximum: ' + esc(r.limit) + "</div>" : "") + (r.note ? '<div class="ds-note">' + esc(r.note) + "</div>" : "") + "</div>";
    }).join("");
    return any ? '<div class="ds-line' + (shown ? " has-dose" : "") + '"><p>' + esc(line) + "</p>" + h + "</div>" : "";
  }
  /** A strength fits a line only by its own route, and a vial that must be diluted never gives a pump rate. */
  var NEAT = "Draw up, then dilute";
  function usable(st, route, rate) {
    if (!st || !st.name) return st || null;
    var oral = /\boral|by mouth|enteral|tube/i.test(route || ""), inj = /\b(IV|IM|SC|IO)\b|inject|infus|intra|deep|infiltr|rectal/i.test(route || "");
    if (st.flag === "o" ? !oral : oral && !inj) return null;
    return rate && (st.flag === "!" || st.flag === "=") ? null : st;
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
        cur.route = r.route;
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
      var k = c, st = usable(p.strength, /oral/i.test(c.concLabel || c.label) ? "Oral" : "IV", c.kind === "rate" || c.kind === "hourly"), f = st && D.convert(1, st.unit, (c.unit || "mg").replace(" PE", ""));
      if (f && c.kind !== "volume") k = Object.assign({}, c, { conc: st.per * f, concLabel: st.name || "the strength you entered", neat: st.flag === "!" });
      var r = global.DoseCalc.compute(k, p.kg), off = p.strength && k === c && c.kind !== "volume";   // the chosen strength does not suit this line: show no volume rather than one from another strength
      if (off && r.ok) r.lines = r.lines.filter(function (l) { return !/^(Volume|Pump rate)$/.test(l.label); });
      return '<div class="ds-line has-dose"><p>' + esc(c.label) + '</p><div class="ds-amt">' + (r.ok ? rowsHTML(r.lines.map(function (l) { return { label: k.neat && l.label === "Volume" ? NEAT : l.label, value: l.value.replace(/\d+(\.\d+)?/g, function (x) { return D.show(+x); }) + " " + l.unit }; })) + (r.capped ? '<div class="dose-cap">Maximum applied: ' + esc(c.max + " " + c.unit) + "</div>" : "") + (k.concLabel && !off ? '<div class="ds-note">Volume uses ' + esc(k.concLabel) + (k === c ? ". Check your vial or bag." : "") + "</div>" : "") : msg(esc(r.error))) + "</div></div>";
    }).join("");
  }
  /** Hypertonic saline: the doses are volumes, so the strength picks the matching doses. No dose at that strength: the volume with the same salt as 3%. */
  function saltHTML(p) {
    var pc = Math.round(p.strength.per * 1000) / 10, name = pc + "%", at = new RegExp("(^|[^\\d.])" + String(pc).replace(".", "\\.") + "% "), h = "";
    (p.child ? cur.pg.paeds : cur.pg.adult).forEach(function (b) {
      var x = "";
      b.routes.forEach(function (r) {
        r.lines.forEach(function (l) {
          var parts = /\d%: /.test(l) ? l.split("; ").filter(function (s) { return s.indexOf(name + ":") === 0; }) : at.test(r.route) ? [l] : /3% infusion/.test(r.route) && pc === 3 ? [l] : [];
          parts.forEach(function (s) { x += lineHTML(s.replace(name + ": ", ""), p, D.bandOf(""), false, []); });
        });
      });
      if (x) h += '<p class="ds-route"><b>' + esc(b["for"]) + "</b></p>" + x;
    });
    if (!h) {
      var lo = p.child ? 2 : 3, hi = p.child ? 5 : 3, f = function (k) { return D.show(Math.round(k * p.kg * 3 / pc)); };
      h = '<div class="ds-line has-dose"><p>No dose at this strength on this page. For raised ICP, this volume holds the same salt as 3% at ' + (lo === hi ? lo : lo + " to " + hi) + ' mL/kg:</p><div class="ds-amt">' + rowsHTML([{ label: "Volume of " + name, value: (lo === hi ? f(lo) : f(lo) + "–" + f(hi)) + " mL" }]) + '<div class="ds-note">Worked out from the salt content. Not a published dose.</div></div></div>';
    }
    return h + '<p class="ds-note">' + name + " holds " + (pc * 10 / 58.44).toFixed(2) + " mmol of sodium in each mL." + (pc > 3 ? " Central line only." : "") + "</p>";
  }
  function kidneyHTML(p) {
    var L = cur.pg.renal || []; if (!L.length) return "";
    var v = null, how = "", need = "";
    if (p.cr) {
      if (p.kg == null || p.months == null) need = "Add " + (p.kg == null ? "weight" : "age") + " to estimate kidney function.";
      else if (p.child) { if (p.months < 12) need = "The kidney estimate is not reliable under 1 year."; else if (p.cm) { v = D.schwartz(p.cm, p.cr); how = "eGFR " + D.show(v) + " mL/min/1.73 m² (bedside Schwartz)"; } else need = "Add height to estimate kidney function in a child."; }
      else if (p.sex) { v = D.crcl(p.months / 12, p.kg, p.sex, p.cr); how = "CrCl " + D.show(Math.max(v, 1)) + " mL/min (Cockcroft-Gault, actual weight)"; } else need = "Add sex to estimate creatinine clearance.";
    }
    var hit = [], rest = [], bands = 0;
    L.forEach(function (l) { var f = v == null || p.child ? "always" : D.kidneyFit(l, v); if (D.kidneyBands(l).length) bands++; if (f === "match") hit.push(l); else if (f !== "no") rest.push(l); });
    function ul(a, c) { return a.length ? '<ul class="ds-list' + (c || "") + '">' + a.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>" : ""; }
    var body = (!how && !need && bands ? '<p class="ds-note">Normal kidneys are assumed above. If not, use the matching line, or add creatinine, age and sex.</p>' : "") + (how ? '<p class="ds-kid">' + esc(how) + "</p>" : "") + (need ? msg(need) : "") + ul(hit, " is-hit") + (v != null && !p.child && bands && !hit.length ? msg("No single kidney line on this page matches this value.") : "") + ul(rest) +
      (how ? '<p class="ds-note">Not reliable while creatinine is changing quickly, or in very low or high body weight.</p>' : "");
    return '<details class="ds-ind ds-kidney"' + (hit.length || how || need ? " open" : "") + "><summary>" + (bands && !how && !need ? "If kidney function is reduced" : "Kidney function") + "</summary>" + body + "</details>";
  }
  function render() {
    var out = el().querySelector(".ds-out"); if (!out || !cur) return;
    var p = patient();
    if (p.bad) { out.innerHTML = msg(esc(p.bad), true); return; }
    if (!p.ok) { out.innerHTML = msg("Enter the weight."); return; }
    var pg = cur.pg, h = "", c = curated(p), b = blocks(p.child ? pg.paeds : pg.adult, p);
    h += '<div class="segmented ds-who" role="group" aria-label="Whose doses">' + [["adult", "Adult"], ["child", "Child"]].map(function (x) { return '<button type="button" data-ds-who="' + x[0] + '" aria-pressed="' + ((x[0] === "child") === p.child) + '"' + (p.months != null ? " disabled" : "") + ">" + x[1] + "</button>"; }).join("") + "</div>";
    var norm = p.cr ? "" : "ormal kidneys assumed.", as;
    if (p.months != null) as = norm && "N" + norm;
    else if (p.child) as = (P.who ? "" : "Under 40 kg, so children's doses are shown. ") + (norm && "N" + norm + " ") + "Add age to narrow the list.";
    else as = norm ? "Adult with n" + norm : "Adult assumed.";
    if (as) h += '<p class="ds-note">' + as + "</p>";
    if (p.months != null && p.kg != null && D.odd(p.months, p.kg)) h += msg("Check: this weight is unusual for this age.", true);
    if (p.cm && p.kg != null) h += '<p class="ds-facts">Body surface area ' + D.show(D.bsa(p.cm, p.kg)) + " m²</p>";
    if (p.child && pg.paeds_note && (c || b.n)) h += '<p class="ds-note">' + esc(pg.paeds_note) + "</p>";
    if (cur.salt && p.strength) h += saltHTML(p);
    else if (c) h += c + (b.n ? '<details class="ds-ind ds-all"><summary>All doses on this page for this patient</summary>' + b.html + "</details>" : "");
    else if (b.n) h += (b.dose ? "" : msg("The doses here are fixed, not worked out by weight.")) + b.html;
    else h += msg(p.child ? "This page has no dose for this child." + (pg.paeds_note ? " " + esc(pg.paeds_note) : "") : "This page has no dose for this age and weight.");
    if (p.child && p.months >= 144 && b.n) h += '<p class="ds-note">Some labels use adult doses from 12 years. Check the page.</p>';
    if (p.strength && !cur.salt && !/>(?:Volume|Pump rate|Draw up, then dilute)</.test(h)) h = h.replace("</div>", '</div><p class="ds-msg">This strength does not fit the doses for this patient. Choose another, or check the route.</p>');
    var keep = {}; out.querySelectorAll("details").forEach(function (d) { keep[d.className + d.querySelector("summary").textContent] = d.open; });
    out.innerHTML = h + kidneyHTML(p);
    out.querySelectorAll("details").forEach(function (d) { var k = d.className + d.querySelector("summary").textContent; if (k in keep && !d.classList.contains("ds-kidney")) d.open = keep[k]; });
  }
  global.DoseSheet = { open: open, close: close, forget: forget };
})(window);
