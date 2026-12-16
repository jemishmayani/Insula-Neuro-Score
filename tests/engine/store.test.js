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
