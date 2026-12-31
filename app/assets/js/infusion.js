/* =========================================================================
   Insula Neuro Score — Infusions: pump rates, dilution, loading doses.
   Three views over one set of inputs: Pump rate (dose → mL/h or mL/h → dose), Prepare (what to draw up and add) and Loading dose.
   A result shows only after the units have been confirmed, and is always worked backwards by a separate sum (engine/infusion.js).
   Drug ranges and limits: content/infusions.json, each quoted from the drug's own page.
   What is typed stays in memory and is dropped when the page is left.
   ========================================================================= */
(function (global) {
  "use strict";
  var UI = global.UI, I = global.InfusionCalc, esc = UI.esc, LIST = null, LOADING = null, S;
  function fresh() { return { view: "rate", drug: "", dir: "dose", kg: "", amount: "", unit: "mg", volume: "50", dose: "", doseUnit: "micrograms/kg/min", mlh: "", stockAmount: "", stockUnit: "mg", stockVolume: "", ld: "", ldUnit: "mg", ldKg: true, ldMin: "", ldMax: "", own: "", ok: "" }; }
  S = fresh();
  function drug() { return LIST && LIST.filter(function (d) { return d.id === S.drug; })[0] || null; }
  function load() {
    if (!LOADING) LOADING = fetch("content/infusions.json", { cache: "no-store" }).then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); }).then(function (d) { LIST = d.drugs; return LIST; }).catch(function (e) { LOADING = null; throw e; });
    return LOADING;
  }
  function setDrug(id) {
    var keep = { view: S.view, dir: S.dir, kg: S.kg }; S = Object.assign(fresh(), keep); S.drug = id; var d = drug(); if (!d) return;
    S.doseUnit = d.unit; mix(d.mixes[0]);
    if (d.stock) { S.stockAmount = String(d.stock[0]); S.stockUnit = d.stock[1]; S.stockVolume = String(d.stock[2]); }
    if (d.load) { S.ld = String(d.load[0]); S.ldUnit = d.load[1]; S.ldKg = d.load[2]; S.ldMin = String(d.load[3] || ""); S.ldMax = d.load[4] ? String(d.load[4]) : ""; }
  }
  function mix(m) { S.amount = String(m[0]); S.unit = m[1]; S.volume = String(m[2]); }
  function pick(id) { S = fresh(); S.want = id; if (LIST) { delete S.want; setDrug(id); } }

  /* ---- pieces ---- */
  function units(list, val, key, label) {
    return '<select class="inf-unit" data-k="' + key + '" aria-label="' + esc(label) + '">' + list.map(function (u) { return '<option' + (u === val ? " selected" : "") + ">" + esc(u) + "</option>"; }).join("") + "</select>";
  }
  function field(key, label, unit, ph) {
    return '<div class="inf-f' + (unit.indexOf("<select") === 0 ? " has-unit" : "") + '"><label for="inf-' + key + '">' + esc(label) + '</label><div class="input-shell"><input id="inf-' + key + '" data-k="' + key + '" type="text" inputmode="decimal" autocomplete="off" value="' + esc(S[key]) + '" placeholder="' + esc(ph || "") + '">' +
      (unit.indexOf("<select") === 0 ? unit : '<span class="inf-u">' + esc(unit) + "</span>") + "</div></div>";
  }
  function mixBox(title) {
    var d = drug(), chips = d && d.mixes.length > 1 ? '<div class="chip-row inf-mixes" role="group" aria-label="Example mixes">' + d.mixes.map(function (m) {
      return '<button type="button" class="chip" data-inf="mix" data-v="' + esc(JSON.stringify(m)) + '" aria-pressed="' + (I.num(S.amount) === m[0] && S.unit === m[1] && I.num(S.volume) === m[2]) + '">' + esc(m[0] + " " + m[1] + " in " + m[2] + " mL") + "</button>"; }).join("") + "</div>" : "";
    return '<fieldset class="inf-set"><legend>' + title + "</legend>" + chips + '<div class="inf-grid">' + field("amount", "Drug in it", units(I.AMOUNTS, S.unit, "unit", "Unit of the drug amount"), "e.g. 4") + field("volume", "Final volume", "mL", "e.g. 50") + '</div><p class="field-help" data-out="conc"></p></fieldset>';
  }
  function body() {
    if (!LIST) {
      load().then(function () { if (S.want) { var w = S.want; delete S.want; setDrug(w); } redraw(); }).catch(function () {
        var h = document.getElementById("inf-host"); if (h) h.innerHTML = UI.ErrorState({ title: "The drug list could not be loaded", message: "Close this page and open it again." }); });
      return '<div id="inf-host">' + UI.LoadingState({ message: "Loading…", rows: 3 }) + "</div>";
    }
    return '<div id="inf-host">' + inner() + "</div>";
  }
  /** The drug page gives its range per kg and the dose is not per kg, or the other way round: only a weight can compare them. */
  function crossKg(d, u) { var r = d && (d.lo != null || d.hi != null || d.max) && I.unit(d.unit); return !!(r && u && r.kind === u.kind && r.perKg !== u.perKg); }
  function inner() {
    var d = drug(), groups = []; LIST.forEach(function (x) { if (groups.indexOf(x.group) < 0) groups.push(x.group); });
    var u = I.unit(S.doseUnit), kg = field("kg", "Weight", "kg", "e.g. 70");
    var head = '<nav class="segmented inf-views" aria-label="What to work out">' + [["rate", "Pump rate"], ["prepare", "Prepare"], ["load", "Loading dose"]].map(function (v) {
      return '<button type="button" data-inf="view" data-v="' + v[0] + '" aria-pressed="' + (S.view === v[0]) + '">' + v[1] + "</button>"; }).join("") + "</nav>";
    var sel = '<div class="inf-f"><label for="inf-drug">Drug</label><select id="inf-drug" class="inf-drug" data-k="drug"><option value="">Other drug (enter everything)</option>' + groups.map(function (g) {
      return '<optgroup label="' + esc(g) + '">' + LIST.filter(function (x) { return x.group === g; }).map(function (x) { return '<option value="' + x.id + '"' + (x.id === S.drug ? " selected" : "") + ">" + esc(x.name) + "</option>"; }).join("") + "</optgroup>"; }).join("") + "</select>" +
      (d ? '<p class="field-help">' + (d.lo != null || d.hi != null ? "Usual range " + (d.lo != null && d.lo !== d.hi ? I.fmt(d.lo) + " to " : d.lo == null ? "up to " : "") + I.fmt(d.hi) + " " + esc(d.unit) + ". " : "") + (d.max ? "Maximum " + I.fmt(d.max) + " " + esc(d.unit) + ". " : "") + esc(d.note || "") + ' <a href="#/drugs/d/' + d.id + '" data-nav>Drug page</a></p>' : "") + "</div>";
    var main = "";
    if (S.view === "rate") main = '<div class="segmented inf-dir" role="group" aria-label="Direction">' + [["dose", "Dose to mL/h"], ["mlh", "mL/h to dose"]].map(function (v) { return '<button type="button" data-inf="dir" data-v="' + v[0] + '" aria-pressed="' + (S.dir === v[0]) + '">' + v[1] + "</button>"; }).join("") + "</div>" +
      mixBox("In the syringe or bag") + '<div class="inf-grid">' + (u && u.perKg ? kg : crossKg(d, u) ? field("kg", "Weight, to check the range", "kg", "e.g. 70") : "") + (S.dir === "dose" ? field("dose", "Dose", units(I.DOSE_UNITS, S.doseUnit, "doseUnit", "Dose unit"), "e.g. 0.1") : field("mlh", "Pump is running at", "mL/h", "e.g. 5") + '<div class="inf-f"><label for="inf-du">Show the dose in</label>' + units(I.DOSE_UNITS, S.doseUnit, "doseUnit", "Dose unit").replace("<select ", '<select id="inf-du" ') + "</div>") + "</div>";
    if (S.view === "prepare") main = mixBox("What you want in the syringe or bag") + '<fieldset class="inf-set"><legend>One ampoule or vial contains</legend><div class="inf-grid">' + field("stockAmount", "Drug", units(I.AMOUNTS, S.stockUnit, "stockUnit", "Unit on the ampoule"), "e.g. 4") + field("stockVolume", "In", "mL", "e.g. 4") + "</div></fieldset>";
    if (S.view === "load") main = mixBox("In the syringe or bag") + '<fieldset class="inf-set"><legend>Loading dose</legend><div class="inf-grid">' + (S.ldKg ? kg : "") + field("ld", "Dose", units(I.AMOUNTS.filter(function (a) { return a !== "nanograms"; }).reduce(function (l, a) { return l.concat([a + "/kg", a]); }, []), S.ldUnit + (S.ldKg ? "/kg" : ""), "ldu", "Loading dose unit"), "e.g. 20") + field("ldMin", "Give it over", "minutes", "e.g. 10") + field("ldMax", "Maximum, optional", S.ldUnit, "") + "</div></fieldset>";
    return '<div class="inf">' + head + sel + main + '<div id="inf-out" aria-live="polite"></div><p class="drug-note">An aid to checking, not a prescription. Read the label, use your unit\'s standard mix, and have a second person check it.</p></div>';
  }
  function redraw(focus) {
    var h = document.getElementById("inf-host"); if (!h) return;
    h.innerHTML = inner(); if (UI.refreshSegs) UI.refreshSegs(); run();
    var f = focus && h.querySelector(focus); if (f) f.focus({ preventScroll: true });
  }

  /* ---- results ---- */
  function signature() { return S.view === "rate" ? [S.view, S.drug, S.unit, S.doseUnit, S.dir].join("|") : S.view === "prepare" ? [S.view, S.drug, S.unit, S.stockUnit].join("|") : [S.view, S.drug, S.unit, S.ldUnit, S.ldKg].join("|"); }
  function said(u) { return u.replace(/\//g, " per ").replace(/\bmin\b/, "minute").replace(/\bh$/, "hour"); }
  function line(k, v, big) { return '<div class="inf-line' + (big ? " is-main" : "") + '"><span>' + esc(k) + "</span><b>" + esc(v) + "</b></div>"; }
  function gate(text, html) {
    if (S.ok === signature()) return html;
    return '<div class="inf-gate"><p><b>Check the units first.</b> ' + esc(text) + "</p>" + UI.PrimaryButton({ label: "Units are right", icon: "target", act: "inf-confirm" }) + "</div>";
  }
  function notes(list) { return list.map(function (l) { return '<p class="inf-limit is-' + l.level + '"' + (l.level === "stop" ? ' role="alert"' : "") + ">" + UI.icon(l.level === "note" ? "info" : "warning") + "<span>" + esc(l.text) + ".</span></p>"; }).join(""); }
  function run() {
    var out = document.getElementById("inf-out"); if (!out) return;
    var m = { amount: S.amount, unit: S.unit, volume: S.volume }, c = I.conc(m), d = drug(), cEl = document.querySelector('#inf-host [data-out="conc"]');
    if (cEl) cEl.textContent = c > 0 ? "= " + I.concText(c, S.unit) : "";
    var pl = function (msg) { out.innerHTML = '<p class="inf-wait">' + esc(msg) + "</p>"; };
    // a number that can be read two ways ("1,000") is never used, and never left out in silence
    var used = [].map.call(document.querySelectorAll('#inf-host input[data-k]:not([data-k="own"])'), function (x) { return S[x.dataset.k]; }), unsure = global.Num.hintIn(used); if (unsure) return pl(unsure);
    if (S.view === "rate") {
      var o = { mix: m, kg: S.kg, doseUnit: S.doseUnit, dose: S.dose, mlh: S.mlh }, r = S.dir === "dose" ? I.rate(o) : I.dose(o); if (!r.ok) return pl(r.error);
      var mlh = S.dir === "dose" ? r.mlh : I.num(S.mlh), dose = S.dir === "dose" ? I.num(S.dose) : r.dose, chk = I.check(o, mlh), good = I.agrees(chk.dose, dose), kg = I.num(S.kg);
      var same = I.DOSE_UNITS.filter(function (x) { return x !== S.doseUnit; }).map(function (x) { return [x, I.convert(dose, S.doseUnit, x, kg)]; }).filter(function (x) { return isFinite(x[1]); });
      var lim = (crossKg(d, I.unit(S.doseUnit)) && !(kg >= 0.3 && kg <= 300) ? [{ level: "note", text: "Not checked against the drug page, whose range is in " + d.unit + ". Enter the weight to check it" }] : []).concat(I.limits(d, { dose: dose, doseUnit: S.doseUnit, kg: S.kg, mix: m })), set = Number(I.pump(mlh)), off = S.dir === "dose" && set > 0 && Math.abs(set - mlh) / mlh > 0.02;
      out.innerHTML = gate("The dose is in " + said(S.doseUnit) + ". The syringe or bag holds " + S.amount + " " + S.unit + " in " + S.volume + " mL.",
        '<section class="inf-result">' + (S.dir === "dose" ? line("Set the pump to", (mlh < 0.1 ? I.fmt(mlh) : I.pump(mlh)) + " mL/h", true) + line("Dose", I.fmt(dose) + " " + S.doseUnit) : line("Dose being given", I.fmt(dose) + " " + S.doseUnit, true) + line("Pump", I.fmt(mlh) + " mL/h")) +
        line("Strength", I.concText(c, S.unit)) + line("Lasts", hours(I.num(S.volume) / mlh)) + notes(lim) +
        (mlh < 1 ? '<p class="inf-limit is-note">' + UI.icon("info") + "<span>Under 1 mL/h is hard to deliver steadily. A weaker mix may be better.</span></p>" : "") + (off ? '<p class="inf-limit is-note">' + UI.icon("info") + "<span>Exact rate " + I.fmt(mlh) + " mL/h; the pump figure is rounded.</span></p>" : "") + "</section>" +
        UI.AccGroup(UI.Acc("inf-check", good ? "Worked backwards: it agrees" : "Worked backwards: it does not agree", '<ol class="inf-steps">' + chk.steps.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ol>" + ownBox(S.dir === "dose" ? "mL/h" : S.doseUnit), !good) +
          (same.length ? UI.Acc("inf-same", "The same rate in other units", '<div class="inf-same">' + same.map(function (x) { return line(x[0], I.fmt(x[1])); }).join("") + "</div>", false) : ""), false));
      own(S.dir === "dose" ? mlh : dose); return;
    }
    if (S.view === "prepare") {
      var po = { amount: S.amount, unit: S.unit, volume: S.volume, stock: { amount: S.stockAmount, unit: S.stockUnit, volume: S.stockVolume } }, p = I.prepare(po); if (!p.ok) return pl(p.error);
      var pc = I.checkPrepare(po, p.draw);
      var amp = p.ampoules, whole = Math.ceil(amp - 1e-9), back = I.num(S.stockAmount) / I.num(S.stockVolume) * p.draw, nm = d ? d.name : "Drug";
      var label = nm + " " + S.amount + " " + S.unit + " in " + S.volume + " mL = " + I.concText(p.conc, S.unit);
      out.innerHTML = gate("You want " + S.amount + " " + S.unit + ". The ampoule holds " + S.stockAmount + " " + S.stockUnit + " in " + S.stockVolume + " mL.",
        '<section class="inf-result">' + line("Draw up", I.fmt(p.draw) + " mL of drug", true) + line("Add diluent", I.fmt(p.diluent) + " mL") + line("Final volume", I.fmt(I.num(S.volume)) + " mL") + line("Ampoules or vials", I.fmt(amp) + (whole !== amp && Math.abs(whole - amp) > 1e-6 ? " (open " + whole + ")" : "")) + line("Strength", I.concText(p.conc, S.unit)) +
        notes(I.limits(d, { mix: m })) + '<p class="inf-label"><span>Syringe label</span><b>' + esc(label) + '</b></p><div class="btn-row">' + UI.SecondaryButton({ label: "Copy label", icon: "copy", act: "inf-copy", data: { text: label } }) + UI.SecondaryButton({ label: "Pump rate with this mix", icon: "drip", act: "inf-to-rate" }) + "</div></section>" +
        UI.AccGroup(UI.Acc("inf-check", pc.ok ? "Worked backwards: it agrees" : "Worked backwards: it does not agree", '<ol class="inf-steps"><li>' + esc(I.fmt(p.draw) + " mL × " + S.stockAmount + " " + S.stockUnit + " ÷ " + S.stockVolume + " mL = " + I.fmt(back) + " " + S.stockUnit + (S.stockUnit !== S.unit ? " = " + I.fmt(pc.held) + " " + S.unit : "")) + "</li><li>" + esc(I.fmt(p.draw) + " + " + I.fmt(p.diluent) + " = " + I.fmt(p.draw + p.diluent) + " mL") + "</li></ol>" + ownBox("mL of drug"), !pc.ok), false));
      own(p.draw); return;
    }
    var lo = { dose: S.ld, unit: S.ldUnit, perKg: S.ldKg, kg: S.kg, max: S.ldMax, mix: m, minutes: S.ldMin }, l = I.load(lo); if (!l.ok) return pl(l.error);
    var lc = I.checkLoad(lo, l.ml);
    var ll = I.limits(d, { mix: m }); if (l.ml > I.num(S.volume) * 1.0001) ll.push({ level: "warn", text: "This needs " + I.fmt(l.ml) + " mL, more than one syringe or bag of " + S.volume + " mL" });
    if (d && d.id === "phenytoin" && S.ldUnit === "mg" && l.perMin > 50.01) ll.push({ level: "stop", text: "Faster than 50 mg/min. Give it over at least " + Math.ceil(l.total / 50) + " minutes" });
    if (l.capped) ll.push({ level: "note", text: "Held at the maximum you entered, " + S.ldMax + " " + S.ldUnit });
    out.innerHTML = gate("The loading dose is in " + said(S.ldUnit + (S.ldKg ? "/kg" : "")) + (S.ldKg ? "" : " in total, not per kg") + ". The syringe or bag holds " + S.amount + " " + S.unit + " in " + S.volume + " mL.",
      '<section class="inf-result">' + line("Loading dose", I.fmt(l.total) + " " + S.ldUnit, true) + line("Volume", I.fmt(l.ml) + " mL") + (l.mlh > 0 ? line("Pump for " + S.ldMin + " min", I.pump(l.mlh) + " mL/h") + line("That is", I.fmt(l.perMin) + " " + S.ldUnit + "/min") : "") + notes(ll) +
      '<div class="btn-row">' + UI.SecondaryButton({ label: "Then the maintenance rate", icon: "drip", act: "inf-to-rate" }) + "</div></section>" +
      UI.AccGroup(UI.Acc("inf-check", lc.ok ? "Worked backwards: it agrees" : "Worked backwards: it does not agree", '<ol class="inf-steps"><li>' + esc(I.fmt(l.ml) + " mL × " + S.amount + " " + S.unit + " ÷ " + S.volume + " mL = " + I.fmt(l.ml * I.num(S.amount) / I.num(S.volume)) + " " + S.unit) + "</li>" + (S.ldKg ? "<li>" + esc("÷ " + S.kg + " kg = " + I.fmt(I.convert(l.total, S.ldUnit + "/h", S.unit + "/h") / I.num(S.kg)) + " " + S.unit + "/kg") + (l.capped ? " (held at the maximum)" : "") + "</li>" : "") + "</ol>" + ownBox("mL"), !lc.ok), false));
    own(l.ml);
  }
  function hours(h) {   // rounded to the minute first, so 1.999 h is "2 h", never "1 h 60 min"
    if (h >= 48) return I.fmt(h / 24) + " days";
    var m = Math.round(h * 60), H = Math.floor(m / 60); return m < 1 ? "under 1 min" : (H ? H + " h" + (m % 60 ? " " : "") : "") + (m % 60 ? m % 60 + " min" : "");
  }
  var OWN = NaN;
  function ownBox(u) { return '<div class="inf-own">' + field("own", "Second person: your own answer", u, "") + '<p class="field-help" id="inf-own-out" aria-live="polite"></p></div>'; }
  function own(v) { OWN = v; ownRun(); }
  function ownRun() {
    var e = document.getElementById("inf-own-out"), n = I.num(S.own); if (!e) return;
    e.textContent = !(n > 0) ? "Work it out on your own, then type it here." : Math.abs(n - OWN) / OWN <= 0.05 ? "Matches, within 5%." : "Does not match. Stop and find out why" + (Math.abs(Math.log10(n / OWN)) > 0.9 ? ": it is about " + I.fmt(n > OWN ? n / OWN : OWN / n) + " times " + (n > OWN ? "more" : "less") + "." : ".");
  }

  /* ---- events ---- */
  document.addEventListener("input", function (ev) {
    var t = ev.target; if (!t || !t.dataset || !t.dataset.k || !t.closest("#inf-host") || t.tagName === "SELECT") return;
    S[t.dataset.k] = t.value; if (t.dataset.k === "own") return ownRun();
    S.own = ""; run();
  });
  document.addEventListener("change", function (ev) {
    var t = ev.target; if (!t || t.tagName !== "SELECT" || !t.closest("#inf-host")) return;
    var k = t.dataset.k;
    if (k === "drug") { setDrug(t.value); return redraw("#inf-drug"); }
    if (k === "ldu") { S.ldKg = / *\/kg$/.test(t.value); S.ldUnit = t.value.replace("/kg", ""); return redraw('[data-k="ldu"]'); }
    S[k] = t.value; S.own = ""; redraw('[data-k="' + k + '"]');
  });
  document.addEventListener("click", function (ev) {
    var b = ev.target.closest && ev.target.closest("#inf-host [data-inf], #inf-host [data-act^='inf-']"); if (!b) return;
    var a = b.dataset.inf || b.dataset.act;
    if (a === "view" || a === "dir") { S[a] = b.dataset.v; S.own = ""; redraw('[data-inf="' + a + '"][data-v="' + b.dataset.v + '"]'); }
    else if (a === "mix") { mix(JSON.parse(b.dataset.v)); redraw('[data-inf="mix"][aria-pressed="true"]'); }
    else if (a === "inf-confirm") { S.ok = signature(); run(); var r = document.querySelector(".inf-result"); if (r) r.scrollIntoView({ block: "nearest" }); }
    else if (a === "inf-to-rate") { S.view = "rate"; S.dir = "dose"; redraw("#inf-dose"); }
    else if (a === "inf-copy") UI.copyText(b.dataset.text, function (ok) { b.querySelector("span").textContent = ok ? "Copied" : "Copy failed"; });
  });
  global.addEventListener("hashchange", function () { if (!/^#\/(infusion|drugs\/d)/.test(location.hash)) S = fresh(); });
  global.Infusion = { body: body, pick: pick, load: load, has: function (id) { return IDS.indexOf(id) >= 0; }, ids: function () { return IDS; }, after: run };
  /* the drugs in content/infusions.json (a test compares the two), so a drug page can offer the calculator before the list has loaded */
  var IDS = "noradrenaline adrenaline vasopressin dopamine dobutamine phenylephrine milrinone levosimendan propofol midazolam dexmedetomidine fentanyl remifentanil ketamine nicardipine labetalol clevidipine esmolol sodium-nitroprusside glyceryl-trinitrate nimodipine thiopental phenytoin levetiracetam valproate rocuronium cisatracurium vecuronium atracurium insulin-regular heparin argatroban tranexamic-acid amiodarone magnesium-sulfate potassium-chloride".split(" ");
})(window);
