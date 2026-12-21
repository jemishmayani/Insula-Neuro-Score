/* Store: a letterhead image too large for device storage must not stop later settings from saving. */
const test = require("node:test"), assert = require("node:assert/strict");
const fs = require("fs"), path = require("path"), vm = require("vm");
const { ROOT } = require("./helpers");
const SRC = fs.readFileSync(path.join(ROOT, "js/store.js"), "utf8");

function loadStore(quotaChars) {
  const data = {};
  const localStorage = {
    getItem: (k) => (k in data ? data[k] : null),
    setItem: (k, v) => {
      const used = Object.keys(data).reduce((n, x) => n + (x === k ? 0 : data[x].length), 0);
      if (used + String(v).length > quotaChars) { const e = new Error("QuotaExceededError"); e.name = "QuotaExceededError"; throw e; }
      data[k] = String(v);
    },
    removeItem: (k) => { delete data[k]; },
  };
  const window = { localStorage };
  vm.runInNewContext(SRC, { window, localStorage, JSON });
  return { Store: window.Store, data };
}
const img = (n) => "data:image/jpeg;base64," + "A".repeat(n);

test("a header that does not fit is undone and later settings still save", () => {
  const { Store, data } = loadStore(200000);
  Store.update((s) => { s.savedHospitals = ["City Hospital"]; return s; });
  const ok = Store.tryUpdate((s) => { s.hospitalHeaders["City Hospital"] = img(300000); return s; });
  assert.equal(ok, false);
  assert.equal(Store.storageAvailable(), true);
  assert.equal(Store.get().hospitalHeaders["City Hospital"], undefined);
  Store.toggleIn("favorites", "gcs");
  assert.equal(Store.storageAvailable(), true);
  assert.deepEqual(JSON.parse(data[Store.KEY]).favorites, ["gcs"]);
});

test("a header that fits is saved", () => {
  const { Store, data } = loadStore(200000);
  Store.update((s) => { s.savedHospitals = ["City Hospital"]; return s; });
  assert.equal(Store.tryUpdate((s) => { s.hospitalHeaders["City Hospital"] = img(1000); return s; }), true);
  assert.ok(JSON.parse(data[Store.KEY]).hospitalHeaders["City Hospital"]);
});

test("plain update still keeps changes in memory when storage fails", () => {
  const { Store } = loadStore(10);
  Store.toggleIn("favorites", "gcs");
  assert.equal(Store.storageAvailable(), false);
  assert.deepEqual(Store.get().favorites, ["gcs"]);
});

/* Settings backup (v0.32): export to a file, import on another phone. */
test("settings export and import round-trip, including hospitals and letterheads", () => {
  const a = loadStore(5000000).Store;
  a.update((s) => { s.theme = "dark"; s.savedHospitals = ["City Hospital"]; s.defaultHospital = "City Hospital"; s.savedDoctors = ["Mehta"]; s.favorites = ["gcs"]; return s; });
  a.tryUpdate((s) => { s.hospitalHeaders["City Hospital"] = img(1000); return s; });
  const file = a.exportJSON(Date.UTC(2026, 11, 22));
  const parsed = JSON.parse(file);
  assert.equal(parsed.app, "Insula Neuro Score"); assert.equal(parsed.kind, "settings"); assert.equal(parsed.exported, "2026-12-22T00:00:00.000Z");
  const { Store: b, data } = loadStore(5000000);
  assert.equal(b.importJSON(file).ok, true);   // objects come from the vm context, so compare values
  assert.equal(b.get().theme, "dark"); assert.equal(b.get().defaultHospital, "City Hospital"); assert.equal(JSON.stringify(b.get().savedDoctors), '["Mehta"]');
  assert.equal(b.get().hospitalHeaders["City Hospital"], img(1000)); assert.equal(JSON.stringify(b.get().favorites), '["gcs"]');
  assert.equal(JSON.parse(data[b.KEY]).theme, "dark");   // written to device storage
});
test("import refuses files that are not a settings backup, and backups from a newer app", () => {
  const { Store } = loadStore(5000000);
  for (const bad of ["not json", "{}", JSON.stringify({ app: "Other", kind: "settings", settings: {} }), JSON.stringify({ app: "Insula Neuro Score", kind: "case", settings: {} })]) {
    const r = Store.importJSON(bad); assert.equal(r.ok, false); assert.match(r.error, /not an Insula Neuro Score settings backup/);
  }
  const newer = Store.importJSON(JSON.stringify({ app: "Insula Neuro Score", kind: "settings", version: 99, settings: { theme: "dark" } }));
  assert.equal(newer.ok, false); assert.match(newer.error, /newer version/);
  assert.equal(Store.get().theme, "system");
});
test("an edited backup is cleaned like stored settings: unknown keys and bad values are dropped", () => {
  const { Store } = loadStore(5000000);
  const r = Store.importJSON(JSON.stringify({ app: "Insula Neuro Score", kind: "settings", version: 3, settings: {
    theme: "purple", startup: "nowhere", patientName: "should not be kept", savedHospitals: ["A"], hospitalHeaders: { A: "javascript:alert(1)", B: img(10) } } }));
  assert.equal(r.ok, true);
  const s = Store.get();
  assert.equal(s.theme, "system"); assert.equal(s.startup, "home"); assert.equal(s.patientName, undefined);
  assert.equal(JSON.stringify(s.hospitalHeaders), "{}");   // not an image, and B is not a saved hospital
});
test("a backup too large for this phone leaves the current settings in place", () => {
  const { Store } = loadStore(200000);
  Store.update((s) => { s.theme = "light"; return s; });
  const big = JSON.stringify({ app: "Insula Neuro Score", kind: "settings", version: 3, settings: { theme: "dark", savedHospitals: ["A"], hospitalHeaders: { A: img(500000) } } });
  const r = Store.importJSON(big);
  assert.equal(r.ok, false); assert.match(r.error, /Not enough space/);
  assert.equal(Store.get().theme, "light"); assert.equal(Store.storageAvailable(), true);
});
