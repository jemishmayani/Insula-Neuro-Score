const test = require("node:test"), assert = require("node:assert"), fs = require("fs"), path = require("path");
const I = require("../../app/assets/js/engine/infusion.js"), C = path.join(__dirname, "../../app/assets/content");
const near = (a, b, m) => assert.ok(Math.abs(a - b) <= Math.abs(b) * 1e-9 + 1e-12, (m || "") + " " + a + " vs " + b);
const mix = (amount, unit, volume) => ({ amount, unit, volume });

test("worked examples, done by hand", () => {
  near(I.rate({ dose: 0.1, doseUnit: "micrograms/kg/min", kg: 70, mix: mix(4, "mg", 50) }).mlh, 5.25);        // 0.1*70*60 = 420 mcg/h ÷ 80 mcg/mL
  near(I.rate({ dose: 5, doseUnit: "mg/h", mix: mix(25, "mg", 250) }).mlh, 50);
  near(I.rate({ dose: 0.7, doseUnit: "micrograms/kg/h", kg: 80, mix: mix(200, "micrograms", 50) }).mlh, 14);
  near(I.rate({ dose: 4, doseUnit: "mg/kg/h", kg: 60, mix: mix(1000, "mg", 100) }).mlh, 24);
  near(I.rate({ dose: 0.03, doseUnit: "units/min", mix: mix(20, "units", 100) }).mlh, 9);
  near(I.rate({ dose: 18, doseUnit: "units/kg/h", kg: 70, mix: mix(25000, "units", 250) }).mlh, 12.6);
  near(I.rate({ dose: 1, doseUnit: "mg/min", mix: mix(900, "mg", 500) }).mlh, 100 / 3);
  near(I.dose({ mlh: 5.25, doseUnit: "micrograms/kg/min", kg: 70, mix: mix(4, "mg", 50) }).dose, 0.1);
});
test("there and back: 20,000 random infusions agree with the separate reverse sum", () => {
  const units = I.DOSE_UNITS, am = { mass: ["micrograms", "mg", "g"], units: ["units"], mmol: ["mmol"] };
  let seed = 7; const r = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 20000; i++) {
    const u = units[Math.floor(r() * units.length)], k = I.unit(u).kind, a = am[k][Math.floor(r() * am[k].length)];
    const o = { dose: 0.01 + r() * 50, doseUnit: u, kg: 1 + r() * 150, mix: mix(0.5 + r() * 500, a, 1 + r() * 999) }, x = I.rate(o);
    assert.ok(x.ok); assert.ok(I.agrees(I.check(o, x.mlh).dose, o.dose), JSON.stringify(o));
    near(I.dose({ ...o, mlh: x.mlh }).dose, o.dose);
  }
});
test("conversions", () => {
  near(I.convert(5, "micrograms/kg/min", "mg/kg/h"), 0.3); near(I.convert(0.3, "mg/kg/h", "micrograms/kg/min"), 5);
  near(I.convert(10, "micrograms/kg/min", "mg/h", 70), 42); near(I.convert(42, "mg/h", "micrograms/kg/min", 70), 10);
  assert.ok(Number.isNaN(I.convert(1, "mg/h", "units/h"))); assert.ok(Number.isNaN(I.convert(1, "mg/h", "mg/kg/h")));
});
test("refuses what it cannot work out", () => {
  assert.match(I.rate({ dose: 1, doseUnit: "units/h", mix: mix(4, "mg", 50) }).error, /same kind of unit/);
  assert.match(I.rate({ dose: 1, doseUnit: "mg/kg/h", mix: mix(4, "mg", 50) }).error, /weight/);
  assert.match(I.rate({ dose: 1, doseUnit: "mg/kg/h", kg: 700, mix: mix(4, "mg", 50) }).error, /between/);
  for (const v of ["", "abc", "-1", "1e3", "1,000", "0"]) assert.equal(I.rate({ dose: v, doseUnit: "mg/h", mix: mix(4, "mg", 50) }).ok, false, v);
  assert.equal(I.num("0,5"), 0.5); assert.equal(I.num(".5"), 0.5);
  assert.equal(I.prepare({ amount: 100, unit: "mg", volume: 5, stock: mix(10, "mg", 1) }).ok, false);
});
test("dilution and loading", () => {
  const p = I.prepare({ amount: 200, unit: "micrograms", volume: 50, stock: mix(200, "micrograms", 2) }); near(p.draw, 2); near(p.diluent, 48); near(p.ampoules, 1);
  const q = I.prepare({ amount: 4, unit: "mg", volume: 50, stock: mix(2000, "micrograms", 1) }); near(q.draw, 2);
  const l = I.load({ dose: 20, unit: "mg", perKg: true, kg: 100, max: 1800, mix: mix(1000, "mg", 100), minutes: 40 }); assert.equal(l.capped, true); near(l.total, 1800); near(l.ml, 180); near(l.mlh, 270); near(l.perMin, 45);
});
test("limits speak up in whatever unit the dose was typed", () => {
  const d = JSON.parse(fs.readFileSync(C + "/infusions.json")).drugs, by = id => d.find(x => x.id === id);
  assert.equal(I.limits(by("nicardipine"), { dose: 20, doseUnit: "mg/h", mix: mix(25, "mg", 250) })[0].level, "stop");
  assert.equal(I.limits(by("propofol"), { dose: 6, doseUnit: "mg/kg/h", kg: 70, mix: mix(500, "mg", 50) })[0].level, "warn");       // 100 mcg/kg/min
  assert.equal(I.limits(by("propofol"), { dose: 13, doseUnit: "mg/kg/h", kg: 70, mix: mix(500, "mg", 50) })[0].level, "stop");
  assert.equal(I.limits(by("dexmedetomidine"), { mix: mix(400, "micrograms", 4) })[0].level, "warn");
  assert.equal(I.limits(by("potassium-chloride"), { mix: mix(20, "mmol", 50) })[0].level, "stop");
  assert.equal(I.limits(by("noradrenaline"), { dose: 0.2, doseUnit: "micrograms/kg/min", kg: 70, mix: mix(4, "mg", 50) }).length, 0);
});
test("every drug in the list: the first mix is inside its own limits and the page list matches", () => {
  const d = JSON.parse(fs.readFileSync(C + "/infusions.json")).drugs, js = fs.readFileSync(path.join(__dirname, "../../app/assets/js/infusion.js"), "utf8");
  assert.deepEqual(js.match(/var IDS = "([^"]+)"/)[1].split(" ").sort(), d.map(x => x.id).sort());
  for (const x of d) { assert.ok(I.unit(x.unit), x.id); for (const m of x.mixes) { assert.ok(I.sameKind(x.unit, m[1]), x.id); assert.equal(I.limits(x, { mix: mix(...m) }).length, 0, x.id + " " + m); }
    if (x.stock) assert.equal(I.kindOf(x.stock[1]), I.unit(x.unit).kind, x.id); }
});
test("numbers never lose a decimal or turn to exponents", () => {
  assert.equal(I.fmt(0.05), "0.05"); assert.equal(I.fmt(0.000012), "0.000012"); assert.equal(I.fmt(1234.56), "1234.6"); assert.equal(I.fmt(2), "2"); assert.equal(I.pump(5.25), "5.3"); assert.equal(I.pump(0.42), "0.42");
});
