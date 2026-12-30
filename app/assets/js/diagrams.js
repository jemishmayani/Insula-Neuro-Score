/* Measurement diagrams for imaging-based scores: where to place the calipers and lines.
   Schematic, not to scale. Colours come only from tokens through the .dg-* classes in components.css.
   Elements with data-v="<option value>" light up when that grade is chosen; data-k="<input id>" lights up
   while that measurement is being typed. Nothing here changes a result. */
(function (global) {
  "use strict";
  function svg(id, vb, label, body) {
    return '<svg class="diagram-svg" data-diagram="' + id + '" viewBox="' + vb + '" role="img" aria-label="' + label + '" xmlns="http://www.w3.org/2000/svg">' + body + "</svg>";
  }
  function t(x, y, s, cls, anchor) { return '<text class="dg-t' + (cls ? " " + cls : "") + '" x="' + x + '" y="' + y + '"' + (anchor ? ' text-anchor="' + anchor + '"' : "") + ">" + s + "</text>"; }
  function cap(x1, y1, x2, y2, cls, k) {   // caliper line with end ticks, perpendicular to the line
    var dx = x2 - x1, dy = y2 - y1, L = Math.sqrt(dx * dx + dy * dy) || 1, nx = -dy / L * 5, ny = dx / L * 5;
    var f = function (n) { return Math.round(n * 10) / 10; };
    return '<g class="dg-cap ' + cls + '"' + (k ? ' data-k="' + k + '"' : "") + '><line x1="' + f(x1) + '" y1="' + f(y1) + '" x2="' + f(x2) + '" y2="' + f(y2) + '"/>' +
      '<line x1="' + f(x1 - nx) + '" y1="' + f(y1 - ny) + '" x2="' + f(x1 + nx) + '" y2="' + f(y1 + ny) + '"/><line x1="' + f(x2 - nx) + '" y1="' + f(y2 - ny) + '" x2="' + f(x2 + nx) + '" y2="' + f(y2 + ny) + '"/></g>';
  }

  var D = {};

  /* ABC/2: index slice (A, B at 90°) and the slice stack for C (Kothari weighting, as in the score's version note). */
  D.ichvolume = {
    title: "How to measure A, B and C",
    caption: "A and B on the axial slice with the largest haematoma area, B at 90° to A. C = weighted slice count × slice thickness. Enter all three in cm.",
    svg: function () {
      var slices = "", w = [0, 0.5, 1, 1, 1, 1, 0.5, 0], y0 = 46;
      w.forEach(function (v, i) {
        var y = y0 + i * 14;
        slices += '<line class="dg-slice" x1="196" y1="' + y + '" x2="292" y2="' + y + '"/>' + t(304, y + 11, v === 0.5 ? "½" : String(v), "dg-m dg-small", "middle");
      });
      return svg("ichvolume", "0 0 340 210", "ABC/2: A is the longest haematoma diameter on the largest axial slice, B the longest diameter at 90 degrees to A on the same slice, C the weighted number of slices times slice thickness",
        /* left: axial index slice */
        '<ellipse class="dg-bone" cx="88" cy="100" rx="68" ry="84"/><ellipse class="dg-brain" cx="88" cy="100" rx="61" ry="77"/>' +
        '<line class="dg-mid" x1="88" y1="26" x2="88" y2="174"/>' +
        '<ellipse class="dg-clot" cx="104" cy="88" rx="31" ry="19" transform="rotate(-25 104 88)"/>' +
        cap(75.9, 101.1, 132.1, 74.9, "dg-a", "a") + cap(96, 70.8, 112, 105.2, "dg-b", "b") +
        '<path class="dg-right" d="M108.5 86.1 L106.4 81.6 L110.9 79.5"/>' +
        t(140, 72, "A", "dg-a-t") + t(112, 122, "B", "dg-b-t") + t(116, 70, "90°", "dg-small dg-m") + t(88, 202, "Largest axial slice", "dg-m dg-small", "middle") +
        /* right: slice stack for C */
        '<ellipse class="dg-clot" cx="244" cy="102" rx="38" ry="54"/>' + slices +
        cap(322, 50, 322, 154, "dg-c", "c") + t(316, 108, "C", "dg-c-t", "end") +
        t(244, 182, "Slice weight: ≥75% = 1", "dg-m dg-small", "middle") + t(244, 196, "25–75% = ½ · <25% = 0", "dg-m dg-small", "middle"));
    }
  };

  /* Knosp (modified, Micko 2015): coronal MRI, lines through the supraclinoid and intracavernous ICA. One side shown. */
  D.knosp = {
    title: "Where the Knosp lines go",
    caption: "Coronal T1 with contrast, on a slice showing both the supraclinoid and the intracavernous ICA. Lines join their medial walls, centres and lateral walls. One side shown.",
    svg: function () {
      var X = function (x1, x2, y) { return Math.round((x1 + (x2 - x1) * (y - 80) / 75) * 10) / 10; };
      var m = [X(192, 200, 40), X(192, 200, 196)], c = [X(205, 215, 40), X(205, 215, 196)], l = [X(218, 230, 40), X(218, 230, 196)];
      var poly = function (v, p) { return '<polygon class="dg-zone" data-v="' + v + '" points="' + p + '"/>'; };
      return svg("knosp", "0 0 320 240", "Knosp grading on coronal MRI: medial tangent, intercarotid line and lateral tangent drawn through the supraclinoid and intracavernous internal carotid artery; zones 0, 1, 2, 3A above and 3B below the intracavernous ICA, and 4 for complete encasement",
        poly("1", "120,40 " + m[0] + ",40 " + m[1] + ",196 120,196") +
        poly("2", m[0] + ",40 " + c[0] + ",40 " + c[1] + ",196 " + m[1] + ",196") +
        poly("3", c[0] + ",40 " + l[0] + ",40 " + l[1] + ",196 " + c[1] + ",196") +
        poly("4", l[0] + ",40 300,40 300,155 230,155") + poly("5", "230,155 300,155 300,196 " + l[1] + ",196") +
        '<path class="dg-bone" d="M70 150 Q70 190 130 192 Q190 190 190 150"/><rect class="dg-sinus" x="74" y="196" width="112" height="26" rx="6"/>' +
        '<ellipse class="dg-nerve" cx="130" cy="34" rx="34" ry="9"/>' + t(130, 18, "Optic chiasm", "dg-m dg-small", "middle") +
        '<path class="dg-mass" d="M96 150 Q92 100 130 92 Q172 96 178 128 Q182 168 130 176 Q100 174 96 150Z"/>' + t(136, 140, "Tumour", "dg-small", "middle") +
        '<path class="dg-dura" d="M236 58 Q268 110 262 196"/>' +
        '<circle class="dg-ica" cx="205" cy="80" r="13"/><circle class="dg-ica" cx="215" cy="155" r="15"/>' +
        '<circle class="dg-ring" data-v="6" cx="215" cy="155" r="22"/>' +
        '<line class="dg-tan dg-tan-m" x1="' + m[0] + '" y1="40" x2="' + m[1] + '" y2="196"/>' +
        '<line class="dg-tan dg-tan-c" x1="' + c[0] + '" y1="40" x2="' + c[1] + '" y2="196"/>' +
        '<line class="dg-tan dg-tan-l" x1="' + l[0] + '" y1="40" x2="' + l[1] + '" y2="196"/>' +
        t(188, 60, "Supraclinoid ICA", "dg-small", "end") + t(240, 136, "Cavernous", "dg-small") + t(240, 148, "ICA", "dg-small") +
        t(m[1] - 3, 212, "M", "dg-small", "middle") + t(c[1] + 2, 212, "C", "dg-small", "middle") + t(l[1] + 6, 212, "L", "dg-small", "middle") +
        t(184, 90, "0", "dg-z", "middle") + t(193, 62, "1", "dg-z", "middle") + t(206, 62, "2", "dg-z", "middle") + t(276, 84, "3A", "dg-z", "middle") + t(286, 190, "3B", "dg-z", "middle") +
        t(238, 172, "4 = encased", "dg-small dg-m") +
        t(10, 234, "M medial tangent · C intercarotid line · L lateral tangent", "dg-m dg-small"));
    }
  };

  /* Meyerding: slip of the upper vertebra as a share of the lower vertebra's superior endplate. */
  D.meyerding = {
    title: "How to measure the slip",
    caption: "Lateral view at the slipped level. Divide the superior endplate of the lower vertebra into quarters and see where the posterior-inferior corner of the upper vertebra lies.",
    svg: function () {
      var band = function (v, x, w) { return '<rect class="dg-zone" data-v="' + v + '" x="' + x + '" y="152" width="' + w + '" height="22"/>'; };
      return svg("meyerding", "0 0 300 240", "Meyerding grading on a lateral view: the superior endplate of the lower vertebra is divided into quarters, grades I to IV, with grade V beyond it; the posterior-inferior corner of the slipped vertebra above is dropped onto this scale",
        band("1", 50, 35) + band("2", 85, 35) + band("3", 120, 35) + band("4", 155, 35) + band("5", 190, 60) +
        '<path class="dg-vert" d="M50 150 L190 150 L194 210 L54 214 Z"/>' + t(122, 200, "Lower vertebra", "dg-small", "middle") +
        '<rect class="dg-vert" x="96" y="66" width="136" height="76" rx="6"/>' + t(164, 108, "Slipped vertebra", "dg-small", "middle") +
        '<line class="dg-ref" x1="50" y1="40" x2="50" y2="226"/>' + t(46, 36, "Posterior line", "dg-small dg-m") +
        '<line class="dg-tick" x1="85" y1="146" x2="85" y2="176"/><line class="dg-tick" x1="120" y1="146" x2="120" y2="176"/><line class="dg-tick" x1="155" y1="146" x2="155" y2="176"/><line class="dg-tick" x1="190" y1="146" x2="190" y2="176"/>' +
        t(67, 168, "I", "dg-z", "middle") + t(102, 168, "II", "dg-z", "middle") + t(137, 168, "III", "dg-z", "middle") + t(172, 168, "IV", "dg-z", "middle") + t(220, 168, "V", "dg-z", "middle") +
        cap(50, 58, 96, 58, "dg-a") + '<line class="dg-drop" x1="96" y1="142" x2="96" y2="150"/><circle class="dg-dot" cx="96" cy="142" r="4"/>' +
        t(73, 52, "slip", "dg-small dg-a-t", "middle") + t(60, 138, "P", "dg-a-t") +
        t(150, 232, "P = back lower corner of the slipped vertebra", "dg-m dg-small", "middle") + t(292, 36, "Anterior →", "dg-m dg-small", "end"));
    }
  };

  /* Anderson and D'Alonzo: fracture level on the dens (coronal, open-mouth view). */
  D.andersondalonzo = {
    title: "Fracture level on the dens",
    caption: "Coronal (open-mouth) view of C2. Type I: tip of the dens. Type II: base of the dens. Type III: extends into the body of C2.",
    svg: function () {
      return svg("andersondalonzo", "0 0 260 230", "Anderson and D'Alonzo types on a coronal view of C2: type I through the tip of the dens, type II across the base of the dens, type III into the body of C2",
        '<path class="dg-vert" d="M104 132 L104 52 Q104 26 130 26 Q156 26 156 52 L156 132 Q190 134 206 150 L206 200 L54 200 L54 150 Q70 134 104 132Z"/>' +
        t(130, 186, "Body of C2", "dg-small dg-m", "middle") + t(130, 92, "Dens", "dg-small dg-m", "middle") +
        '<g class="dg-frac" data-v="1"><path d="M106 50 L154 40"/></g>' +
        '<g class="dg-frac" data-v="2"><path d="M104 126 L156 124"/></g>' +
        '<g class="dg-frac" data-v="3"><path d="M92 142 Q130 166 170 142"/></g>' +
        t(166, 44, "I · tip", "dg-z") + t(166, 128, "II · base", "dg-z") + t(178, 162, "III · body", "dg-z"));
    }
  };


  /* Lateral ventricles on an axial slice (schematic): frontal horns forward (top), occipital horns behind (bottom). */
  function ventricles(occ) {
    return '<path class="dg-csf" d="M138 70 Q112 66 104 84 Q100 102 116 112 L134 118 L136 96 Z"/><path class="dg-csf" d="M142 70 Q168 66 176 84 Q180 102 164 112 L146 118 L144 96 Z"/>' +
      (occ ? '<path class="dg-csf" d="M134 118 Q112 130 108 158 Q106 176 118 184 Q126 168 134 150 Z"/><path class="dg-csf" d="M146 118 Q168 130 172 158 Q174 176 162 184 Q154 168 146 150 Z"/>' : '<path class="dg-csf" d="M134 116 L124 168 Q128 174 133 170 L138 118 Z"/><path class="dg-csf" d="M146 116 L156 168 Q152 174 147 170 L142 118 Z"/>');
  }
  D.evans = {
    title: "How to measure the Evans index",
    caption: "Axial slice where the frontal horns are widest. A: widest span between the lateral walls of the frontal horns. B: widest inner-table skull diameter on the same slice. Evans index = A ÷ B.",
    svg: function () {
      return svg("evans", "0 0 280 230", "Evans index on an axial slice: A spans the lateral walls of the frontal horns at their widest; B spans the inner table of the skull at its widest on the same slice",
        '<ellipse class="dg-bone" cx="140" cy="118" rx="104" ry="100"/><ellipse class="dg-brain" cx="140" cy="118" rx="97" ry="93"/>' +
        '<line class="dg-mid" x1="140" y1="26" x2="140" y2="210"/>' + ventricles(false) +
        cap(102, 92, 178, 92, "dg-a", "fh") + t(140, 86, "A", "dg-a-t", "middle") +
        cap(43, 128, 237, 128, "dg-b", "sk") + t(140, 146, "B (inner table, same slice)", "dg-b-t dg-small", "middle") +
        t(140, 18, "Front", "dg-m dg-small", "middle"));
    }
  };
  D.fohr = {
    title: "How to measure FOHR",
    caption: "F: widest frontal horn span. O: widest occipital horn span (often on a different slice). B: widest biparietal inner-table diameter. FOHR = (F + O) ÷ (2 × B). Shown on one composite slice.",
    svg: function () {
      return svg("fohr", "0 0 280 230", "Frontal and occipital horn ratio: F spans the frontal horns at their widest, O spans the occipital horns at their widest, B is the widest biparietal inner-table diameter",
        '<ellipse class="dg-bone" cx="140" cy="118" rx="104" ry="100"/><ellipse class="dg-brain" cx="140" cy="118" rx="97" ry="93"/>' +
        '<line class="dg-mid" x1="140" y1="26" x2="140" y2="210"/>' + ventricles(true) +
        cap(102, 88, 178, 88, "dg-a", "f") + t(140, 82, "F", "dg-a-t", "middle") +
        cap(106, 170, 174, 170, "dg-c", "oc") + t(140, 196, "O", "dg-c-t", "middle") +
        cap(43, 126, 237, 126, "dg-b", "bpd") + t(206, 120, "B", "dg-b-t", "middle") +
        t(140, 18, "Front", "dg-m dg-small", "middle"));
    }
  };

  function html(id, live) {   // live: beside the options, where a tap can answer
    var d = D[id]; if (!d) return ""; if (d.html) return d.html(id, live);
    return '<figure class="diagram" data-diagram-for="' + id + '">' + d.svg() + '<figcaption class="diagram-cap">' + d.caption + " Schematic, not to scale.</figcaption></figure>";
  }
  function sync(root, id, answers, focusKey) {
    if (!D[id] || !root) return;
    var fig = root.querySelector('[data-diagram-for="' + id + '"]'); if (!fig) return;
    if (D[id].sync) return D[id].sync(fig, answers);
    var vals = {}; Object.keys(answers || {}).forEach(function (k) { var v = answers[k]; if (v != null && typeof v !== "object") vals[String(v)] = true; });
    [].forEach.call(fig.querySelectorAll("[data-v]"), function (e) { e.classList.toggle("is-hl", !!vals[e.getAttribute("data-v")]); });
    [].forEach.call(fig.querySelectorAll("[data-k]"), function (e) { e.classList.toggle("is-hl", e.getAttribute("data-k") === focusKey); });
  }
  global.Diagrams = { has: function (id) { return !!D[id]; }, get: function (id) { return D[id]; }, title: function (id) { return D[id] ? D[id].title : ""; }, html: html, sync: sync, add: function (id, d) { D[id] = d; } };
})(window);
