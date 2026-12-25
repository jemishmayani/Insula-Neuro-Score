const test = require("node:test"), assert = require("node:assert/strict");
const fs = require("fs"), path = require("path");
const { ROOT } = require("./helpers");
const D = require(path.join(ROOT, "js/engine/dosecalc.js"));
const drugs = JSON.parse(fs.readFileSync(path.join(ROOT, "content/drugs.json"), "utf8")).drugs;
const rule = (id, i = 0) => drugs.find((d) => d.id === id).calc[i];

test("levetiracetam 60 mg/kg: 50 kg → 3000 mg, 30 mL at 100 mg/mL", () => {
  const r = D.compute(rule("levetiracetam"), 50);
  assert.equal(r.ok, true); assert.equal(r.low, 3000); assert.equal(r.volLow, 30); assert.equal(r.capped, false);
});
test("levetiracetam caps at 4500 mg (90 kg → 4500, not 5400)", () => {
  const r = D.compute(rule("levetiracetam"), 90);
  assert.equal(r.low, 4500); assert.equal(r.capped, true); assert.equal(r.volLow, 45);
});
test("fosphenytoin caps at 1500 mg PE", () => {
  const r = D.compute(rule("fosphenytoin"), 100);
  assert.equal(r.high, 1500); assert.equal(r.unit, "mg PE"); assert.equal(r.capped, true);
});
test("valproate 40 mg/kg, max 3000 mg", () => {
  assert.equal(D.compute(rule("valproate"), 60).low, 2400);
  assert.equal(D.compute(rule("valproate"), 80).low, 3000);
});
test("lorazepam 0.1 mg/kg, max 4 mg", () => {
  assert.equal(D.compute(rule("lorazepam"), 25).low, 2.5);
  assert.equal(D.compute(rule("lorazepam"), 70).low, 4);
});
test("lacosamide child start 1 mg/kg, 50 mg twice daily from 50 kg (product information)", () => {
  assert.equal(D.compute(rule("lacosamide"), 40).low, 40);
  assert.equal(D.compute(rule("lacosamide"), 40).capped, false);
  const r = D.compute(rule("lacosamide"), 80);
  assert.equal(r.low, 50); assert.equal(r.capped, true); assert.equal(r.volLow, 5);
});
test("intubation drugs: rocuronium 0.6–1.2 mg/kg at 10 mg/mL, suxamethonium 1 mg/kg, etomidate 0.3 mg/kg", () => {
  const r = D.compute(rule("rocuronium"), 70);
  assert.equal(r.lines[0].value, "42–84"); assert.equal(r.lines[1].value, "4.2–8.4");
  assert.equal(D.compute(rule("rocuronium", 1), 20).low, 12);
  assert.equal(D.compute(rule("suxamethonium"), 70).low, 70);
  assert.equal(D.compute(rule("suxamethonium", 1), 8).low, 16);
  const e = D.compute(rule("etomidate"), 70); assert.equal(e.low, 21); assert.equal(e.volLow, 10.5);
});
test("ketamine 1–2 mg/kg at 50 mg/mL; fentanyl 2 micrograms/kg at 50 micrograms/mL", () => {
  const k = D.compute(rule("ketamine"), 80); assert.equal(k.low, 80); assert.equal(k.high, 160); assert.equal(k.volHigh, 3.2);
  const f = D.compute(rule("fentanyl"), 75); assert.equal(f.low, 150); assert.equal(f.unit, "micrograms"); assert.equal(f.volLow, 3);
  assert.equal(D.compute(rule("fentanyl", 1), 20).lines[0].value, "20–60");
});
test("sugammadex 2, 4 and 16 mg/kg at 100 mg/mL", () => {
  assert.equal(D.compute(rule("sugammadex", 0), 70).low, 140);
  assert.equal(D.compute(rule("sugammadex", 1), 70).low, 280);
  const im = D.compute(rule("sugammadex", 2), 70); assert.equal(im.low, 1120); assert.equal(im.volLow, 11.2);
});
test("children's rules without a maximum stop at 50 kg and point to the adult dose", () => {
  const sux = D.compute(rule("suxamethonium", 1), 40); assert.equal(sux.low, 80);   // infants and small children 2 mg/kg
  const older = D.compute(rule("suxamethonium", 2), 40); assert.equal(older.low, 40); // older children 1 mg/kg
  for (const [id, i] of [["suxamethonium", 1], ["suxamethonium", 2], ["rocuronium", 1], ["ketamine", 1], ["fentanyl", 1], ["hypertonic-saline", 1]]) {
    const r = D.compute(rule(id, i), 50);
    assert.equal(r.ok, false, id + " " + i); assert.equal(r.overKg, true); assert.match(r.error, /From 50 kg use the adult dose/);
    assert.equal(D.compute(rule(id, i), 49.9).ok, true, id + " just under 50 kg");
  }
  for (const d of drugs) for (const c of d.calc || [])   // every children's dose rule has a maximum or a weight limit
    if (c.group === "paediatric" && c.kind !== "rate") assert.ok(c.max != null || c.maxKg != null, d.id + ": " + c.label);
});
test("phenytoin loading 20 mg/kg, capped at 1800 mg", () => {
  assert.equal(D.compute(rule("phenytoin"), 70).low, 1400);
  const r = D.compute(rule("phenytoin"), 100); assert.equal(r.low, 1800); assert.equal(r.capped, true); assert.equal(r.volLow, 36);
});
test("mannitol 0.25–1 g/kg at 20%: 70 kg → 17.5–70 g, 87.5–350 mL", () => {
  const r = D.compute(rule("mannitol"), 70);
  assert.equal(r.low, 17.5); assert.equal(r.high, 70); assert.equal(r.volLow, 87.5); assert.equal(r.volHigh, 350);
  assert.equal(r.lines[0].value, "17.5–70");
});
test("hypertonic saline paediatric 2–5 mL/kg: 20 kg → 40–100 mL", () => {
  const r = D.compute(rule("hypertonic-saline", 1), 20);
  assert.equal(r.low, 40); assert.equal(r.high, 100); assert.equal(r.lines[0].unit, "mL");
});
test("alteplase 0.9 mg/kg, max 90 mg, split 10% bolus / 90% infusion", () => {
  const r = D.compute(rule("alteplase"), 80);
  assert.equal(r.low, 72);
  assert.deepEqual(r.lines.map((l) => l.value), ["72", "72", "7.2", "64.8"]);
  assert.equal(D.compute(rule("alteplase"), 120).low, 90);
});
test("tenecteplase 0.25 mg/kg, max 25 mg (stroke dose)", () => {
  assert.equal(D.compute(rule("tenecteplase"), 80).low, 20);
  assert.equal(D.compute(rule("tenecteplase"), 110).low, 25);
});
test("propofol 30–200 mcg/kg/min at 10 mg/mL: 70 kg → 12.6–84 mL/h", () => {
  const r = D.compute(rule("propofol", 1), 70);
  assert.equal(r.unit, "mg/h"); assert.equal(D.round(r.volLow), 12.6); assert.equal(D.round(r.volHigh), 84);
});
test("midazolam paediatric intranasal 0.3 mg/kg capped at 10 mg", () => {
  assert.equal(D.compute(rule("midazolam"), 20).low, 6);
  assert.equal(D.compute(rule("midazolam"), 50).low, 10);
});
test("argatroban 2 micrograms/kg/min at 1 mg/mL: 70 kg gives 8.4 mL/h (label table rounds to 8); liver impairment 0.5 gives 2.1", () => {
  assert.equal(D.round(D.compute(rule("argatroban"), 70).volLow), 8.4);
  assert.equal(D.round(D.compute(rule("argatroban", 1), 70).volLow), 2.1);
});
test("diltiazem boluses at 5 mg/mL: 80 kg gives 20 mg (the label's average dose), then 28 mg; methylene blue 1 mg/kg", () => {
  const a = D.compute(rule("diltiazem"), 80), b = D.compute(rule("diltiazem", 1), 80), m = D.compute(rule("methylene-blue"), 60);
  assert.equal(a.low, 20); assert.equal(a.volLow, 4); assert.equal(D.round(b.low), 28); assert.equal(m.low, 60); assert.equal(m.volLow, 12);
});
test("alfentanil 20-50 micrograms/kg at 500 micrograms/mL: 70 kg gives 1400-3500 micrograms, 2.8-7 mL", () => {
  const r = D.compute(rule("alfentanil"), 70);
  assert.equal(r.low, 1400); assert.equal(r.high, 3500); assert.equal(D.round(r.volLow), 2.8); assert.equal(D.round(r.volHigh), 7);
});
test("bad weights are refused, not guessed", () => {
  for (const w of ["", "abc", "-5", "0", "0.1", "301", "70kg", null, undefined]) assert.equal(D.compute(rule("levetiracetam"), w).ok, false, String(w));
  assert.equal(D.compute(rule("levetiracetam"), "70,5").kg, 70.5);
});
test("every shipped rule computes a finite result across weights", () => {
  for (const d of drugs) for (const c of d.calc || []) for (const kg of [0.5, 3, 10, 25, 50, 70, 100, 150, 250]) {
    const r = D.compute(c, kg);
    if (c.maxKg != null && kg >= c.maxKg) { assert.equal(r.ok, false, d.id); assert.equal(r.overKg, true); continue; }   // children's rule: adult dose from maxKg
    assert.equal(r.ok, true, d.id); assert.ok(isFinite(r.low) && isFinite(r.high) && r.low <= r.high, d.id + " " + c.label);
    if (c.max != null && c.kind !== "rate") assert.ok(r.high <= c.max + 1e-9, d.id + " exceeds cap");
    r.lines.forEach((l) => assert.ok(!/NaN|Infinity|undefined/.test(l.value), d.id));
  }
});

test("round 7 helpers: risdiplam 0.25 mg/kg capped at 5 mg, tocilizumab capped at 800 mg, eptifibatide bolus and rate, bivalirudin rate", () => {
  const r = D.compute(rule("risdiplam", 2), 16), rc = D.compute(rule("risdiplam", 2), 40), t = D.compute(rule("tocilizumab"), 120), e = D.compute(rule("eptifibatide"), 70), er = D.compute(rule("eptifibatide", 1), 75), b = D.compute(rule("bivalirudin", 1), 80);
  assert.equal(r.low, 4); assert.equal(D.round(r.volLow), 5.33); assert.equal(rc.low, 5); assert.ok(rc.capped); assert.equal(t.low, 800); assert.ok(t.capped);
  assert.equal(D.round(e.low), 12.6); assert.equal(D.round(e.volLow), 6.3); assert.equal(D.round(er.low), 9); assert.equal(D.round(er.volLow), 12); assert.equal(D.compute(rule("eptifibatide", 1), 150).low, 15); assert.equal(D.compute(rule("tocilizumab", 1), 30).overKg, true); assert.equal(b.low, 140);
});
