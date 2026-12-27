const test = require("node:test"), assert = require("node:assert"), fs = require("fs"), path = require("path"), cp = require("child_process");
const ROOT = path.join(__dirname, "..", "..", "app", "assets"), D = require(path.join(ROOT, "js/engine/dosetext.js"));
const data = JSON.parse(fs.readFileSync(path.join(ROOT, "content/drugs.json"), "utf8")), page = (id) => JSON.parse(fs.readFileSync(path.join(ROOT, "content/drug-pages", id + ".json"), "utf8"));
const kid = (kg, y) => ({ kg, months: y * 12 }), man = (kg, more) => Object.assign({ kg, months: 480 }, more);
const one = (line, p, child, s) => { const a = D.parse(line, ["praziquantel"])[0]; return D.work(a, p, child, s); };
const val = (r, i = 0) => r.rows[i].value;

test("plain, ranged and capped doses (worked by hand)", () => {
  assert.equal(val(one("10 mg/kg every 8 hours", man(70))), "700 mg");
  assert.equal(val(one("0.15 to 0.2 mg/kg, maximum 10 mg per dose", man(80))), "10 mg");
  assert.equal(val(one("50 mg/kg (maximum 2 g)", kid(48, 11), true)), "2,000 mg");
  assert.equal(val(one("0.01 mg/kg, maximum 0.3 mg", kid(20, 6), true)), "0.2 mg");
  assert.equal(val(one("250,000 units/kg/day in equal doses every 4 hours", kid(10, 1), true), 1), "416,667 units");
});
test("a daily amount is split into doses", () => {
  const r = one("25 to 50 mg/kg/day in 3 or 4 doses", kid(20, 6), true);
  assert.equal(val(r), "500–1,000 mg"); assert.equal(val(r, 1), "125–333 mg");
  assert.equal(val(one("300 to 400 mg/kg a day every 6 hours; maximum 12 g a day", kid(40, 12), true)), "12 g");
});
test("a daily maximum limits each dose", () => { assert.equal(val(one("15 mg/kg twice daily, maximum 1 g/day", kid(45, 12), true)), "500 mg"); });
test("infusion rates and pump rate", () => {
  const r = one("0.1 to 0.2 micrograms/kg/minute", man(70), false, { unit: "mg", per: 4 / 50 });
  assert.equal(val(r), "7–14 micrograms/min"); assert.equal(val(r, 1), "420–840 micrograms/h"); assert.equal(val(r, 2), "5.25–10.5 mL/h");
});
test("a limit in front of the per-kg figure still limits it", () => { const a = D.parse("Daily maximum 4 g from all sources (US label 75 mg/kg/day under 50 kg)", [])[0]; assert.ok(D.work(a, man(80), false).hi <= 4000); });
test("a fixed dose explained by a per-kg figure is not scaled", () => { assert.equal(D.parse("300 mg (5 mg/kg) daily for 6 months", [])[0].equiv, true); assert.equal(D.parse("0.5 mL/kg of 10% (0.11 mmol/kg)", [])[1].equiv, false); });
test("another drug's dose is named and never turned into a volume", () => {
  const a = D.parse("Albendazole 15 mg/kg a day (maximum 1200 mg a day) plus praziquantel 50 mg/kg a day", ["praziquantel"]);
  assert.equal(a[1].about, "praziquantel"); assert.equal(a[1].cap, null); assert.equal(D.work(a[1], man(70), false, { unit: "mg", per: 1 }).rows.length, 1);
});
test("trigger levels and trial results are not doses", () => { for (const l of ["Add vasopressin when noradrenaline reaches 0.25 micrograms/kg/minute", "no survival benefit: Not recommended routinely with 35 mg/kg"]) assert.equal(D.parse(l, []).length, 0); });
test("a child of 50 kg or more with no maximum is sent to the adult dose", () => { assert.ok(one("10 mg/kg every 8 hours", kid(52, 13), true).stop); });
test("age and weight bands", () => {
  const f = (s, y, kg) => D.fits(D.bandOf(s), { months: y * 12, kg });
  assert.ok(f("2 to 12 years", 12.5, 40)); assert.ok(!f("2 to under 12 years", 12, 40)); assert.ok(f("Under 40 kg", 9, 30)); assert.ok(!f("30 kg or more", 6, 20)); assert.ok(f("40 kg or less", 9, 40));
  assert.ok(f("Neonates 8 to 28 days", 10 / 365, 3)); assert.ok(!f("Neonates 8 to 28 days", 1, 9)); assert.ok(f("Epilepsy, 6 years and over", 7, 22)); assert.ok(f("Acute angle-closure glaucoma, short term", 60, 70));
});
test("patient arithmetic", () => {
  assert.equal(D.bsa(170, 70).toFixed(2), "1.82"); assert.equal(D.crcl(60, 72, "m", 2), 40); assert.equal(D.crcl(60, 72, "f", 2), 34); assert.equal(D.ideal(170, "m").toFixed(1), "65.9"); assert.equal(D.schwartz(100, 0.413), 100);
});
test("weight alone: unknown age", () => {
  assert.ok(D.fits(D.bandOf("2 to 12 years"), { kg: 20, months: null, child: true })); assert.ok(!D.fits(D.bandOf("Neonates"), { kg: 20, months: null, child: true })); assert.ok(D.fits(D.bandOf("Neonates"), { kg: 3, months: null, child: true }));
  assert.ok(D.fits(D.bandOf("65 years and over"), { kg: 70, months: null, child: false }));
  assert.equal(D.bsaChild(20).toFixed(2), "0.79");
  const r = D.work(D.parse("75 mg/m2 once daily", [])[0], { kg: 70, months: null }, false); assert.match(r.note, /Estimate/); assert.equal(val(r), "134 mg");
});
test("kidney lines match their band", () => {
  assert.equal(D.kidneyFit("CrCl 26 to 50 mL/min: full dose every 12 hours", 40), "match"); assert.equal(D.kidneyFit("CrCl under 10 mL/min: half dose", 40), "no"); assert.equal(D.kidneyFit("CrCl 50 mL/min or less: 50% of the usual dose", 50), "match");
});
test("no result ever goes above the maximum printed in its own line", () => {
  let n = 0;
  for (const d of data.drugs) { const p = page(d.id); for (const g of ["adult", "paeds"]) for (const b of p[g] || []) for (const r of b.routes) for (const l of r.lines) for (const a of D.parse(l, [])) {
    if (!a.cap || a.same != null) continue; const f = { mg: 1, g: 1000, micrograms: 0.001 };
    for (const kg of [3, 12, 30, 49, 70, 130, 200]) { const w = D.work(a, { kg, months: g === "adult" ? 480 : 96, cm: 160, sex: "f" }, g !== "adult"); if (!w.rows || !w.capped) continue; n++;
      const cap = a.cap.v * (f[a.cap.unit] || 1), hi = w.hi * (f[a.unit] || 1), days = a.cap.per === "day" && a.per === "dose" ? a.n[1] : a.cap.per === "dose" && a.per === "day" ? 1 / a.n[0] : 1; assert.ok(hi * days <= cap * 1.0001, `${d.id} ${kg} kg: ${l}`); } } }
  assert.ok(n > 100, "checked " + n);
});
test("every line is read the way a person checked it (tools/dose_text_dump.js)", () => {
  const now = cp.execFileSync("node", [path.join(__dirname, "..", "..", "tools/dose_text_dump.js")], { maxBuffer: 1e8 }).toString(), f = path.join(__dirname, "dose_text.txt");
  assert.equal(now, fs.readFileSync(f, "utf8"), "The reading of a dosing line changed. Check the difference by hand, then run: node tools/dose_text_dump.js > tests/engine/dose_text.txt");
});
