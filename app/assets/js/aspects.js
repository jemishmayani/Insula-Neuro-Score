/* ASPECTS slice viewer. One axial slice at a time, with the scored regions of one side outlined; tapping a region presses its option in
   the list below, which stays the accessible way to answer. Slices and regions: js/aspects-data.js (content_src/scans/build_aspects.py).
   The slice keeps fixed CT greys in both themes and is viewed the usual way, patient's right on the left. Side and level stay in memory only. */
(function (global) {
  "use strict";
  var A = global.AspectsData, LEVELS = { low: ["Basal ganglia", "Deep, M1–M3"], high: ["Level above", "M4–M6"] };
  var NAMES = { c: "C", l: "L", ic: "IC", i: "I" }, SPOT = { ic: [67, 354], i: [183, 338], l: [128, 345], m1: [186, 170], m3: [226, 570], m4: [186, 235], m6: [214, 600] };   // label places, where the centre is not the best one
  var LAYERS = { low: ["skull", "csf", "white", "cortex", "tract", "deep", "vent", "chor"], high: ["skull", "csf", "cortex", "white", "vent"] }, VIEW = "-356 -18 712 888";
  var state = { side: "R", level: "low", marked: {} };

  function path(cls, d, extra) { return '<path class="' + cls + '" fill-rule="evenodd"' + (extra || "") + ' d="' + d + '"/>'; }
  function base(level) {   // each layer on both sides before the next, so no seam shows in the midline
    return LAYERS[level].map(function (k) { var p = path("as-" + k, A[level][k]); return p + '<g transform="scale(-1 1)">' + p + "</g>"; }).join("");
  }
  function regions(level, side) {
    var s = side === "L" ? 1 : -1;
    return '<g transform="scale(' + s + ' 1)">' + Object.keys(A[level].reg).map(function (k) { return path("as-reg" + (state.marked[k] ? " is-hl" : ""), A[level].reg[k], ' data-reg="' + k + '"'); }).join("") + "</g>";
  }
  function stage() {
    var L = state.level, s = state.side === "L" ? 1 : -1, low = L === "low";
    return '<svg class="as-slice" viewBox="' + VIEW + '" role="img" aria-label="' + (low ? "Axial slice at the level of the basal ganglia. Outlined: caudate, lentiform nucleus, internal capsule, insular ribbon, and M1, M2 and M3 from front to back"
      : "Axial slice above the basal ganglia, through the bodies of the lateral ventricles. Outlined: M4, M5 and M6 from front to back") + '"><use href="#as-base-' + L + '"/>' + regions(L, state.side) +
      Object.keys(A[L].reg).map(function (k) { var c = SPOT[k] || A[L].at[k]; return '<text class="as-lab' + (state.marked[k] ? " is-hl" : "") + '" data-reg="' + k + '" x="' + s * c[0] + '" y="' + (c[1] + 9) + '">' + (NAMES[k] || k.toUpperCase()) + "</text>"; }).join("") +
      '<text class="as-side" x="-322" y="38">R</text><text class="as-side" x="322" y="38">L</text></svg>';
  }
  function thumb(level) { return '<svg class="as-thumb" viewBox="' + VIEW + '" aria-hidden="true"><use href="#as-base-' + level + '"/>' + regions(level, state.side) + "</svg>"; }
  function levels() {
    return Object.keys(LEVELS).map(function (k) { var on = state.level === k; return '<button type="button" class="as-level' + (on ? " is-on" : "") + '" data-as-level="' + k + '" aria-pressed="' + on + '">' + thumb(k) + "<span><b>" + LEVELS[k][0] + "</b><small>" + LEVELS[k][1] + "</small></span></button>"; }).join("");
  }
  function html(id, live) {
    state = { side: "R", level: "low", marked: {} };
    return '<figure class="diagram as-view" data-diagram-for="aspects"><svg class="as-defs" aria-hidden="true" focusable="false"><defs>' + Object.keys(LEVELS).map(function (k) { return '<g id="as-base-' + k + '">' + base(k) + "</g>"; }).join("") + "</defs></svg>" +
      '<div class="segmented" role="group" aria-label="Side of the stroke">' + [["R", "Right stroke"], ["L", "Left stroke"]].map(function (x, i) { return '<button type="button" data-as-side="' + x[0] + '" aria-pressed="' + !i + '"' + (i ? "" : ' class="is-on"') + ">" + x[1] + "</button>"; }).join("") + "</div>" +
      '<div class="as-stage' + (live ? " is-live" : "") + '">' + stage() + '</div><div class="as-levels" role="group" aria-label="Slice">' + levels() + "</div>" +
      '<figcaption class="diagram-cap">' + (live ? "Tap a region to mark it. " : "") + "Shown as on CT. Borders between the M regions are approximate.</figcaption></figure>";
  }
  function paint(fig) { fig.querySelector(".as-stage").innerHTML = stage(); fig.querySelector(".as-levels").innerHTML = levels(); }
  function sync(fig, answers) {
    state.marked = {}; [].concat((answers || {}).regions || []).forEach(function (k) { state.marked[k] = true; });
    [].forEach.call(fig.querySelectorAll("[data-reg]"), function (e) { e.classList.toggle("is-hl", !!state.marked[e.getAttribute("data-reg")]); });
  }
  document.addEventListener("click", function (ev) {
    var x = ev.target, fig = x.closest && x.closest(".as-view"); if (!fig) return;
    var side = x.closest("[data-as-side]"), level = x.closest("[data-as-level]"), reg = x.closest(".as-stage.is-live [data-reg]"), f = level && level.getAttribute("data-as-level");
    if (side) {
      state.side = side.getAttribute("data-as-side");
      [].forEach.call(fig.querySelectorAll("[data-as-side]"), function (o) { o.classList.toggle("is-on", o === side); o.setAttribute("aria-pressed", String(o === side)); });
      paint(fig);
    } else if (f) { state.level = f; paint(fig); fig.querySelector('[data-as-level="' + f + '"]').focus({ preventScroll: true }); }
    else if (reg) { var form = fig.closest(".calc-inputs"), inp = form && form.querySelector('.field[data-field="regions"] input[value="' + reg.getAttribute("data-reg") + '"]'); if (inp) inp.click(); }
  });
  global.Diagrams.add("aspects", { title: "Find the region on the scan", html: html, sync: sync });
})(window);
