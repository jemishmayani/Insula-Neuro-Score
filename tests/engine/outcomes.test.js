"use strict";
/* Published figures: every row can be reached, no result matches two rows, and states exist. */
const test = require("node:test"), assert = require("node:assert"), fs = require("fs"), path = require("path");
const dir = path.join(__dirname, "../../app/assets/content/scores");
const docs = fs.readdirSync(dir).filter((f) => f.endsWith(".json")).map((f) => JSON.parse(fs.readFileSync(path.join(dir, f), "utf8"))).filter((s) => s.outcomes);
test("eighteen scores carry published figures", () => assert.strictEqual(docs.length, 18));
for (const s of docs) test(s.id + ": outcome rows are sound", () => {
  const o = s.outcomes, seen = new Set(), ids = s.resultStates.map((x) => x.id);
  assert.ok(o.title && o.source && /\d{4}/.test(o.source));
  let last = -Infinity; const byMin = o.rows.filter((r) => r.min != null).sort((a, b) => a.min - b.min);
  for (const r of o.rows) {
    assert.strictEqual(r.cells.length, o.cols.length); assert.ok(r.states || (r.min != null && r.max != null) || s.id === "koos");   // Koos: the paper splits grade 2, the app does not, so no row is marked
    for (const st of r.states || []) { assert.ok(ids.includes(st), st); assert.ok(!seen.has(st), "twice: " + st); seen.add(st); }
  }
  for (const r of byMin) { assert.ok(r.min > last && r.max >= r.min); last = r.max; }
});
