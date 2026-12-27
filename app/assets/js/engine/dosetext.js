/* =========================================================================
   Insula Neuro Score: dose calculator engine for every drug page.
   It reads the dosing lines already printed on the page and works out what they mean for one patient.
   It never adds a dose: every figure comes from a per-kg or per-m2 amount in a line, and the line is shown with it.
   Pure functions; nothing is stored. Browser: window.DoseText. Node tests: module.exports.
   ========================================================================= */
(function (root) {
  "use strict";
  var N = "(\\d[\\d,]*(?:\\.\\d+)?)";
  var UNIT = "(micrograms?|mcg|mg|g|units?|IU|mmol|mL)";
  var AMT = new RegExp(N + "(?:\\s*(?:to|–|-)\\s*" + N + ")?\\s*" + UNIT + "(?:\\s*/\\s*|\\s+per\\s+)(kg|m²|m2)(?![a-z])" +
    "(\\s*/\\s*(?:hour|h|minute|min|day)\\b|\\s+(?:a|per)\\s+day\\b|\\s+an\\s+hour\\b|\\s+(?:in|per)\\s+24\\s+hours\\b)?", "gi");
  var PAIR = new RegExp(N + "\\s*mg/" + N + "\\s*mg per kg", "i");                       // co-amoxiclav: 25 mg/5 mg per kg
  // A number in one of these sentences is a trigger, a trial result or a warning, not a dose to give
  var NOT_DOSE = /noradrenaline (is|reaches)|not recommended routinely|was tolerated in|seconds of profound|has been used|potassium runs above|is not enough/i;
  var OTHERS = ["trimethoprim", "sulfamethoxazole", "artemether", "quinine", "sulfadoxine", "primaquine", "ethionamide", "immunoglobulin"];
  function num(s) { return s == null ? null : parseFloat(String(s).replace(/,/g, "")); }
  function unitOf(u) { u = u.toLowerCase(); return u === "mcg" || /^microgram/.test(u) ? "micrograms" : /^unit/.test(u) ? "units" : u === "iu" ? "IU" : u === "ml" ? "mL" : u; }
  var MASS = { micrograms: 0.001, mg: 1, g: 1000 };
  function family(u) { return MASS[u] ? "mass" : u === "IU" || u === "units" ? "units" : u; }
  function convert(v, from, to) { return from === to ? v : MASS[from] && MASS[to] ? v * MASS[from] / MASS[to] : family(from) === family(to) ? v : null; }

  /* ---- how often ---- */
  var WORDS = { once: 1, twice: 2, "three times": 3, "four times": 4 };
  function freq(s) {
    s = s.replace(/\b(two|three|four)( (?:equal |divided )*doses)/gi, function (x, w, d) { return { two: 2, three: 3, four: 4 }[w.toLowerCase()] + d; });
    var m = /\b(?:in|as) (\d)(?: (?:to|or) (\d))?(?: (?:equal|divided|or more))* doses?\b/i.exec(s);
    if (m) return [num(m[1]), num(m[2] || m[1])];
    m = /\bevery (\d+)(?: (?:to|or) (\d+))? hours?\b/i.exec(s) || /\b(\d+)(?: to (\d+))?-hourly\b/i.exec(s);
    if (m) return [24 / num(m[2] || m[1]), 24 / num(m[1])];
    m = /\b(three or four|two or three) times (?:daily|a day)/i.exec(s);
    if (m) return /^three/i.test(m[1]) ? [3, 4] : [2, 3];
    m = /\b(once|twice|three times|four times)(?: a| per)? ?(?:daily|day)\b/i.exec(s);
    return m ? [WORDS[m[1].toLowerCase()], WORDS[m[1].toLowerCase()]] : null;
  }
  /* ---- the page's own maximum ---- */
  var CAP = new RegExp("(?:maximum|not above|not over|capped at|no more than|not more than|up to)(?: (?:of|total|single|adult|dose|load|daily|usual|initial|about))* " + N + "\\s*" + UNIT + "(?!\\s*/\\s*(?:kg|m²|m2|min|h))(?!\\s+(?:to|or)\\b)(\\s*/\\s*day|\\s+(?:a|per)\\s+day|\\s+daily|\\s+in 24 hours)?(\\s+(?:a|per)\\s+(?:dose|injection|session|infusion))?", "i");
  var WHICH = new RegExp("^\\s*or " + N + "\\s*" + UNIT + "(\\s*/\\s*day|\\s+daily|\\s+a day)?(?=$|[,;.)\\s])", "i");
  function capIn(s, isLimit) {
    var w = isLimit ? WHICH.exec(s) : null;
    if (w) return { v: num(w[1]), unit: unitOf(w[2]), per: w[3] ? "day" : "" };
    var inf = /(\d+) mg per infusion if/i.exec(s); if (inf) return { v: num(inf[1]), unit: "mg", per: "dose" };
    var m = CAP.exec(s); if (!m) return null;
    if (/daily maximum/i.test(s.slice(Math.max(0, m.index - 6), m.index + 8))) return { v: num(m[1]), unit: unitOf(m[2]), per: "day" };
    return { v: num(m[1]), unit: unitOf(m[2]), per: m[3] ? "day" : m[4] ? "dose" : "" };
  }

  /* ---- who the line is for: ages in months, weights in kg, [from, below) ---- */
  var MON = { day: 1 / 30.4375, week: 7 / 30.4375, month: 1, year: 12 };
  function u1(u) { return u ? u.toLowerCase().replace(/s$/, "") : ""; }
  function bandOf(s) {
    var b = { a0: 0, a1: Infinity, k0: 0, k1: Infinity, known: false }, t = " " + s + " ", m;
    function age(lo, hi) { b.a0 = Math.max(b.a0, lo); b.a1 = Math.min(b.a1, hi); b.known = true; }
    function kg(lo, hi) { b.k0 = Math.max(b.k0, lo); b.k1 = Math.min(b.k1, hi); b.known = true; }
    // weights first, then removed so their numbers are not read as ages
    t = t.replace(/(\d+(?:\.\d+)?)(?: kg)? to (under |below )?(\d+(?:\.\d+)?) kg/gi, function (x, a, un, c) { kg(+a, un ? +c : +c + 0.001); return " "; });
    t = t.replace(/(?:under|below|less than) (\d+(?:\.\d+)?) kg/gi, function (x, a) { kg(0, +a); return " "; });
    t = t.replace(/(\d+(?:\.\d+)?) kg or less|up to (\d+(?:\.\d+)?) kg/gi, function (x, a, c) { kg(0, +(a || c) + 0.001); return " "; });
    t = t.replace(/(\d+(?:\.\d+)?) kg (?:or more|and over|and above|or over)/gi, function (x, a) { kg(+a, Infinity); return " "; });
    t = t.replace(/over (\d+(?:\.\d+)?) kg/gi, function (x, a) { kg(+a + 0.001, Infinity); return " "; });
    var nb = (/neonat|newborn|preterm/i.test(t) || /^\s*term\s*$/i.test(t)) && !/neonates? or (?:young )?infants?|neonat.*child/i.test(t);
    if (nb || /gestation|postmenstrual/i.test(t)) t = t.replace(/\d+(?: to \d+)? weeks(?! old)[^,;:)]*/gi, " ");   // weeks of gestation, not of age
    if (nb) age(0, 29 / 30.4375);
    t = t.replace(/(birth|\d+)(?: (day|week|month|year)s?)? to (under |below |less than )?(\d+) (day|week|month|year)s?/gi, function (x, a, ua, un, c, uc) {
      var hu = MON[u1(uc)], lu = MON[u1(ua) || u1(uc)];
      age(/birth/i.test(a) ? 0 : +a * lu, un ? +c * hu : (+c + 1) * hu); return " ";
    });
    t = t.replace(/\bage[sd]? (\d+) to (\d+)\b/gi, function (x, a, c) { age(+a * 12, (+c + 1) * 12); return " "; });
    t = t.replace(/\bage[sd]? (\d+)(?: years?)? (?:and|or) (over|older|above|under)\b/gi, function (x, a, w) { if (/under/i.test(w)) age(0, (+a + 1) * 12); else age(+a * 12, Infinity); return " "; });
    t = t.replace(/(\d+) (day|week|month|year)s? (?:and|or) (?:over|older|above|more)\b/gi, function (x, a, u) { age(+a * MON[u1(u)], Infinity); return " "; });
    t = t.replace(/\b(?:under|below|less than) (\d+) (day|week|month|year)s?\b/gi, function (x, a, u) { age(0, +a * MON[u1(u)]); return " "; });
    t = t.replace(/\bup to (\d+) (day|week|month|year)s?\b/gi, function (x, a, u) { age(0, (+a + 1) * MON[u1(u)]); return " "; });
    t = t.replace(/\b(?:over|from|from age|above) (\d+) (day|week|month|year)s?\b/gi, function (x, a, u) { age(+a * MON[u1(u)], Infinity); return " "; });
    t = t.replace(/\bfrom age (\d+)\b/gi, function (x, a) { age(+a * 12, Infinity); return " "; });
    if (/^\s*infants\b/i.test(t) && !/children/i.test(t) && b.a1 === Infinity) age(0, 12);
    else if (/^\s*infants and children/i.test(t)) age(1, Infinity);
    if (b.a0 >= b.a1 || b.k0 >= b.k1) return { a0: 0, a1: Infinity, k0: 0, k1: Infinity, known: false };   // two bands in one heading: show it and let the reader choose
    return b;
  }
  function both(x, y) { return { a0: Math.max(x.a0, y.a0), a1: Math.min(x.a1, y.a1), k0: Math.max(x.k0, y.k0), k1: Math.min(x.k1, y.k1), known: x.known || y.known }; }
  /** Age unknown (months null): an adult fits any age; a child fits a band if this weight is believable somewhere in it. */
  function ageFits(b, p) {
    if (p.months != null) return p.months >= b.a0 - 1e-6 && p.months < b.a1;
    if (!p.child || p.kg == null) return true;
    for (var i = 0; i <= 216; i++) { var m = i === 0 ? 0.5 : Math.min(i, 215.9); if (m >= b.a0 && m < b.a1 && !odd(m, p.kg)) return true; }
    return b.a1 <= 1 && !odd(0.5, p.kg);
  }
  function fits(b, p) { return ageFits(b, p) && (p.kg == null || p.kg >= b.k0 && p.kg < b.k1); }
  /* The words in front of an amount that say who it is for: "Under 40 kg: ", "3 to 6 months: " */
  function lead(line, at) {
    var part = line.slice(0, at), k = part.lastIndexOf(";"); if (k >= 0 && part.slice(k).indexOf(":") >= 0) part = part.slice(k + 1);
    var c = part.indexOf(":"); return c >= 0 ? part.slice(0, c) : "";
  }

  /** parse(line) -> [{text, lo, hi, unit, of: "kg"|"m2", per: "dose"|"day"|"h"|"min", n:[lo,hi]|null, cap, band, ideal, about}] */
  function parse(line, names) {
    if (NOT_DOSE.test(line)) return [];
    var out = [], m, all = freq(line), pr = PAIR.exec(line), i;
    if (pr) {
      return [1, 2].map(function (k) { return { text: k === 1 ? pr[0] : "", at: pr.index, lo: num(pr[k]), hi: num(pr[k]), unit: "mg", of: "kg", per: "dose", n: all, cap: null, band: bandOf(lead(line, pr.index)), about: k === 1 ? "amoxicillin" : "clavulanate", other: true }; });
    }
    AMT.lastIndex = 0;
    while ((m = AMT.exec(line))) {
      var s = (m[5] || "").toLowerCase();
      out.push({ text: m[0].trim(), at: m.index, end: m.index + m[0].length, lo: num(m[1]), hi: num(m[2] || m[1]), unit: unitOf(m[3]), of: /kg/i.test(m[4]) ? "kg" : "m2",
        per: /min/.test(s) ? "min" : /day|24/.test(s) ? "day" : /h/.test(s) ? "h" : "dose" });
    }
    out.forEach(function (a, k) {
      var before = line.slice(k ? out[k - 1].end : 0, a.at), tail = line.slice(a.end, k + 1 < out.length ? out[k + 1].at : line.length);
      a.least = /(not less than|at least|minimum)\s*$/i.test(before);
      a.limit = /(maximum [^;]*and|limit total to|maximum|no more than|not above|limit|lower of|up to|below about)\s*(?:(?:of|the|single|dose|total|daily|cumulative|initial|about|load|usual|bolus)\s*)*$/i.test(before);
      a.cap = capIn(tail, a.limit); a.n = freq(tail);
      if (!a.n && (a.per === "day" || a.cap && a.cap.per === "day") && out.length <= 2) a.n = freq(line.slice(a.end));
      a.band = bandOf(lead(line, a.at));
      a.ideal = /ideal body weight/i.test(line) ? "ideal" : /lean (?:body )?weight/i.test(line) ? "lean" : "";
      var r = /^\s*\(\s*(?:range )?(\d+(?:\.\d+)?) to (\d+(?:\.\d+)?)\s*\)/.exec(tail); if (r) a.range = [num(r[1]), num(r[2])];
      // "with sulfadoxine 25 mg/kg": the amount belongs to the drug named just before it
      var o = OTHERS.concat(names || []).filter(function (x) { var w = before.toLowerCase().replace(/\s+(?:about|iv|dose)\s*$/, "").trim(); return x.length > 3 && w.slice(-x.length) === x; })[0]; a.other = !!o; a.about = o || "";
      // "300 mg (5 mg/kg)": the fixed dose is the dose, the per-kg figure only explains it
      a.equiv = /\d\s*(?:mg|g|micrograms|units)(?:\/h)?(?: (?:once|twice|three times|four times) daily)?\s*\((?:about )?\s*$/i.test(line.slice(0, a.at));
      a.who = lead(line, a.at).trim();
    });
    // one maximum in the line covers every amount of the same kind that has none of its own
    var caps = out.filter(function (a) { return a.cap; });
    var h = out.length ? line.slice(0, out[0].at) : "", hc = capIn(h) || (function () { var x = new RegExp("maximum " + N + "\\s*" + UNIT + " or $", "i").exec(h); return x ? { v: num(x[1]), unit: unitOf(x[2]), per: "" } : null; })();
    out.forEach(function (a) {
      if (a.cap || a.per === "h" || a.per === "min" || a.other) return;
      if (hc && !/per dose|a dose/.test(h)) { a.cap = hc; if (/maximum/i.test(h)) a.limit = true; return; }
      if (caps.length !== 1 || a.limit || caps[0].other !== a.other || caps[0].about !== a.about) return;
      if (a.at > caps[0].at && /then|minimum/i.test(line.slice(caps[0].end, a.at))) return;   // a later step does not inherit the first step's maximum
      a.cap = caps[0].cap;
    });
    out.forEach(function (a, k) { if (a.unit === "mL" && k && out[k - 1].unit !== "mL" && /\(\s*$/.test(line.slice(out[k - 1].end, a.at))) a.same = k - 1; if (a.unit === "mL" && !a.same && a.same !== 0) a.cap = a.cap && a.cap.unit === "mL" ? a.cap : null; });
    return out;
  }

  /* ---- patient ---- */
  function bsa(cm, kg) { return Math.sqrt(cm * kg / 3600); }                                     // Mosteller
  function bsaChild(kg) { return (4 * kg + 7) / (kg + 90); }                                      // weight only, children
  function ideal(cm, sex) { return cm >= 152 ? (sex === "f" ? 45.5 : 50) + 2.3 * (cm / 2.54 - 60) : null; }   // Devine
  function crcl(years, kg, sex, mgdl) { return (140 - years) * kg / (72 * mgdl) * (sex === "f" ? 0.85 : 1); }  // Cockcroft-Gault
  function schwartz(cm, mgdl) { return 0.413 * cm / mgdl; }                                       // bedside Schwartz

  function nice(v) { var a = Math.abs(v), d = a >= 100 ? 0 : a >= 10 ? 1 : a >= 1 ? 2 : 3, f = Math.pow(10, d); return Math.round(v * f) / f; }
  function show(v) { var s = String(nice(v)), p = s.split("."); if (+p[0] >= 1000) p[0] = p[0].replace(/\B(?=(\d{3})+$)/g, ","); return p.join("."); }
  function span(lo, hi) { return show(lo) === show(hi) ? show(lo) : show(lo) + "–" + show(hi); }
  function tidy(lo, hi, u) { if (u === "micrograms" && hi >= 1000) return [lo / 1000, hi / 1000, "mg"]; if (u === "mg" && hi >= 10000) return [lo / 1000, hi / 1000, "g"]; if (u === "g" && hi < 1) return [lo * 1000, hi * 1000, "mg"]; return [lo, hi, u]; }
  function txt(lo, hi, u) { var t = tidy(lo, hi, u); return span(t[0], t[1]) + " " + t[2]; }

  /** work(amount, patient, child, strength) -> {rows:[{label,value}], capped, need, stop} */
  function work(a, p, child, strength, prior) {
    var base = p.kg, r = { rows: [], capped: "", note: "", limit: "" };
    if (a.of === "m2") { if (p.cm) base = bsa(p.cm, p.kg);
      else { base = child ? bsaChild(p.kg) : bsa(165, p.kg); r.note = "Estimate from weight" + (child ? "" : " and an assumed height of 165 cm") + " (" + show(base) + " m²). Add height for the exact dose"; } }
    else if (a.ideal && child) r.note = "The page asks for " + a.ideal + " weight; actual weight is used here";
    else if (a.ideal) {
      var iw = p.cm && p.sex ? ideal(p.cm, p.sex) : null;
      if (iw != null) base = Math.min(p.kg, iw);
      r.note = !p.cm || !p.sex ? "The page asks for " + a.ideal + " weight. Actual weight is used here, which is too high if overweight: add height and sex" : iw == null ? "Actual weight used (ideal weight is not defined below 152 cm)" : "Ideal weight used: " + show(base) + " kg" + (a.ideal === "lean" ? " (stands in for lean weight)" : "");
    }
    if (child && a.of === "kg" && p.kg >= 50 && !a.cap && a.band.k0 < 50 && a.band.a0 < 144 && !a.teen && !a.limit) return { stop: "50 kg or more and no maximum on this line: use the adult dose" };
    var lo = a.lo * base, hi = a.hi * base, n = a.n, k = 1;
    if (a.same != null && prior) { lo *= prior; hi *= prior; }
    else if (a.cap) {
      var c = convert(a.cap.v, a.cap.unit, a.unit);
      if (c != null) {
        var per = a.cap.per || a.per;
        if (per === "day" && a.per === "dose") { if (n) c = c / n[1]; else { r.limit = show(a.cap.v) + " " + a.cap.unit + " a day"; c = null; } }
        else if (per === "dose" && a.per === "day") { if (n) c = c * n[0]; else { r.limit = show(a.cap.v) + " " + a.cap.unit + " a dose"; c = null; } }
        else if (a.per === "h" || a.per === "min") c = null;
        if (c != null && hi > c) { k = lo > c ? c / lo : 1; lo = Math.min(lo, c); hi = c; r.capped = "Maximum applied: " + show(a.cap.v) + " " + a.cap.unit + (a.cap.per === "day" ? " a day" : a.cap.per === "dose" ? " a dose" : ""); }
      }
    }
    r.ratio = k; r.lo = lo; r.hi = hi;
    function vol(x, y, u, suffix) {
      if (!strength || a.other || u === "mL") return; var f = convert(1, u, strength.unit); if (f == null) return;
      r.rows.push({ label: suffix ? "Pump rate" : "Volume", value: span(x * f / strength.per, y * f / strength.per) + (suffix || " mL") });
    }
    if (a.per === "min") { r.rows.push({ label: "Rate", value: txt(lo, hi, a.unit) + "/min" }); r.rows.push({ label: "Per hour", value: txt(lo * 60, hi * 60, a.unit) + "/h" }); vol(lo * 60, hi * 60, a.unit, " mL/h"); }
    else if (a.per === "h") { r.rows.push({ label: "Rate", value: txt(lo, hi, a.unit) + "/h" }); vol(lo, hi, a.unit, " mL/h"); }
    else if (a.per === "day") {
      r.rows.push({ label: a.limit ? "Not more than, in 24 h" : a.least ? "At least, in 24 h" : "In 24 hours", value: txt(lo, hi, a.unit) });
      if (n && n[1] > 1 && !a.limit) { r.rows.push({ label: "Each dose" + (n[0] === n[1] ? " (" + show(n[0]) + " a day)" : " (" + show(n[0]) + "–" + show(n[1]) + " a day)"), value: txt(lo / n[1], hi / n[0], a.unit) }); vol(lo / n[1], hi / n[0], a.unit); }
      else vol(lo, hi, a.unit);
    } else { r.rows.push({ label: a.limit ? "Not more than" : a.least ? "At least" : "Dose", value: txt(lo, hi, a.unit) }); vol(lo, hi, a.unit); }
    if (a.range && !a.capped) { var g0 = a.range[0] * base, g1 = a.range[1] * base, cc = a.cap ? convert(a.cap.v, a.cap.unit, a.unit) : null; if (cc != null) { g0 = Math.min(g0, cc); g1 = Math.min(g1, cc); } r.rows.push({ label: "Range", value: txt(g0, g1, a.unit) }); }
    return r;
  }

  /** A maximum printed on another line of the same block: [{v, unit, per, line, band}] */
  var CAPS = new RegExp("(maximum|not above|not over|no more than|not more than|do not exceed|up to|limit)[^;.]*", "i");
  function blockCaps(lines) {
    var out = [];
    lines.forEach(function (l) {
      if (!CAPS.test(l) || /later doses/i.test(l) || /mg\/min|mL\/h|mg an hour|per minute|mmol\/L|for up to \d+ days?\b(?!.*maximum)/i.test(l) && !/maximum/i.test(l)) return;
      var re = new RegExp(N + "\\s*" + UNIT + "(?!\\s*/\\s*(?:kg|m²|m2|min|h|mL|L|dL)|\\s+(?:per|a) minute)(\\s*/\\s*day|\\s+(?:a|per)\\s+day|\\s+daily|\\s+in (?:any )?24 hours)?", "gi"), m;
      var at = l.search(/maximum|not above|not over|no more than|not more than|do not exceed|up to|limit/i), tail = l.slice(at), base = at;
      while ((m = re.exec(tail))) {
        var after = tail.slice(m.index + m[0].length).split(/[;,]/)[0], pre = l.slice(0, base + m.index).split(/[;,]/).pop();
        out.push({ v: num(m[1]), unit: unitOf(m[2]), per: m[3] || /daily (?:maximum|limit)|day/i.test(pre) ? "day" : "", line: l, band: /older people|elderly/i.test(l) ? both(bandOf("65 years and over"), bandOf("")) : both(bandOf(pre), bandOf(after)) });
      }
    });
    return out;
  }
  /** The stated maximum that a result goes above, if there is one for this patient */
  function above(a, r, caps, p) {
    var hit = null;
    if (a.per === "h" || a.per === "min" || a.other || a.limit) return null;
    caps.forEach(function (c) {
      if (!fits(c.band, p) || p.months == null && !p.child && c.band.a0 >= 216) return; var v = convert(c.v, c.unit, a.unit); if (v == null) return;
      var x = c.per === "day" ? (a.per === "day" ? r.hi : r.hi * (a.n ? a.n[1] : 1)) : a.per === "day" ? (a.n ? r.hi / a.n[0] : 0) : r.hi;
      if (x > v * 1.001 && (!hit || v < hit.vv)) hit = { vv: v, line: c.line, text: show(c.v) + " " + c.unit + (c.per === "day" ? " a day" : "") };
    });
    return hit;
  }

  /* ---- kidney lines ---- */
  var K = /(?:(?:CrCl|e?GFR|clearance)[^.;:\d]{0,14}?)?(under|below|above|over|at)?\s*(\d+(?:\.\d+)?)(?: to (\d+(?:\.\d+)?))?(?: mL\/min(?:\/1\.73 m2)?)?( or (?:less|below|more))?/gi;
  function kidneyBands(line) {
    var out = [], m; K.lastIndex = 0;
    while ((m = K.exec(line))) {
      if (!/CrCl|GFR|clearance/i.test(m[0]) && !/mL\/min/.test(m[0])) continue;
      if (/^\s*(mg|g\b|\/kg|mL\/min\/kg)/.test(line.slice(m.index + m[0].length)) || /mL\/min\/kg/.test(line)) continue;
      var a = +m[2], b = m[3] ? +m[3] : null, w = (m[1] || "").toLowerCase(), t = m[4] || "";
      if (b != null) out.push([a, b]); else if (/under|below/.test(w)) out.push([0, a - 0.001]); else if (/above|over/.test(w)) out.push([a + 0.001, Infinity]);
      else if (/less|below/.test(t)) out.push([0, a]); else if (/more/.test(t)) out.push([a, Infinity]);
    }
    return out;
  }
  function kidneyFit(line, value) { var b = kidneyBands(line), v = Math.round(value); if (b.length !== 1) return b.length ? "compare" : "always"; return v >= b[0][0] && v <= b[0][1] ? "match" : "no"; }

  /* A weight that does not suit the age is usually a typing slip */
  function odd(months, kg) {
    if (months >= 216) return kg < 30 || kg > 200;
    var y = months / 12, e = months < 1 ? 3.3 : months < 12 ? (months + 9) / 2 : y < 6 ? 2 * (y + 4) : 3 * y + 7;
    return kg < e * 0.5 || kg > e * 2.2;
  }
  var api = { convert: convert, parse: parse, work: work, bandOf: bandOf, both: both, fits: fits, freq: freq, bsa: bsa, bsaChild: bsaChild, ideal: ideal, crcl: crcl, schwartz: schwartz, kidneyBands: kidneyBands, kidneyFit: kidneyFit, odd: odd, show: show, lead: lead, blockCaps: blockCaps, above: above };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.DoseText = api;
})(typeof window !== "undefined" ? window : this);
