/* Prints how the dose calculator reads every per-kg and per-m2 line, so a person can check it. */
const fs = require("fs"), path = require("path"), A = path.join(__dirname, "..", "app", "assets");
const D = require(path.join(A, "js/engine/dosetext.js")), data = JSON.parse(fs.readFileSync(path.join(A, "content/drugs.json"), "utf8"));
let n = 0, none = [];
const f = (b) => (b.known ? ` {${b.a0 ? "a>=" + +b.a0.toFixed(1) : ""}${b.a1 < 1e9 ? "a<" + +b.a1.toFixed(1) : ""}${b.k0 ? " kg>=" + b.k0 : ""}${b.k1 < 1e9 ? " kg<" + b.k1 : ""}}` : "");
for (const d of data.drugs) {
  const p = JSON.parse(fs.readFileSync(path.join(A, "content/drug-pages", d.id + ".json"), "utf8")), nm = data.drugs.filter((x) => x.id !== d.id).map((x) => x.name.toLowerCase().split(" (")[0]);
  for (const g of ["adult", "paeds"]) for (const b of p[g] || []) for (const r of b.routes) for (const l of r.lines) {
    const a = D.parse(l, nm); if (!a.length) { if (/\/(kg|m2|m²)|per kg/.test(l)) none.push(d.id + " | " + l); continue; } n += a.length;
    const hb = D.both(D.bandOf(b.for), D.bandOf((r.route.match(/\([^)]*\)/g) || []).join(" ")));
    console.log(`${d.id} ${g[0]}${f(hb)} | ${l}\n     ` + a.map((x) => `${x.limit ? "LIMIT " : ""}${x.equiv ? "EQUIV " : ""}${x.least ? "LEAST " : ""}${x.other ? "[" + x.about + "] " : ""}${x.lo}-${x.hi} ${x.unit}/${x.of}/${x.per}${x.n ? " n" + x.n.map((v) => +v.toFixed(1)) : ""}${x.cap ? " cap" + x.cap.v + x.cap.unit + "/" + x.cap.per : ""}${x.range ? " r" + x.range : ""}${x.same != null ? " same" + x.same : ""}${f(x.band)}`).join("  ;  "));
  }
}
console.log("\nNOT READ (" + none.length + ")\n" + none.join("\n")); console.log(n, "amounts");
