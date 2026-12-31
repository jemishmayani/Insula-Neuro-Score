const test = require("node:test"), assert = require("node:assert/strict"), path = require("path");
const { ROOT, Engine, load } = require("./helpers");
const J = (f) => require(path.join(ROOT, "js/engine", f)), Num = J("number.js"), Dose = J("dosecalc.js"), Inf = J("infusion.js"), Find = J("find.js");
/* v0.47: one reader for every typed number. "25,000" typed as a strength was read as 25, which made the volume 1000 times too large. */
test("numbers are read one way only", () => {
  const ok = { "70": 70, "70.5": 70.5, "70,5": 70.5, "0,125": 0.125, "1,00,000": 100000, "1,000,000": 1000000, "1,234.5": 1234.5, " 12 ": 12, ".5": 0.5, "5.": 5, "12,50": 12.5 };
  for (const [k, v] of Object.entries(ok)) assert.equal(Num.read(k), v, k);
  for (const k of ["25,000", "1,000", "999,999", "16abc", "1.2.3", "-5", "1e3", "", " ", null, undefined, "1 000", "120/80", "30-40"]) assert.ok(Number.isNaN(Num.read(k)), String(k));
});
test("a number that can be read two ways is explained, others are not", () => {
  assert.match(Num.hint("25,000"), /two ways.*25000/); assert.equal(Num.hint("16abc"), ""); assert.equal(Num.hint("2,5"), ""); assert.match(Num.hintIn(["5", "", "1,500"]), /1500/); assert.equal(Num.hintIn(["5", ""]), "");
});
test("amounts in a written note", () => { for (const [a, b] of [["1,500", "1500"], ["37,2", "37.2"], ["12,5", "12.5"], ["30-40", "30-40"], ["", ""], ["1,00,000", "100000"]]) assert.equal(Num.note(a), b); });
test("weights and calculator entries use the same reader", () => {
  assert.ok(Number.isNaN(Dose.parseKg("1,000"))); assert.equal(Dose.parseKg("70,5"), 70.5); assert.match(Dose.compute({ kind: "dose", perKg: 1, unit: "mg" }, "1,000").error, /two ways/);
  const r = Engine.calculate(load("osmolality"), { na: { value: "140", unit: "mmol" } }); assert.notEqual(r.status, "complete");
});
test("a loading dose maximum that cannot be read stops the sum: it used to be ignored in silence", () => {
  const o = (max) => Inf.load({ dose: "20", unit: "mg", perKg: true, kg: "100", max, mix: { amount: "1000", unit: "mg", volume: "100" }, minutes: "40" });
  for (const bad of ["1,500", "abc", "0"]) assert.equal(o(bad).ok, false, bad);
  assert.equal(o("1500").total, 1500); assert.equal(o("1500").capped, true); assert.equal(o("").total, 2000);
});
test("Prepare and Loading dose are worked backwards for real", () => {
  const p = { amount: "4", unit: "mg", volume: "50", stock: { amount: "4000", unit: "micrograms", volume: "4" } }, r = Inf.prepare(p);
  assert.equal(r.draw, 4); assert.ok(Inf.checkPrepare(p, r.draw).ok); assert.ok(!Inf.checkPrepare(p, r.draw * 1.1).ok);
  const l = { dose: "20", unit: "mg", perKg: true, kg: "100", max: "1500", mix: { amount: "1", unit: "g", volume: "100" } }, q = Inf.load(l);
  assert.ok(Inf.checkLoad(l, q.ml).ok); assert.ok(!Inf.checkLoad(l, 200).ok);
});
test("every drug in the infusion list gives the same dose backwards, at each end of its range", () => {
  const L = JSON.parse(require("fs").readFileSync(path.join(ROOT, "content/infusions.json"))).drugs; let n = 0;
  for (const d of L) for (const m of d.mixes) for (const v of [d.lo, d.hi, d.max].filter(Boolean)) for (const kg of ["3", "70", "120"]) {
    const o = { mix: { amount: String(m[0]), unit: m[1], volume: String(m[2]) }, kg, doseUnit: d.unit, dose: String(v) }, r = Inf.rate(o); assert.ok(r.ok, d.id); assert.ok(Inf.agrees(Inf.check(o, r.mlh).dose, v), d.id); n++; }
  assert.ok(n > 300);
});
test("a result beside a threshold shows on which side it lies", () => {
  const s = (id, a) => Engine.calculate(load(id), a).display;
  assert.equal(s("evans", { fh: "30.5", sk: "100" }), "0.305"); assert.equal(s("evans", { fh: "30", sk: "100" }), "0.30");
});
test("brand names used in India find the drug", () => { assert.ok(Find.variants("clexane").includes("enoxaparin")); assert.ok(Find.variants("ecosprin").includes("aspirin")); });
