/* =========================================================================
   Insula Neuro Score — weight-based reference helper for the Drugs module.
   Pure arithmetic on a rule from drugs.json and a weight typed on the page:
   dose = per-kg × weight (capped at the rule's maximum), volume = dose ÷ concentration.
   A children's rule with maxKg gives no dose at or above that weight and points to the adult dose instead.
   Nothing is stored: the caller keeps the weight in the input field only.
   Works in the browser (window.DoseCalc) and in Node tests (module.exports).
   ========================================================================= */
(function (root) {
  "use strict";
  var MIN_KG = 0.3, MAX_KG = 300;

  function round(n) {
    if (!isFinite(n)) return n;
    var a = Math.abs(n), d = a >= 100 ? 0 : a >= 10 ? 1 : a >= 1 ? 2 : 3;
    var f = Math.pow(10, d); return Math.round(n * f) / f;
  }
  function fmt(n) { return String(round(n)); }
  function parseKg(v) {
    if (typeof v === "number") return v;
    var s = String(v == null ? "" : v).trim().replace(",", ".");
    if (!/^\d+(\.\d+)?$/.test(s)) return NaN;
    return parseFloat(s);
  }
  function pair(x) { return Array.isArray(x) ? [x[0], x[1]] : [x, x]; }

  /** compute(rule, weight) → { ok, error?, kg, lines: [{label, value, unit}], capped, low, high, unit, volLow, volHigh } */
  function compute(rule, weight) {
    var kg = parseKg(weight);
    if (!isFinite(kg)) return { ok: false, error: "Enter weight in kg (numbers only)" };
    if (kg < MIN_KG || kg > MAX_KG) return { ok: false, error: "Weight must be between " + MIN_KG + " and " + MAX_KG + " kg" };
    if (rule.maxKg != null && kg >= rule.maxKg) return { ok: false, error: "From " + rule.maxKg + " kg use the adult dose", overKg: true };
    var out = { ok: true, kg: kg, lines: [], capped: false };
    if (rule.kind === "rate") {
      var r = pair(rule.perKgMin), mgh = [r[0] * kg * 60 / 1000, r[1] * kg * 60 / 1000];
      out.low = mgh[0]; out.high = mgh[1]; out.unit = "mg/h";
      out.volLow = mgh[0] / rule.conc; out.volHigh = mgh[1] / rule.conc;
      out.lines.push({ label: "Dose rate", value: range(mgh[0], mgh[1]), unit: "mg/h" });
      out.lines.push({ label: "Pump rate", value: range(out.volLow, out.volHigh), unit: "mL/h" });
      return out;
    }
    var p = pair(rule.perKg), lo = p[0] * kg, hi = p[1] * kg;
    if (rule.max != null) {
      if (hi > rule.max) out.capped = true;
      lo = Math.min(lo, rule.max); hi = Math.min(hi, rule.max);
    }
    out.low = lo; out.high = hi; out.unit = rule.unit;
    if (rule.kind === "volume") {
      out.volLow = lo; out.volHigh = hi;
      out.lines.push({ label: "Volume", value: range(lo, hi), unit: "mL" });
      return out;
    }
    out.lines.push({ label: rule.kind === "hourly" ? "Dose rate" : "Dose", value: range(lo, hi), unit: rule.unit });
    if (rule.conc > 0) {
      out.volLow = lo / rule.conc; out.volHigh = hi / rule.conc;
      out.lines.push({ label: rule.kind === "hourly" ? "Pump rate" : "Volume", value: range(out.volLow, out.volHigh), unit: rule.kind === "hourly" ? "mL/h" : "mL" });
    }
    (rule.split || []).forEach(function (s) {
      out.lines.push({ label: s.label, value: range(lo * s.frac, hi * s.frac), unit: rule.unit });
    });
    return out;
  }
  function range(a, b) { return round(a) === round(b) ? fmt(a) : fmt(a) + "–" + fmt(b); }

  var api = { compute: compute, round: round, parseKg: parseKg, MIN_KG: MIN_KG, MAX_KG: MAX_KG };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.DoseCalc = api;
})(typeof window !== "undefined" ? window : this);
