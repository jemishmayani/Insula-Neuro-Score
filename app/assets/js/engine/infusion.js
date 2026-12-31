/* =========================================================================
   Insula Neuro Score — infusion arithmetic.
   Everything is worked in one base unit per kind: micrograms for mass, units for units, mmol for mmol, and per hour.
   rate():  dose → mL/h.   dose():  mL/h → dose.   check():  the same sum done the other way round, step by step, with no
   shared code, so a slip in one path shows up as a disagreement.
   Pure functions; nothing is stored. Works in the browser (window.InfusionCalc) and in Node tests.
   ========================================================================= */
(function (root) {
  "use strict";
  var AMOUNT = { "micrograms": ["mass", 1], "mg": ["mass", 1000], "g": ["mass", 1000000], "nanograms": ["mass", 0.001], "units": ["units", 1], "mmol": ["mmol", 1] };
  var DOSE_UNITS = ["micrograms/kg/min", "micrograms/kg/h", "mg/kg/h", "micrograms/min", "micrograms/h", "mg/min", "mg/h", "units/kg/h", "units/min", "units/h", "mmol/h"];

  var Num = typeof module !== "undefined" && module.exports ? require("./number.js") : root.Num, num = Num.read;
  function unit(u) {
    var p = String(u).split("/"), a = AMOUNT[p[0]]; if (!a) return null;
    var perKg = p.indexOf("kg") > 0, t = p[p.length - 1]; if (t !== "min" && t !== "h") return null;
    return { kind: a[0], f: a[1], perKg: perKg, perHour: t === "min" ? 60 : 1 };
  }
  function kindOf(u) { return AMOUNT[u] ? AMOUNT[u][0] : null; }
  function sameKind(doseUnit, amountUnit) { var u = unit(doseUnit); return !!u && u.kind === kindOf(amountUnit); }
  /** base amount per mL */
  function conc(m) { var a = num(m.amount), v = num(m.volume); return a > 0 && v > 0 && AMOUNT[m.unit] ? a * AMOUNT[m.unit][1] / v : NaN; }
  function err(m) { return { ok: false, error: m }; }
  function ready(o, u) {
    if (!u) return "Choose the dose unit";
    if (!sameKind(o.doseUnit, o.mix.unit)) return "The dose is in " + String(o.doseUnit).split("/")[0] + " and the syringe is in " + o.mix.unit + ". Use the same kind of unit for both.";
    if (!(conc(o.mix) > 0)) return "Enter how much drug is in the syringe or bag, and its final volume";
    if (u.perKg) { var kg = num(o.kg); if (!(kg > 0)) return "Enter the weight in kg"; if (kg < 0.3 || kg > 300) return "Weight must be between 0.3 and 300 kg"; }
    return null;
  }
  function rate(o) {   // {dose, doseUnit, kg, mix}
    var u = unit(o.doseUnit), e = ready(o, u); if (e) return err(e);
    var d = num(o.dose); if (!(d > 0)) return err("Enter the dose");
    var perHour = d * u.f * u.perHour * (u.perKg ? num(o.kg) : 1);
    return { ok: true, mlh: perHour / conc(o.mix), perHour: perHour, conc: conc(o.mix) };
  }
  function dose(o) {   // {mlh, doseUnit, kg, mix}
    var u = unit(o.doseUnit), e = ready(o, u); if (e) return err(e);
    var r = num(o.mlh); if (!(r > 0)) return err("Enter the pump rate");
    var perHour = r * conc(o.mix);
    return { ok: true, dose: perHour / (u.f * u.perHour * (u.perKg ? num(o.kg) : 1)), perHour: perHour, conc: conc(o.mix) };
  }
  function convert(v, from, to, kg) {
    var a = unit(from), b = unit(to); v = num(v);
    if (!a || !b || a.kind !== b.kind || !(v >= 0)) return NaN;
    if ((a.perKg || b.perKg) && a.perKg !== b.perKg && !(num(kg) > 0)) return NaN;
    var base = v * a.f * a.perHour * (a.perKg && !b.perKg ? num(kg) : 1);
    return base / (b.f * b.perHour * (b.perKg && !a.perKg ? num(kg) : 1));
  }
  /** The reverse sum, written out in the steps a second person would take on paper. Returns the dose it arrives at and the steps. */
  function check(o, mlh) {
    var a = num(o.mix.amount), v = num(o.mix.volume), parts = o.doseUnit.split("/"), want = parts[0], steps = [], x = mlh * a / v, unitNow = o.mix.unit;
    steps.push(fmt(mlh) + " mL/h × " + fmt(a) + " " + unitNow + " ÷ " + fmt(v) + " mL = " + fmt(x) + " " + unitNow + "/h");
    var ladder = ["g", "mg", "micrograms", "nanograms"], i = ladder.indexOf(unitNow), j = ladder.indexOf(want);
    if (i >= 0 && j >= 0 && i !== j) { while (i < j) { x *= 1000; i++; } while (i > j) { x /= 1000; i--; } unitNow = want; steps.push("= " + fmt(x) + " " + unitNow + "/h"); }
    if (parts[parts.length - 1] === "min") { x /= 60; steps.push("÷ 60 = " + fmt(x) + " " + unitNow + "/min"); }
    if (parts.indexOf("kg") > 0) { x /= num(o.kg); steps.push("÷ " + fmt(num(o.kg)) + " kg = " + fmt(x) + " " + o.doseUnit); }
    return { dose: x, steps: steps };
  }
  function agrees(a, b) { return a > 0 && b > 0 && Math.abs(a - b) / b < 0.001; }
  /** An amount written in another unit of the same kind, one step of 1000 at a time as on paper (kept apart from the sums above). */
  function step(x, from, to) {
    var ladder = ["g", "mg", "micrograms", "nanograms"], i = ladder.indexOf(from), j = ladder.indexOf(to); if (i < 0 || j < 0) return from === to ? x : NaN;
    while (i < j) { x *= 1000; i++; } while (i > j) { x /= 1000; i--; } return x;
  }
  /** Does the volume drawn up hold the amount that was asked for? {held: amount in it, unit, ok} */
  function checkPrepare(o, draw) { var x = step(draw * num(o.stock.amount) / num(o.stock.volume), o.stock.unit, o.unit); return { held: x, unit: o.unit, ok: agrees(x, num(o.amount)) }; }
  /** Does the loading volume hold the dose that was asked for, or the maximum where that is lower? */
  function checkLoad(o, ml) { var x = step(ml * num(o.mix.amount) / num(o.mix.volume), o.mix.unit, o.unit), want = num(o.dose) * (o.perKg ? num(o.kg) : 1), max = num(o.max); if (max > 0 && want > max) want = max; return { held: x, unit: o.unit, ok: agrees(x, want) }; }
  /** Dilution: what to draw from the ampoule and what to add. */
  function prepare(o) {   // {amount, unit, volume, stock: {amount, unit, volume}}
    var want = num(o.amount), v = num(o.volume), s = o.stock || {};
    if (!(want > 0) || !AMOUNT[o.unit]) return err("Enter how much drug you want in the syringe");
    if (!(v > 0)) return err("Enter the final volume");
    if (kindOf(o.unit) !== kindOf(s.unit)) return err("The ampoule and the syringe must use the same kind of unit");
    var c = conc(s); if (!(c > 0)) return err("Enter what one ampoule or vial contains");
    var base = want * AMOUNT[o.unit][1], draw = base / c;
    if (draw > v * 1.0001) return err("The drug alone would be " + fmt(draw) + " mL, more than the " + fmt(v) + " mL final volume. Use a stronger ampoule, less drug or a larger volume.");
    return { ok: true, draw: draw, diluent: Math.max(0, v - draw), ampoules: draw / num(s.volume), conc: base / v };
  }
  /** A loading dose: amount, volume and pump rate. */
  function load(o) {   // {dose, unit, perKg, kg, max, mix, minutes}
    var d = num(o.dose), kg = num(o.kg), m = num(o.minutes); if (!(d > 0) || !AMOUNT[o.unit]) return err("Enter the loading dose");
    if (o.perKg && !(kg > 0)) return err("Enter the weight in kg");
    if (o.perKg && (kg < 0.3 || kg > 300)) return err("Weight must be between 0.3 and 300 kg");
    if (String(o.max == null ? "" : o.max).trim() && !(num(o.max) > 0)) return err(Num.hint(o.max) || "Check the maximum: use numbers only, or leave it empty");
    if (kindOf(o.unit) !== kindOf(o.mix.unit)) return err("The dose and the syringe must use the same kind of unit");
    var c = conc(o.mix); if (!(c > 0)) return err("Enter how much drug is in the syringe or bag, and its final volume");
    var total = d * (o.perKg ? kg : 1), capped = false; if (num(o.max) > 0 && total > num(o.max)) { total = num(o.max); capped = true; }
    var ml = total * AMOUNT[o.unit][1] / c;
    return { ok: true, total: total, capped: capped, ml: ml, mlh: m > 0 ? ml * 60 / m : NaN, perMin: m > 0 ? total / m : NaN };
  }
  /** Limits taken from the drug's own page. d is one line of content/infusions.json. */
  function limits(d, o) {
    var out = []; if (!d) return out;
    if (o.dose > 0 && o.doseUnit) {
      var x = convert(o.dose, o.doseUnit, d.unit, o.kg);
      if (x > 0) {
        if (d.max && x > d.max * 1.0001) out.push({ level: "stop", text: "Above the maximum on the drug page, " + fmt(d.max) + " " + d.unit });
        else if (d.hi && x > d.hi * 1.0001) out.push({ level: "warn", text: "Above the usual range on the drug page, " + fmt(d.lo) + " to " + fmt(d.hi) + " " + d.unit });
        else if (d.lo && x < d.lo * 0.9999) out.push({ level: "note", text: "Below the usual range on the drug page, " + fmt(d.lo) + " to " + fmt(d.hi) + " " + d.unit });
      }
    }
    var c = o.mix ? conc(o.mix) : NaN;
    if (c > 0 && d.cmax && kindOf(o.mix.unit) === kindOf(d.cmax[1]) && c > d.cmax[0] * AMOUNT[d.cmax[1]][1] * 1.0001) out.push({ level: d.cmax[3] || "warn", text: d.cmax[2] });
    if (c > 0 && d.cmin && kindOf(o.mix.unit) === kindOf(d.cmin[1]) && c < d.cmin[0] * AMOUNT[d.cmin[1]][1] * 0.9999) out.push({ level: "warn", text: d.cmin[2] });
    return out;
  }
  function fmt(n) {   // three figures or more, never exponent form, no trailing zeros, no bare decimal point
    if (!isFinite(n)) return "–"; if (n === 0) return "0";
    var a = Math.abs(n), dp = a >= 100 ? 1 : a >= 10 ? 2 : a >= 1 ? 2 : Math.min(8, 2 - Math.floor(Math.log10(a)));
    return String(Number(n.toFixed(dp))).indexOf("e") >= 0 ? n.toFixed(dp) : String(Number(n.toFixed(dp)));
  }
  function pump(n) { return n >= 100 ? String(Math.round(n)) : n >= 10 ? n.toFixed(1) : n.toFixed(n < 1 ? 2 : 1); }   // as set on a pump
  function concText(c, u) {
    var k = kindOf(u); if (k !== "mass") return fmt(c) + " " + u + "/mL";
    return c >= 1000 ? fmt(c / 1000) + " mg/mL" : fmt(c) + " micrograms/mL";
  }
  var api = { num: num, unit: unit, kindOf: kindOf, sameKind: sameKind, conc: conc, rate: rate, dose: dose, convert: convert, check: check, agrees: agrees, checkPrepare: checkPrepare, checkLoad: checkLoad, prepare: prepare, load: load, limits: limits, fmt: fmt, pump: pump, concText: concText,
    AMOUNTS: Object.keys(AMOUNT), DOSE_UNITS: DOSE_UNITS };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.InfusionCalc = api;
})(typeof window !== "undefined" ? window : this);
