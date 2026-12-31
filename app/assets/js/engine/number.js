/* =========================================================================
   Insula Neuro Score — one reader for every number that is typed in the app.
   read("70.5") 70.5 · read("70,5") 70.5 (decimal comma) · read("0,125") 0.125 · read("1,00,000") and read("1,000,000") a million or a lakh
   read("25,000") NaN: it can mean twenty-five thousand or 25.000, so it is refused and hint() says how to type it.
   Anything else that is not a plain number is NaN: "16abc", "1.2.3", "-5".
   Pure functions. Works in the browser (window.Num) and in Node tests.
   ========================================================================= */
(function (root) {
  "use strict";
  var UNSURE = /^([1-9]\d{0,2}),(\d{3})$/, GROUPED = /^[1-9]\d{0,2}(,\d{2})*,\d{3}(\.\d+)?$|^[1-9]\d{0,2}(,\d{3})+(\.\d+)?$/;
  function clean(v) { return String(v == null ? "" : v).trim(); }
  function read(v) {
    if (typeof v === "number") return isFinite(v) ? v : NaN;
    var s = clean(v); if (UNSURE.test(s)) return NaN;
    s = GROUPED.test(s) ? s.replace(/,/g, "") : s.replace(",", ".");
    return /^(\d+\.?\d*|\.\d+)$/.test(s) ? parseFloat(s) : NaN;
  }
  /** What to say when a number was refused because of its comma, or "" when that is not the reason. */
  function hint(v) { var m = UNSURE.exec(clean(v)); return m ? m[0] + " can be read two ways. Type " + m[1] + m[2] + " without the comma, or use a point for decimals." : ""; }
  /** The first hint among several typed values, or "". */
  function hintIn(list) { for (var i = 0; i < list.length; i++) { var h = hint(list[i]); if (h) return h; } return ""; }
  /** A number for a written note: "1,500" is 1500 and "37,2" is 37.2. Text that is not one number is returned as typed. */
  function note(v) { var s = clean(v), m = UNSURE.exec(s), n; if (m) return m[1] + m[2]; n = read(s); return isNaN(n) ? s : GROUPED.test(s) ? s.replace(/,/g, "") : s.replace(",", "."); }
  var api = { read: read, hint: hint, hintIn: hintIn, note: note };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.Num = api;
})(typeof window !== "undefined" ? window : this);
