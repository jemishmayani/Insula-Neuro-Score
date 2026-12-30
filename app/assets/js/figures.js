/* =========================================================================
   Insula Neuro Score — drawings for the Library (examination, neurophysiology, instruments, implants).
   Original line drawings made for this app. Schematic, not to scale. Colours come only from the .dg-* and .fg-* classes.
   Faces and bodies are seen from the front, so the patient's right is on the reader's left; every such drawing says so.
   ========================================================================= */
(function (global) {
  "use strict";
  var G = global.Diagrams;
  function svg(id, w, h, label, body) { return '<svg class="diagram-svg fg-svg" data-diagram="' + id + '" viewBox="0 0 ' + w + " " + h + '" role="img" aria-label="' + label + '" xmlns="http://www.w3.org/2000/svg">' + body + "</svg>"; }
  function t(x, y, s, cls, a) { return '<text class="dg-t' + (cls ? " " + cls : "") + '" x="' + x + '" y="' + y + '"' + (a ? ' text-anchor="' + a + '"' : "") + ">" + s + "</text>"; }
  function p(d, cls) { return '<path class="' + (cls || "fg-l") + '" d="' + d + '"/>'; }
  function c(x, y, r, cls) { return '<circle class="' + (cls || "fg-l") + '" cx="' + x + '" cy="' + y + '" r="' + r + '"/>'; }
  function add(id, w, h, title, caption, label, body) { G.add(id, { title: title, caption: caption, svg: function () { return svg(id, w, h, label, typeof body === "function" ? body() : body); } }); }

  /* ---- visual fields: as the patient sees them, left eye on the left ---- */
  add("visual-fields", 330, 366, "Field loss by site", "Fields as the patient sees them, left eye on the left. Dark means lost. All lesions are on the right side.",
    "Field loss for six sites. Right optic nerve: right eye blind. Chiasm: both temporal fields lost. Right optic tract: left half lost in both eyes. Right temporal lobe: left upper quarter lost in both. Right parietal lobe: left lower quarter lost in both. Right occipital lobe: left half lost in both with the centre spared.",
    function () {
      var R = 22, o = t(166, 14, "Left eye", "dg-small dg-m", "middle") + t(226, 14, "Right eye", "dg-small dg-m", "middle");
      var half = function (x, y, s) { return "M" + x + " " + (y - R) + "A" + R + " " + R + " 0 0 " + (s < 0 ? 0 : 1) + " " + x + " " + (y + R) + "Z"; };
      var quad = function (x, y, v) { return "M" + x + " " + y + "L" + x + " " + (y + v * R) + "A" + R + " " + R + " 0 0 " + (v < 0 ? 0 : 1) + " " + (x - R) + " " + y + "Z"; };
      [["1  Right optic nerve", ["", "full"]], ["2  Optic chiasm", [-1, 1]], ["3  Right optic tract", [-1, -1]], ["4  Right temporal lobe", ["up", "up"]], ["5  Right parietal lobe", ["dn", "dn"]], ["6  Right occipital lobe", ["mac", "mac"]]].forEach(function (r, i) {
        var y = 46 + i * 58; o += t(4, y + 4, r[0]);
        r[1].forEach(function (k, e) {
          var x = 166 + e * 60; o += c(x, y, R, "fg-field");
          if (k === "full") o += c(x, y, R, "fg-dark"); else if (k === -1 || k === 1) o += p(half(x, y, k), "fg-dark"); else if (k === "up") o += p(quad(x, y, -1), "fg-dark"); else if (k === "dn") o += p(quad(x, y, 1), "fg-dark");
          else if (k === "mac") o += p("M" + x + " " + (y - R) + "A" + R + " " + R + " 0 0 0 " + x + " " + (y + R) + "L" + x + " " + (y + 6) + "A6 6 0 0 1 " + x + " " + (y - 6) + "Z", "fg-dark");
          o += c(x, y, 1.6, "fg-dot");
        });
        o += t(258, y, ["One eye", "Bitemporal", "Left hemi-", "Left upper", "Left lower", "Centre"][i], "dg-small dg-m") + t(258, y + 13, ["blind", "", "anopia", "quarter", "quarter", "spared"][i], "dg-small dg-m");
      });
      return o;
    });

  /* ---- eye movements ---- */
  add("eye-movements", 340, 196, "The H test: which muscle in which direction", "Seen from the front. Each muscle is tested where it is the main mover. LR is supplied by VI, SO by IV, the rest by III.",
    "The six directions of gaze for each eye. Looking out: lateral rectus. Up and out: superior rectus. Down and out: inferior rectus. Looking in: medial rectus. Up and in: inferior oblique. Down and in: superior oblique.",
    function () {
      var eye = function (x, out) {   // out: direction of the temple on the page
        var L = function (dx, dy, s, n) { return p("M" + (x + dx * 24) + " " + (96 + dy * 17) + "L" + (x + dx * 48) + " " + (96 + dy * 48), "fg-arrow") + t(x + dx * 54, 96 + dy * 62 + 4, s, n || "", "middle"); };
        return p("M" + (x - 24) + " 96Q" + x + " 74 " + (x + 24) + " 96Q" + x + " 118 " + (x - 24) + " 96Z", "fg-eye") + c(x, 96, 10, "fg-iris") + c(x, 96, 4, "fg-pupil") +
          p("M" + (x + out * 27) + " 96H" + (x + out * 50), "fg-arrow") + t(x + out * 62, 100, "LR", "dg-a-t", "middle") + p("M" + (x - out * 27) + " 96H" + (x - out * 46), "fg-arrow") + t(x - out * 57, 100, "MR", "", "middle") +
          L(out, -1, "SR") + L(out, 1, "IR") + L(-out, -1, "IO") + L(-out, 1, "SO", "dg-a-t");
      };
      return t(84, 14, "Patient’s right eye", "dg-small dg-m", "middle") + t(256, 14, "Patient’s left eye", "dg-small dg-m", "middle") + eye(84, -1) + eye(256, 1) + p("M170 28V170", "dg-mid");
    });

  /* ---- pupils and lids ---- */
  add("pupil-patterns", 330, 330, "Pupils and lids", "Seen from the front, so the patient’s right eye is on the left. Lesion on the patient’s right where one side is affected.",
    "Six patterns. Normal: equal 3 to 4 mm. Right third nerve compression: lid down, pupil large and fixed. Right Horner syndrome: slight lid droop, small pupil, worse in the dark. Right Adie pupil: large, slow. Pontine lesion or opioid: both pinpoint. Midbrain lesion: both mid-sized and fixed.",
    function () {
      var eye = function (x, y, r, lid) { return p("M" + (x - 24) + " " + y + "Q" + x + " " + (y - 22) + " " + (x + 24) + " " + y + "Q" + x + " " + (y + 20) + " " + (x - 24) + " " + y + "Z", "fg-eye") + c(x, y - 1, 9.5, "fg-iris") + c(x, y - 1, r, "fg-pupil") + (lid ? p("M" + (x - 25) + " " + (y + 1) + "Q" + (x - 12) + " " + (y - 15) + " " + x + " " + (y - 15) + "Q" + (x + 12) + " " + (y - 15) + " " + (x + 25) + " " + (y + 1) + "Q" + x + " " + (y + (lid === 2 ? 6 : -7)) + " " + (x - 25) + " " + (y + 1) + "Z", "fg-lid") : ""); };
      var o = "";
      [["Normal", "Equal, brisk", 4, 4, 0], ["Third nerve compressed", "Large, fixed, lid down", 8, 4, 2], ["Horner syndrome", "Small, worse in the dark", 2.2, 4, 1], ["Adie pupil", "Large, very slow to light", 7.5, 4, 0], ["Pons, or opioid", "Both pinpoint", 1.4, 1.4, 0], ["Midbrain", "Both mid-sized, fixed", 5.4, 5.4, 0]].forEach(function (r, i) {
        var y = 28 + i * 54; o += eye(34, y, r[2], r[4]) + eye(96, y, r[3], 0) + t(136, y - 2, r[0]) + t(136, y + 13, r[1], "dg-small dg-m"); });
      return o;
    });

  /* ---- facial weakness ---- */
  add("facial-weakness", 330, 190, "Central or peripheral facial weakness", "Seen from the front. The patient’s right side is weak in both. Shaded: the weak part.",
    "Two faces. Central lesion: only the lower face is weak, the forehead still wrinkles and the eye closes. Peripheral lesion: the whole half of the face is weak, the forehead is smooth and the eye does not close.",
    function () {
      var face = function (x, per) {
        var o = p("M" + x + " 22C" + (x - 52) + " 22 " + (x - 54) + " 92 " + (x - 38) + " 122Q" + (x - 20) + " 152 " + x + " 152Q" + (x + 20) + " 152 " + (x + 38) + " 122C" + (x + 54) + " 92 " + (x + 52) + " 22 " + x + " 22Z", "fg-skin");
        o += per ? p("M" + x + " 22C" + (x - 52) + " 22 " + (x - 54) + " 92 " + (x - 38) + " 122Q" + (x - 20) + " 152 " + x + " 152Z", "fg-weak") : p("M" + (x - 45) + " 96Q" + (x - 43) + " 112 " + (x - 38) + " 122Q" + (x - 20) + " 152 " + x + " 152V96Z", "fg-weak");
        [0, 6, 12].forEach(function (d) { o += p("M" + (x + 7) + " " + (38 + d) + "Q" + (x + 20) + " " + (34 + d) + " " + (x + 33) + " " + (39 + d), "fg-thin"); if (!per) o += p("M" + (x - 7) + " " + (38 + d) + "Q" + (x - 20) + " " + (34 + d) + " " + (x - 33) + " " + (39 + d), "fg-thin"); });
        o += p("M" + (x + 9) + " 76Q" + (x + 20) + " 82 " + (x + 31) + " 76", "fg-l");   // good side closes
        o += per ? p("M" + (x - 32) + " 77Q" + (x - 20) + " 66 " + (x - 8) + " 77Q" + (x - 20) + " 86 " + (x - 32) + " 77Z", "fg-eye") + p("M" + (x - 25) + " 76A6 6 0 0 1 " + (x - 15) + " 76", "fg-l") : p("M" + (x - 31) + " 76Q" + (x - 20) + " 82 " + (x - 9) + " 76", "fg-l");
        o += p("M" + x + " 78V98L" + (x + 6) + " 101", "fg-l") + p("M" + (x - 20) + " 128Q" + (x - 6) + " 123 " + (x + 4) + " 121Q" + (x + 16) + " 120 " + (x + 24) + " 112", "fg-l");
        return o + p("M" + (x + 14) + " 100Q" + (x + 26) + " 104 " + (x + 28) + " 116", "fg-thin");
      };
      return t(84, 14, "Central (upper motor neurone)", "dg-small", "middle") + t(246, 14, "Peripheral (nerve)", "dg-small", "middle") + face(84, false) + face(246, true) + t(84, 170, "Forehead spared", "dg-small dg-m", "middle") + t(84, 184, "Lesion: left brain", "dg-small dg-m", "middle") + t(246, 170, "Whole side weak", "dg-small dg-m", "middle") + t(246, 184, "Lesion: right nerve or pons", "dg-small dg-m", "middle");
    });

  /* ---- body outline used by the sensory and dermatome drawings: centre x, top y, scale ---- */
  var BODY = "M0 0C-9 0 -12 8 -11 16C-10 23 -6 28 -5 31L-5 36C-14 40 -24 40 -28 48C-31 56 -33 78 -36 94C-39 108 -43 120 -46 132C-47 138 -44 143 -40 143C-36 142 -35 136 -33 130C-29 118 -25 108 -23 96L-20 74C-20 90 -21 104 -22 118C-23 136 -21 152 -19 166C-18 182 -20 200 -17 220C-16 230 -16 236 -18 242C-19 247 -8 247 -7 242C-6 226 -5 208 -4 190L0 134L4 190C5 208 6 226 7 242C8 247 19 247 18 242C16 236 16 230 17 220C20 200 18 182 19 166C21 152 23 136 22 118C21 104 20 90 20 74L23 96C25 108 29 118 33 130C35 136 36 142 40 143C44 143 47 138 46 132C43 120 39 108 36 94C33 78 31 56 28 48C24 40 14 40 5 36L5 31C6 28 10 23 11 16C12 8 9 0 0 0Z";
  var clipN = 0;
  function body(x, y, s, shades) {   // shades: [[class, svg shapes in body coordinates]]
    var id = "fgb" + (++clipN);
    return '<g transform="translate(' + x + " " + y + ") scale(" + s + ')"><clipPath id="' + id + '"><path d="' + BODY + '"/></clipPath><path class="fg-skin" d="' + BODY + '"/><g clip-path="url(#' + id + ')">' + shades.map(function (q) { return '<g class="' + q[0] + '">' + q[1] + "</g>"; }).join("") + '</g><path class="fg-outline" d="' + BODY + '"/></g>';
  }
  function r(x, y, w, h) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '"/>'; }
  add("sensory-patterns", 340, 452, "Patterns of sensory loss", "Seen from the front, so the patient’s right is on the left. Gold: all kinds of feeling. Red: pain and temperature. Blue-green: position and vibration.",
    "Six patterns: length-dependent neuropathy with glove and stocking loss; brain hemisphere with loss on one whole side; cord with loss below a level; half cord with loss of position on the lesion side and pain on the other; central cord cavity with a cape of pain loss; cauda equina with saddle loss.",
    function () {
      var X = [58, 170, 282], o = "", all = "fg-s1", pain = "fg-s2", pos = "fg-s3";
      var f = [["Nerves (length)", "Glove and stocking", [[all, r(-60, 108, 120, 40).replace('width="120"', 'width="30"') + r(30, 108, 30, 40) + r(-24, 196, 48, 60)]]],
        ["Left brain", "Whole right side", [[all, r(-60, -5, 60, 260)]]],
        ["Whole cord, T10", "All below the level", [[all, r(-22, 84, 44, 170)]]],
        ["Right half of cord", "Position right, pain left", [[pos, r(-22, 74, 22, 180)], [pain, r(0, 78, 22, 180)]]],
        ["Centre of cord", "Cape of pain loss", [[pain, r(-60, 32, 120, 34) + r(-60, 60, 38, 90) + r(22, 60, 38, 90)]]],
        ["Cauda equina", "Saddle", [[all, '<path d="M-9 122Q0 116 9 122L12 150Q4 146 0 156Q-4 146 -12 150Z"/>']]]];
      f.forEach(function (q, i) { var x = X[i % 3], y = i < 3 ? 6 : 232; o += body(x, y, 0.72, q[2]) + t(x, y + 194, q[0], "dg-small", "middle") + t(x, y + 208, q[1], "dg-small dg-m", "middle"); });
      return o;
    });
  add("dermatome-landmarks", 400, 300, "Dermatome landmarks", "Front view. One easy point for each level. Neighbouring dermatomes overlap, so a single root lesion gives a small patch of loss.",
    "Landmarks: C5 outer arm, C6 thumb, C7 middle finger, C8 little finger, T4 nipple, T10 navel, L1 groin, L2 and L3 front and inner thigh, L4 inner shin, L5 top of foot, S1 outer foot.",
    function () {
      var o = body(200, 8, 1.12, []), at = function (bx, by) { return [200 + bx * 1.12, 8 + by * 1.12]; };
      var L = [["C5", "outer upper arm", -30, 62, 0], ["C6", "thumb", -45, 131, 0], ["C7", "middle finger", -42, 141, 0], ["C8", "little finger", -37, 137, 0], ["L2", "front of thigh", -12, 150, 0], ["L4", "inner shin", -9, 208, 0], ["L5", "top of the foot", -12, 240, 0], ["T4", "nipple line", 10, 58, 1], ["T10", "navel", 2, 94, 1], ["L1", "groin", 9, 122, 1], ["L3", "inner knee", 7, 172, 1], ["S1", "outer foot", 17, 242, 1]];
      var yl = [60, 118, 144, 170, 202, 240, 276], yr = [70, 112, 148, 204, 280], a = 0, b = 0;
      L.forEach(function (q) { var P = at(q[2], q[3]), y = q[4] ? yr[b++] : yl[a++], x = q[4] ? 276 : 124;
        o += p("M" + P[0] + " " + P[1] + "L" + x + " " + (y - 4), "fg-lead") + c(P[0], P[1], 3, "fg-dot") + (q[4] ? t(x + 4, y, q[0], "dg-a-t") + t(x + 32, y, q[1], "dg-small dg-m") : t(x - 4, y, q[0], "dg-a-t", "end") + t(x - 28, y, q[1], "dg-small dg-m", "end")); });
      return o;
    });

  /* ---- reflex levels ---- */
  add("reflex-levels", 320, 330, "Reflexes and their levels", "The main root is first. A lost reflex points to its root or nerve; brisk reflexes begin below an upper motor neurone lesion.",
    "Reflex levels from the top: jaw jerk, pons, fifth nerve; biceps C5 and C6; brachioradialis C6; triceps C7; finger flexors C8; abdominal T8 to T12; cremasteric L1 and L2; knee L3 and L4; ankle S1; anal S2 to S4.",
    function () {
      var o = p("M150 22Q160 12 170 22V300Q160 316 150 300Z", "fg-cord");
      [["Jaw jerk", "Pons, V", 30], ["Biceps", "C5, C6", 66], ["Brachioradialis", "C6, C5", 92], ["Triceps", "C7, C8", 118], ["Finger flexors", "C8, T1", 144], ["Abdominal", "T8 to T12", 176], ["Cremasteric", "L1, L2", 206], ["Knee", "L3, L4", 232], ["Ankle", "S1, S2", 260], ["Anal", "S2 to S4", 288]].forEach(function (q) {
        o += p("M100 " + q[2] + "H148", "fg-lead") + p("M172 " + q[2] + "H214", "fg-lead") + c(160, q[2], 4, "fg-dot") + t(96, q[2] + 4, q[0], "", "end") + t(218, q[2] + 4, q[1], "dg-a-t"); });
      return o + t(160, 326, "Cord levels", "dg-small dg-m", "middle");
    });

  /* ---- hand: sensory areas ---- */
  add("hand-sensation", 330, 224, "Feeling in the hand", "The patient’s right hand. The three test points: tip of the index finger for median, tip of the little finger for ulnar, web behind the thumb for radial.",
    "Right hand, palm and back. Median: palm side of the thumb, index, middle and half the ring finger, and their tips on the back. Ulnar: little finger and half the ring finger on both sides. Radial: back of the hand on the thumb side.",
    function () {
      var hand = function (x, m, back) {   // m = 1: thumb to the right (palm of a right hand)
        var X = function (v) { return x + m * v; }, o = "", F = [[-34, 52, 40], [-15, 38, 54], [5, 32, 60], [25, 42, 50]];   // little, ring, middle, index
        var rect = function (a, y, w, h, rx, cls) { var L = Math.min(X(a), X(a + w)); return '<rect class="' + cls + '" x="' + L + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="' + rx + '"/>'; };
        o += p("M" + X(-6) + " 90H" + X(44) + "L" + X(38) + " 158Q" + X(30) + " 176 " + X(26) + " 194H" + X(-4) + "Z", back ? "fg-rad" : "fg-med");
        o += p("M" + X(-36) + " 90H" + X(-6) + "L" + X(-4) + " 194H" + X(-22) + "Q" + X(-24) + " 176 " + X(-34) + " 156Z", "fg-uln");
        o += rect(-36, 52, 18, 44, 8, "fg-uln") + rect(-16, 38, 9, 58, 4, "fg-uln") + rect(-7, 38, 9, 58, 4, back ? "fg-rad" : "fg-med") + rect(4, 32, 18, 64, 8, back ? "fg-rad" : "fg-med") + rect(24, 42, 18, 54, 8, back ? "fg-rad" : "fg-med");
        if (back) o += rect(-7, 38, 9, 26, 4, "fg-med") + rect(4, 32, 18, 28, 8, "fg-med") + rect(24, 42, 18, 26, 8, "fg-med");
        o += p("M" + X(41) + " 116Q" + X(58) + " 104 " + X(66) + " 88Q" + X(74) + " 80 " + X(78) + " 90Q" + X(76) + " 116 " + X(40) + " 150Z", back ? "fg-rad" : "fg-med");
        return o;
      };
      return hand(74, 1, false) + hand(250, -1, true) + c(107, 52, 3.4, "fg-dot") + c(47, 62, 3.4, "fg-dot") + c(202, 128, 3.4, "fg-dot") + t(76, 212, "Palm", "dg-small dg-m", "middle") + t(250, 212, "Back", "dg-small dg-m", "middle") + t(76, 14, "Median  |  Ulnar", "dg-small", "middle").replace("Median  |  Ulnar", "Ulnar | Median") + t(250, 14, "Radial | Ulnar", "dg-small", "middle");
    });

  /* ---- language areas: left hemisphere from the side, front to the left ---- */
  add("language-areas", 330, 210, "Language areas", "Left hemisphere from the side, front to the left. In most people language is on the left.",
    "Left hemisphere from the side. Broca area lies in the back of the inferior frontal gyrus. Wernicke area lies in the back of the superior temporal gyrus. The arcuate fasciculus joins them around the end of the Sylvian fissure.",
    p("M34 116C24 82 44 44 92 28C140 12 206 14 250 38C290 60 306 96 298 124C292 146 270 156 246 152C232 172 196 184 158 182C120 180 88 172 84 156C82 148 86 142 80 138C58 140 40 134 34 116Z", "fg-skin") +
    p("M82 138C110 130 128 118 160 112C186 107 206 102 222 90", "fg-l") + p("M176 20C172 44 160 66 156 88C154 98 156 104 158 110", "fg-thin") + p("M92 156C130 160 180 150 226 132", "fg-thin") + p("M246 152C252 138 250 124 258 110", "fg-thin") +
    '<ellipse class="fg-zone1" cx="112" cy="104" rx="21" ry="14" transform="rotate(-24 112 104)"/><ellipse class="fg-zone2" cx="208" cy="120" rx="24" ry="12" transform="rotate(-20 208 120)"/>' +
    p("M126 92C160 66 226 58 242 86C248 100 240 110 230 114", "fg-arc") + t(112, 108, "Broca", "dg-small", "middle") + t(208, 124, "Wernicke", "dg-small", "middle") + t(186, 58, "Arcuate fasciculus", "dg-small dg-m", "middle") + t(18, 204, "Front", "dg-small dg-m") + t(312, 204, "Back", "dg-small dg-m", "end") + t(160, 132, "Sylvian fissure", "dg-small dg-m", "middle"));

  /* ---- coma: brainstem levels ---- */
  add("coma-levels", 340, 316, "Which reflex tests which level", "Work from the top down. A reflex that is present shows that both its nerves and the level between them are working.",
    "Brainstem from top to bottom. Midbrain: light reflex, in by the second and out by the third nerve. Pons: corneal reflex, in by the fifth and out by the seventh. Pons to midbrain: eye movement on head turning or cold water, in by the eighth and out by the third and sixth. Medulla: gag and cough, ninth and tenth. Lower medulla: breathing.",
    p("M58 18Q86 8 114 18L112 78Q128 92 128 124Q128 156 112 168L104 262Q86 272 68 262L60 168Q44 156 44 124Q44 92 60 78Z", "fg-skin") + p("M60 78Q86 88 112 78M60 168Q86 178 112 168", "fg-thin") + t(82, 50, "Midbrain", "dg-small", "middle") + t(86, 128, "Pons", "", "middle") + t(82, 222, "Medulla", "dg-small", "middle") +
    [["Light reflex", "in II, out III", 46], ["Corneal reflex", "in V, out VII", 104], ["Head turning, cold water", "in VIII, out VI and III", 148], ["Gag and cough", "in IX and X, out X", 204], ["Breathing", "lower medulla", 246]].map(function (q) { var x = q[2] < 80 ? 114 : q[2] < 170 ? 127 : 108; return p("M" + x + " " + q[2] + "H158", "fg-lead") + c(x, q[2], 3.4, "fg-dot") + t(164, q[2], q[0]) + t(164, q[2] + 14, q[1], "dg-small dg-m"); }).join("") + t(170, 300, "Look for the first level that fails", "dg-small dg-m", "middle"));

  add("posturing", 330, 216, "Abnormal flexion and extension", "Best motor response to a central pain stimulus. On the GCS motor score, abnormal flexion is 3 and extension is 2.",
    "Abnormal flexion: elbows, wrists and fingers bent over the chest, legs straight. Extension: elbows straight, arms turned in at the sides, wrists bent, legs straight with toes pointed.",
    [[86, 1], [244, 2]].map(function (q) { var x = q[0], o = c(x, 34, 14, "fg-skin") + p("M" + x + " 48V108", "fg-limb") + p("M" + (x - 26) + " 60H" + (x + 26), "fg-limb") + p("M" + x + " 108L" + (x - 13) + " 152L" + (x - 14) + " 188L" + (x - 20) + " 194", "fg-limb") + p("M" + x + " 108L" + (x + 13) + " 152L" + (x + 14) + " 188L" + (x + 20) + " 194", "fg-limb");
      [-1, 1].forEach(function (s) { o += q[1] === 1 ? p("M" + (x + s * 26) + " 60L" + (x + s * 36) + " 92L" + (x + s * 12) + " 72L" + (x + s * 10) + " 82", "fg-limb fg-hot") : p("M" + (x + s * 26) + " 60L" + (x + s * 38) + " 92L" + (x + s * 44) + " 122L" + (x + s * 54) + " 128", "fg-limb fg-hot"); });
      return o + t(x, 212, q[1] === 1 ? "Abnormal flexion" : "Extension", "", "middle"); }).join(""));

  /* ---- traces ---- */
  function trace(x0, y0, w, f, n, cls) { var d = "", i; n = n || 160; for (i = 0; i <= n; i++) { var u = i / n; d += (i ? "L" : "M") + (x0 + u * w).toFixed(1) + " " + (y0 - f(u)).toFixed(1); } return p(d, cls || "fg-trace"); }
  function bump(u, c0, s, a) { return a * Math.exp(-Math.pow((u - c0) / s, 2)); }
  add("ncs-patterns", 330, 300, "Motor nerve conduction: three patterns", "Response of a hand muscle to a shock at the wrist (upper trace) and the elbow (lower trace). S marks the shock.",
    "Normal: tall responses after a short delay. Axon loss: small responses with near-normal timing. Demyelination: late responses, and the elbow response smaller and spread out, which is conduction block and dispersion.",
    function () { var o = "";
      [["Normal", "Tall, on time", 30, 0.2, 0.42, 1, 1, 1], ["Axon loss", "Small, near-normal speed", 9, 0.21, 0.45, 1, 1, 1], ["Demyelination", "Late; elbow small, spread", 26, 0.36, 0.72, 1.3, 2.1, 0.38]].forEach(function (q, i) { var y = 46 + i * 98;
        [[q[3], 1, q[5]], [q[4], q[7], q[6]]].forEach(function (k, j) { var yy = y + j * 34, w = 0.028 * k[2]; o += trace(128, yy, 196, function (u) { return bump(u, k[0] + w, w, q[2] * k[1] * 0.72) - bump(u, k[0] + 3.4 * w, w * 1.3, q[2] * k[1] * 0.4); }, 220) + p("M" + 134 + " " + (yy - 7) + "V" + (yy + 7), "fg-stim"); });
        o += t(4, y, q[0]) + t(4, y + 14, q[1].split(";")[0].split(",")[0] + (q[1].indexOf(";") > 0 ? ";" : ","), "dg-small dg-m") + t(4, y + 27, q[1].replace(/^[^;,]*[;,] ?/, ""), "dg-small dg-m"); });
      return o + t(134, 14, "S", "dg-small dg-m", "middle"); });
  add("emg-patterns", 330, 262, "Needle EMG", "Motor units are shown at the same scale so their size can be compared.",
    "Four traces. Fibrillations and positive sharp waves at rest mean denervation. Normal motor unit: medium size, three phases. Neurogenic: tall, wide, many phases, few units. Myopathic: small, short, many phases, many units early.",
    function () { var o = "", S = function (y, a, b) { return t(4, y - 3, a) + t(4, y + 12, b, "dg-small dg-m"); };
      o += S(34, "At rest: denervated", "Fibrillations, sharp waves") + trace(176, 38, 150, function (u) { return [0.08, 0.3, 0.52].reduce(function (s, k) { return s + bump(u, k, 0.006, 11) - bump(u, k + 0.016, 0.006, 7); }, 0) + [0.7, 0.9].reduce(function (s, k) { return s - (u > k ? bump(u, k + 0.006, 0.009, 16) : bump(u, k + 0.006, 0.004, 16)) + (u > k + 0.02 ? 4 * Math.exp(-(u - k - 0.02) / 0.03) : 0); }, 0); }, 500);
      o += S(98, "Normal unit", "Three phases") + trace(176, 102, 150, function (u) { return -bump(u, 0.44, 0.025, 7) + bump(u, 0.5, 0.025, 22) - bump(u, 0.56, 0.03, 9); });
      o += S(166, "Neurogenic", "Tall, wide, few units") + trace(176, 172, 150, function (u) { return -bump(u, 0.3, 0.03, 12) + bump(u, 0.38, 0.028, 36) - bump(u, 0.46, 0.028, 20) + bump(u, 0.54, 0.026, 26) - bump(u, 0.62, 0.03, 14) + bump(u, 0.7, 0.03, 8); }, 260);
      o += S(230, "Myopathic", "Small, short, many units") + trace(176, 234, 150, function (u) { return [0.2, 0.45, 0.7].reduce(function (s, k) { return s + bump(u, k, 0.01, 9) - bump(u, k + 0.022, 0.009, 7) + bump(u, k + 0.044, 0.009, 7) - bump(u, k + 0.066, 0.009, 4); }, 0); }, 400);
      return o; });
  add("evoked-potentials", 330, 300, "Evoked potentials", "Approximate normal timing in an adult. By custom, N20 is drawn upwards.",
    "Median nerve somatosensory response with the N20 at about 20 milliseconds. Brainstem auditory response with waves one to five within about six milliseconds. Motor evoked response recorded from muscle.",
    function () { var o = "", ax = function (y, l) { return p("M40 " + y + "H320", "dg-mid") + l.map(function (q) { return p("M" + q[0] + " " + (y - 3) + "V" + (y + 3), "fg-l") + t(q[0], y + 15, q[1], "dg-small dg-m", "middle"); }).join(""); };
      o += t(4, 16, "SSEP, median nerve") + trace(40, 60, 280, function (u) { var ms = u * 50; return bump(ms, 20, 1.6, 26) - bump(ms, 25, 2.4, 18) + bump(ms, 33, 4, 7); }) + t(152, 28, "N20", "dg-a-t", "middle") + t(182, 88, "P25", "dg-small dg-m", "middle") + ax(92, [[40, "0"], [152, "20"], [264, "40 ms"]]);
      o += t(4, 126, "BAEP, one ear") + trace(40, 172, 280, function (u) { var ms = u * 10; return bump(ms, 1.7, 0.22, 15) + bump(ms, 2.8, 0.22, 9) + bump(ms, 3.9, 0.26, 17) + bump(ms, 5.0, 0.24, 13) + bump(ms, 5.7, 0.28, 24) - bump(ms, 6.5, 0.3, 8); }, 300) + [["I", 1.7, 150], ["II", 2.8, 157], ["III", 3.9, 148], ["IV", 4.95, 150], ["V", 5.75, 140]].map(function (q) { return t(40 + q[1] * 28, q[2], q[0], q[0] === "V" ? "dg-a-t" : "dg-small", "middle"); }).join("") + ax(190, [[40, "0"], [180, "5"], [320, "10 ms"]]).replace('x="320" y="205" text-anchor="middle"', 'x="320" y="205" text-anchor="end"');
      o += t(4, 230, "MEP, recorded from muscle") + trace(40, 262, 280, function (u) { return u < 0.36 ? 0 : [0.4, 0.46, 0.52, 0.59, 0.65].reduce(function (s, k, i) { return s + (i % 2 ? -1 : 1) * bump(u, k, 0.022, [16, 22, 24, 16, 9][i]); }, 0); }, 300) + p("M46 252V272", "fg-stim") + t(52, 296, "stimulus over motor cortex", "dg-small dg-m");
      return o; });
  add("eeg-patterns", 330, 300, "EEG: patterns to know", "One channel each, about four seconds across, except burst suppression, which is about 20 seconds.",
    "Five EEG traces. Normal alpha rhythm at 8 to 13 per second. Generalised three per second spike and wave. Triphasic waves in metabolic encephalopathy. Burst suppression with bursts separated by flat periods. Periodic discharges at about one per second.",
    function () { var o = "", N = Math.PI * 2, y = [36, 94, 152, 210, 268], F = [["Alpha, 8 to 13 Hz", "Awake, eyes closed", function (u) { return 7 * Math.sin(u * 4 * 10 * N) * (0.65 + 0.35 * Math.sin(u * 5)); }],
        ["Spike and wave, 3 Hz", "Absence seizure", function (u) { var f = (u * 12) % 1; return bump(f, 0.1, 0.035, 24) - bump(f, 0.18, 0.03, 6) + (f > 0.24 ? 15 * Math.sin((f - 0.24) / 0.76 * Math.PI) : 0) - 4; }],
        ["Triphasic waves", "Metabolic, liver, drugs", function (u) { var f = (u * 7) % 1; return -bump(f, 0.18, 0.07, 8) + bump(f, 0.4, 0.09, 20) * -1 + bump(f, 0.66, 0.13, 10); }],
        ["Burst suppression", "Deep sedation, hypoxia", function (u) { var f = (u * 3) % 1, e = f < 0.34 ? Math.sin(f / 0.34 * Math.PI) : 0; return e * (12 * Math.sin(u * 190) + 9 * Math.sin(u * 327 + 1)) + 0.6 * Math.sin(u * 300); }],
        ["Periodic discharges", "Encephalitis, stroke", function (u) { var f = (u * 4) % 1; return bump(f, 0.3, 0.02, 20) - bump(f, 0.36, 0.03, 12) + bump(f, 0.48, 0.08, 6) + 1.2 * Math.sin(u * 90); }]];
      F.forEach(function (q, i) { o += t(4, y[i] - 4, q[0]) + t(4, y[i] + 11, q[1], "dg-small dg-m") + trace(152, y[i], 172, q[2], 700); }); return o; });

  /* ---- instruments: one drawing each, the working end to the left ---- */
  function tool(id, title, label, body) { add("ins-" + id, 300, 110, title, "", label, body); }
  tool("kerrison", "Kerrison punch", "Kerrison punch: a fixed lower shaft that ends in a foot plate turned up at the tip, a sliding upper shaft that moves forward to bite against it, and two handles below", p("M18 32L24 32L30 46H200V53H25Z", "fg-metal") + p("M44 45L38 32H196V45Z", "fg-metal2") + p("M194 30L214 32L224 52L214 104H202L206 62L194 54Z", "fg-metal2") + p("M208 44C234 46 252 62 258 100H247C241 72 229 60 208 58Z", "fg-metal") + c(208, 44, 3.5, "fg-pin") + p("M92 24H58M65 19L57 24L65 29", "fg-l"));
  tool("rongeur", "Disc (pituitary) rongeur", "Disc rongeur: long thin shaft, a cupped lower jaw fixed in line with it and a hinged upper jaw that opens, worked by the handles", p("M50 45H198V54H50L20 56Q10 56 12 49L22 47L30 50L50 49Z", "fg-metal") + p("M52 47L24 26Q14 22 14 30L22 34L28 40L44 51Z", "fg-metal2") + c(50, 48, 3.2, "fg-pin") + p("M56 40H196V45H56Z", "fg-metal2") + p("M194 38L214 40L224 58L214 104H202L206 64L194 55Z", "fg-metal2") + p("M208 48C234 50 252 66 258 100H247C241 76 229 64 208 62Z", "fg-metal") + c(208, 47, 3.5, "fg-pin"));
  tool("leksell", "Double-action rongeur", "Double-action rongeur: strong cupped jaws on one pivot, joined by an upper and a lower link to long handles on a second pivot, with leaf springs between the handles", p("M14 44C22 28 50 26 74 40L112 36L114 46L84 56L70 52C52 42 34 42 24 48C18 52 12 50 14 44Z", "fg-metal") + p("M14 66C22 82 50 84 74 70L112 74L114 64L84 54L70 58C52 68 34 68 24 62C18 58 12 60 14 66Z", "fg-metal2") + p("M106 36L118 34L142 50Q204 24 284 22V32Q206 34 144 60L132 56Z", "fg-metal") + p("M106 74L118 76L142 60Q204 86 284 88V78Q206 76 144 50L132 54Z", "fg-metal2") + p("M240 30Q206 47 182 54M240 80Q206 63 182 56", "fg-l") + c(82, 55, 4, "fg-pin") + c(112, 41, 3.4, "fg-pin") + c(112, 69, 3.4, "fg-pin") + c(140, 55, 4, "fg-pin"));
  tool("penfield", "Penfield dissector, No. 4", "Penfield number 4 dissector from the side: one thin blunt blade with a gentle curve, and a slim ridged handle", p("M14 40C22 50 40 56 64 57L112 57V62H62C38 62 20 54 11 43Q10 38 14 40Z", "fg-metal") + p("M112 54H250Q286 54 286 59.500Q286 65 250 65H112Z", "fg-metal2") + p("M126 54V65M136 54V65M146 54V65M156 54V65M166 54V65M176 54V65", "fg-thin"));
  tool("elevator", "Periosteal elevator", "Periosteal elevator: broad flat blade with a sharp edge and a thick handle", p("M14 40Q8 56 14 72L60 64Q76 60 96 60V52Q76 52 60 48Z", "fg-metal") + p("M96 46H258Q282 46 282 56Q282 66 258 66H96Z", "fg-metal2") + p("M112 46V66M124 46V66M136 46V66", "fg-thin"));
  tool("hudson", "Hudson brace", "Hudson brace: cranked hand drill with a round knob, an offset crank and a perforator bit", p("M14 56L40 46V66Z", "fg-metal") + p("M40 50H78V62H40Z", "fg-metal2") + p("M78 56H104V22H190V56H240", "fg-bar") + p("M126 14H168V30H126Z", "fg-metal2") + p("M240 38Q276 38 276 56Q276 74 240 74Z", "fg-metal"));
  tool("gigli", "Gigli saw", "Gigli saw: a flexible toothed wire with a loop at each end, each loop hooked to its own T-shaped handle", p("M62 48Q150 114 238 48", "fg-saw") + c(57, 44, 5, "fg-l") + c(243, 44, 5, "fg-l") + p("M24 26L53 42M12 44L36 10", "fg-bar") + p("M276 26L247 42M288 44L264 10", "fg-bar"));
  tool("raney", "Raney clip", "Raney clip in section: a plastic C-shaped spring clip closed over the cut edge of the scalp", p("M40 40H178Q190 54 178 68H40Z", "fg-skin") + p("M122 32H180Q208 32 208 54Q208 76 180 76H122L120 68H176Q194 68 194 54Q194 40 176 40H120Z", "fg-zone2") + p("M122 32H180Q208 32 208 54Q208 76 180 76H122L120 68H176Q194 68 194 54Q194 40 176 40H120Z", "fg-l") + t(82, 58, "scalp", "dg-small dg-m", "middle") + t(236, 58, "clip", "dg-small dg-m", "middle"));
  tool("bipolar", "Bipolar forceps", "Bipolar forceps: two insulated blades with a bayonet step that keeps the hand out of the line of sight, bare tips, joined at the back to a plug with two pins. The blades are drawn spread apart.", p("M20 78L92 68L122 36Q196 26 256 42", "fg-bar2") + p("M20 86L96 82L128 54Q196 58 256 48", "fg-bar2") + p("M8 80L26 77M8 85L26 85.500", "fg-tip") + p("M252 36H276V54H252Z", "fg-metal2") + p("M276 41H290M276 49H290", "fg-l"));
  tool("suction", "Frazier suction tube", "Frazier suction tube: angled thin metal tube with a thumb hole on the handle", p("M12 86L132 56L150 48", "fg-bar") + p("M148 38H240L250 46V58H148Z", "fg-metal") + c(176, 48, 5, "fg-hole") + p("M250 46H284M250 58H284M262 44V60M272 44V60", "fg-l"));
  tool("weitlaner", "Self-retaining retractor", "Self-retaining retractor: two hinged arms with prongs that point outwards into the wound edges. Squeezing the rings spreads the prongs, and a ratchet holds them open.", p("M42 30L150 52L254 32", "fg-bar") + p("M42 80L150 58L254 78", "fg-bar") + p("M30 27Q28 18 34 12M42 30Q40 20 46 14M54 33Q52 23 58 17M30 83Q28 92 34 98M42 80Q40 90 46 96M54 77Q52 87 58 93", "fg-l") + p("M30 27L54 33M30 83L54 77", "fg-bar2") + c(150, 55, 5, "fg-pin") + c(266, 29, 12, "fg-ring2") + c(266, 81, 12, "fg-ring2") + p("M214 40Q222 55 214 70", "fg-saw"));
  tool("clamp", "Three-pin head clamp", "Three-pin head clamp seen from above the head: a C-shaped frame, a rocker with two pins on one side and a single pin with a tightening screw on the other, all three touching the skull", '<ellipse class="fg-ghost" cx="150" cy="66" rx="42" ry="38"/>' + p("M72 66V26Q72 10 88 10H212Q228 10 228 26V66", "fg-bar") + p("M82 46Q74 66 82 86", "fg-bar2") + p("M84 48L112 51M84 84L112 81", "fg-pinl") + p("M224 66L192 66", "fg-pinl") + p("M232 58H250V74H232Z", "fg-metal2") + c(76, 66, 4, "fg-pin") + t(150, 70, "head", "dg-small dg-m", "middle"));

  /* ---- implants ---- */
  tool("pedicle", "Pedicle screw", "Pedicle screw: a threaded shank, a ball joint that lets the U-shaped head tilt, the rod lying across the screw in the bottom of the U, and a locking cap over it", p("M10 56L26 50L31 43L36 50L44 50L49 42L54 49L62 49L67 41L72 48L80 48L85 40L90 48L98 48L103 40L108 48L116 48L121 40L126 48L134 48L139 40L144 48L152 48L157 41L162 50H186V62H162L157 71L152 64L144 64L139 72L134 64L126 64L121 72L116 64L108 64L103 72L98 64L90 64L85 72L80 64L72 64L67 71L62 63L54 63L49 70L44 62L36 62L31 69L26 62Z", "fg-metal") + c(196, 56, 12, "fg-metal") + p("M192 34H256V44H226Q212 44 212 56Q212 68 226 68H256V78H192Q186 78 188 68L191 56L188 44Q186 34 192 34Z", "fg-metal2") + c(226, 56, 11, "fg-rod") + p("M239 45H254V67H239Z", "fg-metal"));
  tool("cage", "Interbody cage", "Interbody cage: hollow box with toothed upper and lower faces, filled with bone graft", p("M70 34H230L240 40V74L230 80H70L60 74V40Z", "fg-metal") + p("M96 44H204V70H96Z", "fg-graft") + p("M74 34L80 28L86 34M96 34L102 28L108 34M118 34L124 28L130 34M140 34L146 28L152 34M162 34L168 28L174 34M184 34L190 28L196 34M206 34L212 28L218 34M74 80L80 86L86 80M96 80L102 86L108 80M118 80L124 86L130 80M140 80L146 86L152 80M162 80L168 86L174 80M184 80L190 86L196 80M206 80L212 86L218 80", "fg-l") + t(150, 61, "graft", "dg-small dg-m", "middle"));
  tool("cplate", "Anterior cervical plate", "Anterior cervical plate: thin plate with two screw holes at each end", p("M40 34Q54 24 76 30H224Q246 24 260 34Q268 55 260 76Q246 86 224 80H76Q54 86 40 76Q32 55 40 34Z", "fg-metal") + [[62, 42], [62, 68], [238, 42], [238, 68]].map(function (q) { return c(q[0], q[1], 8, "fg-hole") + p("M" + (q[0] - 4) + " " + q[1] + "H" + (q[0] + 4), "fg-l"); }).join("") + p("M112 44H188V66H112Z", "fg-hole"));
  tool("clip", "Aneurysm clip", "Aneurysm clip: two slim blades that close on the neck, arms that cross behind them, and a spring coil at the back. Squeezing the arms with the applier opens the blades.", p("M252 41Q210 30 186 36Q172 42 160 57Q154 60 146 60H18", "fg-bar2") + p("M252 69Q210 80 186 74Q172 68 160 53Q154 50 146 50H18", "fg-bar2") + c(254, 55, 14, "fg-ring2") + c(163, 55, 4, "fg-pin") + p("M22 52V58M32 52V58M42 52V58M52 52V58", "fg-thin") + t(76, 82, "blades", "dg-small dg-m", "middle") + t(196, 98, "applier grips here", "dg-small dg-m", "middle"));
  tool("shunt", "Ventriculoperitoneal shunt", "Shunt: catheter with side holes in the ventricle, reservoir and valve under the scalp, and a long lower catheter to the abdomen", p("M14 56H92", "fg-bar") + p("M20 56H22M28 56H30M36 56H38M44 56H46", "fg-hot fg-tip") + c(108, 56, 15, "fg-metal") + p("M124 44H182Q190 56 182 68H124Q132 56 124 44Z", "fg-metal2") + p("M140 50L152 56L140 62M154 50L166 56L154 62", "fg-l") + p("M188 56H232Q260 56 260 34Q260 14 278 14", "fg-bar") + t(52, 80, "ventricle end", "dg-small dg-m", "middle") + t(108, 92, "reservoir", "dg-small dg-m", "middle") + t(168, 92, "valve", "dg-small dg-m", "middle") + t(252, 92, "abdomen end", "dg-small dg-m", "middle"));
  tool("miniplate", "Bone flap plates", "Low-profile plates and a burr-hole cover that hold a bone flap", c(74, 55, 34, "fg-metal") + [[74, 30], [74, 80], [49, 55], [99, 55]].map(function (q) { return c(q[0], q[1], 5, "fg-hole"); }).join("") + p("M138 46H274Q282 46 282 55Q282 64 274 64H138Q130 64 130 55Q130 46 138 46Z", "fg-metal2") + [146, 172, 240, 266].map(function (x) { return c(x, 55, 5, "fg-hole"); }).join("") + p("M206 24V86", "dg-mid"));

  /* A grid of small drawings with names, for the instrument and implant pages. */
  function sheet(id, title, list, caption) {
    G.add(id, { title: title, caption: caption, svg: null, html: function () {
      return '<figure class="diagram fg-sheet" data-diagram-for="' + id + '"><div class="fg-grid">' + list.map(function (k) { var d = G.get("ins-" + k); return '<div class="fg-cell">' + d.svg() + "<span>" + d.title + "</span></div>"; }).join("") + '</div><figcaption class="diagram-cap">' + caption + "</figcaption></figure>"; } });
  }
  sheet("instrument-sheet", "Instruments at a glance", ["kerrison", "rongeur", "leksell", "penfield", "elevator", "hudson", "gigli", "raney", "bipolar", "suction", "weitlaner", "clamp"], "Generic shapes, not any maker’s product. Schematic, not to scale.");
  sheet("implant-sheet", "Implants at a glance", ["pedicle", "cage", "cplate", "clip", "shunt", "miniplate"], "Generic shapes, not any maker’s product. Schematic, not to scale.");
})(window);
