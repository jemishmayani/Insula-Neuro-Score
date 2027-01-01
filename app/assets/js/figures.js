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

  /* ---- instruments and implants: plates with shaded metal, numbered parts and a close-up of the working end ---- */
  var gid = 0, GR = "";
  function grad(id, cls, x2, y2) { return '<linearGradient id="' + id + '" x1="0" y1="0" x2="' + x2 + '" y2="' + y2 + '"><stop offset="0" class="' + cls + '1"/><stop offset=".28" class="' + cls + '2"/><stop offset=".62" class="' + cls + '3"/><stop offset="1" class="' + cls + '4"/></linearGradient>'; }
  function m(d, k) { return '<path class="pl-o" fill="url(#' + GR + (k || "s") + ')" d="' + d + '"/>'; }   // s steel, g the part that moves or matters (warm tint), b plastic or silicone, v upright steel
  function tube(d, w, cls) { return '<path class="pl-t0" stroke-width="' + (w + 2.4) + '" d="' + d + '"/><path class="pl-t1 ' + (cls || "") + '" stroke-width="' + w + '" d="' + d + '"/><path class="pl-t2" stroke-width="' + (w * 0.3).toFixed(1) + '" transform="translate(0 -' + (w * 0.2).toFixed(1) + ')" d="' + d + '"/>'; }
  function ln(d) { return '<path class="pl-d" d="' + d + '"/>'; }
  function pin(x, y, q) { q = q || 4; return '<circle class="pl-o" fill="url(#' + GR + 's)" cx="' + x + '" cy="' + y + '" r="' + q + '"/><path class="pl-d" d="M' + (x - q * 0.6) + " " + (y + q * 0.4) + "L" + (x + q * 0.6) + " " + (y - q * 0.4) + '"/>'; }
  function n(k, x, y, tx, ty) { return '<path class="pl-lead" d="M' + x + " " + y + "L" + tx + " " + ty + '"/><circle class="pl-tip" cx="' + tx + '" cy="' + ty + '" r="1.8"/><circle class="pl-n" cx="' + x + '" cy="' + y + '" r="8.5"/><text class="pl-nt" x="' + x + '" y="' + (y + 3.6) + '" text-anchor="middle">' + k + "</text>"; }
  function zoom(x, y, q, k, cx, cy, art) { var id = GR + "z"; return '<clipPath id="' + id + '"><circle cx="' + x + '" cy="' + y + '" r="' + q + '"/></clipPath><circle class="pl-z" cx="' + x + '" cy="' + y + '" r="' + q + '"/><g clip-path="url(#' + id + ')"><g transform="translate(' + (x - cx * k) + " " + (y - cy * k) + ") scale(" + k + ')">' + art + '</g></g><circle class="pl-zr" cx="' + x + '" cy="' + y + '" r="' + q + '"/>'; }
  var PLATE = {};
  function plate(id, title, label, parts, art) {
    PLATE[id] = { title: title, parts: parts, svg: function () {
      GR = "plg" + (++gid); var a = art();
      return '<svg class="diagram-svg fg-svg pl" data-diagram="ins-' + id + '" viewBox="0 0 360 180" role="img" aria-label="' + label + '" xmlns="http://www.w3.org/2000/svg"><defs>' + grad(GR + "s", "pl-s", 0, 1) + grad(GR + "v", "pl-s", 1, 0) + grad(GR + "g", "pl-g", 0, 1) + grad(GR + "b", "pl-b", 0, 1) + "</defs>" + a + "</svg>"; } };
    G.add("ins-" + id, PLATE[id]);
  }
  /* the pistol grip shared by the punch and the disc rongeur: the front handle turns on the pin and drives the upper shaft */
  function grip(y) { var Y = function (v) { return y + v; };
    return m("M236 " + Y(-6) + "L262 " + Y(-9) + "Q296 " + Y(-4) + " 308 " + Y(32) + "Q316 " + Y(58) + " 330 " + Y(84) + "Q334 " + Y(94) + " 325 " + Y(96) + "Q315 " + Y(97) + " 310 " + Y(86) + "Q300 " + Y(58) + " 290 " + Y(38) + "Q278 " + Y(20) + " 254 " + Y(20) + "L236 " + Y(20) + "Z") +
      ln("M262 " + Y(48) + "Q280 " + Y(62) + " 300 " + Y(56)) + m("M234 " + Y(4) + "L254 " + Y(2) + "Q260 " + Y(24) + " 250 " + Y(48) + "Q242 " + Y(66) + " 246 " + Y(88) + "Q246 " + Y(97) + " 237 " + Y(97) + "Q228 " + Y(96) + " 227 " + Y(86) + "Q224 " + Y(64) + " 233 " + Y(42) + "Q240 " + Y(22) + " 234 " + Y(4) + "Z", "g") + pin(247, Y(10), 4.5); }
  function kTip() { return m("M22 38Q21 35 25 35L31 35L41 57H240V67H37Z") + m("M57 56L47 34H238V56Z", "g") + ln("M47 34L57 56"); }
  plate("kerrison", "Kerrison punch", "Kerrison punch: fixed lower shaft ending in a foot plate turned up at the tip; the upper shaft slides forward to bite against it; two handles with a leaf spring between them. Close-up of the bite.",
    ["Foot plate, fixed. It goes under the bone", "Cutting edge of the sliding shaft", "Sliding shaft moves this way", "Front handle: squeeze to bite", "Rear handle, with the spring between"],
    function () { return kTip() + ln("M112 45H78M86 40L78 45L86 50") + grip(40) + zoom(82, 128, 40, 2.1, 42, 50, kTip()) + n(1, 22, 92, 64, 120) + n(2, 146, 100, 108, 118) + n(3, 128, 18, 110, 40) + n(4, 206, 118, 232, 112) + n(5, 340, 72, 305, 74); });
  function rTip() { return m("M62 50H240V60H62L30 62Q14 63 15 55Q22 52 30 55Q38 58 48 53Z") + m("M64 52L52 36Q44 24 26 20Q14 19 17 27Q26 29 33 37Q42 50 56 57Z", "g") + pin(60, 53, 3.4) + '<ellipse class="pl-h" cx="31" cy="28" rx="7" ry="2.6" transform="rotate(28 31 28)"/>'; }
  plate("rongeur", "Disc (pituitary) rongeur", "Disc rongeur: long thin shaft, lower cup fixed in line with it, upper cup hinged, both with sharp rims, worked by a pistol grip. Close-up of the open cups.",
    ["Upper cup, hinged", "Lower cup, fixed in line with the shaft", "Hinge", "Thin rod that opens and shuts the upper cup", "Front handle"],
    function () { return rTip() + m("M66 44H238V50H66Z", "g") + grip(40) + zoom(86, 130, 40, 1.4, 38, 40, rTip()) + n(1, 26, 92, 68, 111) + n(2, 26, 158, 66, 153) + n(3, 152, 118, 118, 148) + n(4, 168, 18, 150, 46) + n(5, 206, 118, 232, 112); });
  plate("leksell", "Double-action rongeur (Leksell)", "Double-action rongeur: strong cupped jaws on a front pivot, linked above and below to long handles on a rear pivot, with two leaf springs between the handles.",
    ["Cupped jaws, sharp at the rim", "Jaw pivot", "Handle pivot: the second pivot multiplies the force", "Links", "Leaf springs open the jaws"],
    function () { return m("M12 72C18 48 58 40 96 62L142 54L146 70L104 84L84 80C62 68 40 66 28 76C20 82 10 80 12 72Z") + m("M12 96C18 120 58 128 96 106L142 114L146 98L104 84L84 88C62 100 40 102 28 92C20 86 10 88 12 96Z", "g") +
      m("M130 52Q138 45 148 50L186 76Q256 46 346 40Q354 40 353 47Q353 54 345 54Q262 62 188 94L170 90Z") + m("M130 116Q138 123 148 118L186 92Q256 122 346 128Q354 128 353 121Q353 114 345 114Q262 106 188 74L170 78Z", "g") +
      tube("M318 58Q268 72 226 82", 2) + tube("M318 110Q268 96 226 86", 2) + '<path class="pl-h" d="M22 76C34 62 60 62 78 74C58 66 38 68 28 76Z"/>' + pin(100, 84, 6) + pin(140, 61, 4.6) + pin(140, 107, 4.6) + pin(179, 84, 6.5) + n(1, 40, 28, 44, 58) + n(2, 100, 150, 100, 90) + n(3, 184, 150, 180, 91) + n(4, 142, 24, 141, 56) + n(5, 268, 152, 262, 96); });
  function pTip() { return m("M16 58Q24 76 52 82Q80 87 126 87V94Q78 95 48 90Q20 84 9 62Q9 54 16 58Z"); }
  plate("penfield", "Penfield dissector, No. 4", "Penfield number 4 dissector from the side: one thin, blunt, slightly curved blade and a long ridged handle. Inset shows the blade from above, a narrow rounded spatula.",
    ["Blunt blade, gently curved", "Blade from above: a narrow spatula", "Ridged grip"],
    function () { var o = pTip() + m("M126 84H316Q346 84 346 90.5Q346 97 316 97H126Z"); for (var i = 0; i < 16; i++) o += ln("M" + (140 + i * 6) + " 84.500V96.500"); 
      return o + m("M20 142Q20 134 32 134Q56 133 78 138L128 139V145L78 146Q56 151 32 150Q20 150 20 142Z") + n(1, 44, 50, 38, 80) + n(2, 160, 142, 116, 142) + n(3, 190, 56, 186, 86); });
  plate("elevator", "Periosteal elevator", "Periosteal elevator: broad, slightly curved blade with a sharp rounded front edge, a neck and a thick ridged handle.",
    ["Sharp rounded edge: keep it on bone", "Broad blade", "Thick handle for a firm push"],
    function () { var o = m("M18 90Q12 70 26 58Q50 60 76 74Q100 84 132 84V98Q100 98 76 108Q50 122 26 124Q12 110 18 90Z") + '<path class="pl-h" d="M22 62Q12 76 16 91Q12 108 22 120Q30 106 30 91Q30 76 22 62Z"/>' + ln("M44 78Q66 86 88 90M44 104Q66 96 88 92") + m("M132 78Q140 74 150 76H318Q344 76 344 91Q344 106 318 106H150Q140 108 132 104Z", "g"); for (var i = 0; i < 9; i++) o += ln("M" + (164 + i * 10) + " 77V105");
      return o + n(1, 28, 34, 20, 72) + n(2, 78, 40, 56, 74) + n(3, 210, 46, 206, 78); });
  function hBit() { return m("M8 92L44 74L50 78V106L44 110Z") + ln("M8 92H50M44 74L30 92L44 110") + m("M50 84H76V100H50Z") + m("M76 79H108Q114 79 114 84V100Q114 105 108 105H76Z", "g") + ln("M86 79V105M94 79V105M102 79V105"); }
  plate("hudson", "Hudson brace and perforator", "Hudson brace: a cranked hand drill with a round knob for the palm, a turning grip on the crank, a chuck and a pointed perforator bit. Below: the burr that follows the perforator.",
    ["Perforator: spear-shaped, makes the first cone", "Chuck", "Crank with a turning grip", "Knob for the palm", "Burr: round, widens the hole"],
    function () { return tube("M112 92H146Q154 92 154 84V50Q154 42 162 42H244Q252 42 252 50V84Q252 92 260 92H288", 8) + hBit() + m("M176 32H230Q236 32 236 42Q236 52 230 52H176Q170 52 170 42Q170 32 176 32Z", "g") + ln("M182 33V51M224 33V51") + m("M286 82H296V102H286Z") + m("M296 62Q340 62 340 92Q340 122 296 122Q290 92 296 62Z", "g") +
      m("M62 150H98V160H62Z") + m("M62 140Q36 136 30 155Q36 174 62 170Z") + ln("M60 141Q46 155 60 169M50 139Q36 155 50 171M40 142Q32 155 40 168") + n(1, 26, 54, 26, 84) + n(2, 96, 54, 96, 80) + n(3, 204, 16, 204, 34) + n(4, 322, 146, 318, 116) + n(5, 126, 155, 62, 155); });
  plate("gigli", "Gigli saw", "Gigli saw: a flexible wire of twisted toothed strands with a loop at each end; each loop hooks onto a T-shaped handle. Inset shows the twisted wire.",
    ["Wire, passed from one burr hole to the next over a guide", "Loop at the end of the wire", "T handle with a hook", "Close-up: twisted strands with teeth"],
    function () { var arc = "M74 62Q180 170 286 62", w = ""; for (var i = 0; i < 12; i++) w += ln("M" + (134 + i * 8) + " 58Q" + (140 + i * 8) + " 48 " + (142 + i * 8) + " 38"); 
      return '<path class="pl-w0" d="' + arc + '"/><path class="pl-w1" d="' + arc + '"/>' + '<circle class="pl-ring" cx="70" cy="57" r="6"/><circle class="pl-ring" cx="290" cy="57" r="6"/>' + tube("M36 36L64 54Q72 58 74 50", 5) + tube("M324 36L296 54Q288 58 286 50", 5) + tube("M18 56L50 12", 11) + tube("M342 56L310 12", 11) +
        '<clipPath id="' + GR + 'z"><rect x="126" y="26" width="108" height="44" rx="12"/></clipPath><rect class="pl-z" x="126" y="26" width="108" height="44" rx="12"/><g clip-path="url(#' + GR + 'z)">' + m("M120 38Q126 34 132 38Q138 34 144 38Q150 34 156 38Q162 34 168 38Q174 34 180 38Q186 34 192 38Q198 34 204 38Q210 34 216 38Q222 34 228 38Q234 34 240 38V58Q234 62 228 58Q222 62 216 58Q210 62 204 58Q198 62 192 58Q186 62 180 58Q174 62 168 58Q162 62 156 58Q150 62 144 58Q138 62 132 58Q126 62 120 58Z") + w + '</g><rect class="pl-zr" x="126" y="26" width="108" height="44" rx="12"/>' + n(1, 180, 152, 180, 118) + n(2, 92, 38, 75, 54) + n(3, 22, 88, 30, 44) + n(4, 246, 82, 226, 68); });
  plate("raney", "Raney clip", "Raney clip in section: a C-shaped plastic spring clip closed over the cut edge of the scalp, with ridges inside that grip.",
    ["Scalp edge: skin above, galea below", "Plastic spring, C-shaped in section", "Inner ridges that grip"],
    function () { return '<g transform="translate(78 0)"><path class="pl-skin" d="M14 62H132Q146 88 132 114H14Z"/><path class="pl-galea" d="M14 104H137L132 114H14Z"/>' + ln("M14 72H134M14 96H138") + m("M84 46H138Q176 48 176 88Q176 128 138 130H84Q78 130 78 124V116H132Q160 114 160 88Q160 62 132 60H78V52Q78 46 84 46Z", "b") + ln("M92 60L95 65L98 60M104 60L107 65L110 60M116 60L119 65L122 60M92 116L95 111L98 116M104 116L107 111L110 116M116 116L119 111L122 116") +
      n(1, 40, 36, 44, 70) + n(2, 200, 60, 174, 74) + n(3, 104, 156, 107, 114) + "</g>"; });
  function bTip() { return tube("M10 124L42 119L100 108", 4.6, "is-ins") + tube("M10 134L42 133L104 128", 4.6, "is-ins") + tube("M6 124.800L30 121", 3.6, "is-bare") + tube("M6 134.200L30 133.600", 3.6, "is-bare"); }
  plate("bipolar", "Bipolar forceps", "Bipolar forceps: two insulated blades with a bayonet step, bare polished tips, joined at the back to a plug with two pins. Blades drawn spread. Close-up of the bare tips.",
    ["Bare tips: current passes only between them", "Insulated blades", "Bayonet step keeps the hand out of the line of sight", "Plug for the cable"],
    function () { return tube("M10 124L42 119L122 104Q132 102 138 92L152 66Q158 56 170 54Q246 40 306 66", 6, "is-ins") + tube("M10 134L42 133L128 125Q142 124 150 112L160 92Q166 82 178 81Q246 88 306 74", 6, "is-ins") + tube("M6 124.800L30 121", 4.4, "is-bare") + tube("M6 134.200L30 133.600", 4.4, "is-bare") + ln("M196 47V54M204 46V53M212 45V52M220 45V52M196 82V88M204 82V88M212 82V88M220 82V88") + m("M302 58H330Q334 58 334 62V78Q334 82 330 82H302Z", "g") + tube("M334 65H350M334 75H350", 2.6) + zoom(52, 50, 38, 2, 20, 129, bTip()) + n(1, 106, 28, 64, 48) + n(2, 236, 112, 230, 84) + n(3, 128, 62, 146, 78) + n(4, 318, 36, 318, 62); });
  plate("suction", "Frazier suction tube", "Frazier suction tube: a thin angled metal tube with a flat thumb plate and thumb hole, a ridged end for the tubing, and a stylet to clear it.",
    ["Tip: 3 to 12 French", "Angled tube", "Thumb hole: cover it for full suction", "End for the suction tubing", "Stylet to clear a block"],
    function () { return tube("M12 126L128 100Q142 97 152 88L176 66", 6.5) + m("M170 70Q176 52 200 46Q232 38 262 46L268 62Q240 82 208 84Q180 84 170 70Z", "g") + '<ellipse class="pl-hole" cx="212" cy="64" rx="11" ry="7" transform="rotate(-10 212 64)"/>' + m("M262 45L300 38L304 56L268 63Z") + ln("M272 43L276 61M282 41L286 60M292 39L296 58") + tube("M60 158H232", 2.2) + '<circle class="pl-ring" cx="240" cy="158" r="7"/>' + n(1, 20, 96, 16, 122) + n(2, 112, 72, 118, 100) + n(3, 208, 24, 212, 58) + n(4, 326, 28, 300, 46) + n(5, 268, 140, 228, 157); });
  plate("weitlaner", "Self-retaining retractor (Weitlaner)", "Weitlaner retractor: two hinged arms whose prongs point outwards into the wound edges, finger rings, and a ratchet that holds the arms open.",
    ["Prongs point outwards into the wound edges", "Hinge", "Ratchet locks it open", "Rings: squeeze to spread the prongs", "Release lever"],
    function () { var pr = function (x, y, d) { return tube("M" + x + " " + y + "Q" + (x - 3) + " " + (y + d * 16) + " " + (x + 6) + " " + (y + d * 24), 3.4); };
      return pr(24, 54, -1) + pr(38, 57, -1) + pr(52, 60, -1) + pr(24, 126, 1) + pr(38, 123, 1) + pr(52, 120, 1) + ln("M254 62Q268 90 254 118M259 60Q274 90 259 120") + ln("M258 68L264 66M261 76L267 75M263 84L269 84M263 96L269 96M261 104L267 105M258 112L264 114") +
        m("M16 50Q14 44 22 46L74 58L176 84L292 52L296 60L186 94Q176 98 168 94L70 68L22 58Q17 56 16 50Z") + m("M16 130Q14 136 22 134L74 122L176 96L292 128L296 120L186 86Q176 82 168 86L70 112L22 122Q17 124 16 130Z", "g") + '<circle class="pl-r0" cx="314" cy="48" r="17"/><circle class="pl-r1" cx="314" cy="48" r="17"/><circle class="pl-r0" cx="314" cy="132" r="17"/><circle class="pl-r1" cx="314" cy="132" r="17"/>' + tube("M250 114L238 100", 4) + pin(176, 90, 8) + n(1, 78, 22, 40, 34) + n(2, 176, 52, 176, 83) + n(3, 290, 90, 268, 90) + n(4, 350, 90, 324, 116) + n(5, 214, 138, 240, 103); });
  plate("clamp", "Three-pin head clamp (Mayfield type)", "Three-pin head clamp seen from above the head: a C-shaped frame in two halves that slide on a ratchet, a rocker with two pins on one side, a single pin with a torque screw on the other, and a joint to the table. All three pins rest on the skull.",
    ["Rocker with two pins", "Single pin with the torque screw", "Frame slides and locks on a ratchet", "Joint to the table", "Head, seen from above: nose at the top"],
    function () { var o = '<ellipse class="pl-head" cx="180" cy="76" rx="50" ry="60"/><path class="pl-head" d="M173 17Q180 6 187 17"/>'; o += tube("M96 80V140Q96 152 108 152H196", 11) + tube("M264 80V140Q264 152 252 152H164", 11); for (var i = 0; i < 9; i++) o += ln("M" + (148 + i * 8) + " 147V157");
      return o + m("M160 140H200V170Q200 174 196 174H164Q160 174 160 170Z", "g") + tube("M108 52Q102 78 108 106", 6) + tube("M96 79H106", 7) + m("M108 50L122 50L133 55L122 58L108 58Z", "g") + m("M108 100L122 98L133 101L122 106L108 107Z", "g") + m("M256 74L242 74L230 79L242 84L256 84Z", "g") + m("M272 70H306V88H272Z") + ln("M280 70V88M288 70V88M296 70V88") + m("M306 74H316V84H306Z") + pin(98, 79, 4) + n(1, 66, 40, 106, 60) + n(2, 318, 48, 292, 72) + n(3, 226, 126, 212, 148) + n(4, 124, 170, 162, 164) + n(5, 180, 70, 180, 88).replace(/<path class="pl-lead"[^>]*><circle class="pl-tip"[^>]*>/, ""); });

  function screw() { var top = "", bot = "", i; for (i = 0; i < 15; i++) { var x = 30 + i * 11; top += "L" + x + " " + (i < 2 ? 84 : 82) + "L" + (x + 4) + " " + (i < 2 ? 78 : 74) + "L" + (x + 7) + " 82"; bot = "L" + (x + 7) + " 98L" + (x + 3) + " " + (i < 2 ? 102 : 106) + "L" + x + " 98" + bot; }
    var o = m("M8 90" + top + "L200 82V98" + bot + "Z"); for (i = 0; i < 15; i++) o += ln("M" + (34 + i * 11) + " 76L" + (33 + i * 11) + " 104"); return o; }
  plate("pedicle", "Pedicle screw, polyaxial", "Pedicle screw: tapered threaded shank, a ball joint so the U-shaped head can tilt, the rod lying across it in the bottom of the U, and a locking cap.",
    ["Threaded shank", "Ball joint lets the head tilt", "U-shaped head (tulip)", "Rod, seen end on, 5.5 to 6 mm", "Locking cap"],
    function () { return screw() + '<circle class="pl-o" fill="url(#' + GR + 's)" cx="208" cy="90" r="15"/>' + m("M206 58H312V72H262Q246 72 246 90Q246 108 262 108H312V122H206Q196 122 199 108L203 90L199 72Q196 58 206 58Z", "g") + ln("M300 58V72M306 58V72M300 108V122M306 108V122") + '<circle class="pl-o" fill="url(#' + GR + 'v)" cx="263" cy="90" r="16"/>' + '<circle class="pl-d" cx="263" cy="90" r="10"/>' + m("M281 73H304V107H281Z") + ln("M286 73V107M291 73V107M296 73V107") + n(1, 96, 48, 100, 76) + n(2, 188, 142, 203, 101) + n(3, 226, 32, 226, 62) + n(4, 262, 146, 263, 102) + n(5, 330, 34, 294, 76); });
  plate("cage", "Interbody cage", "Interbody cage from an angle: a hollow box with teeth on its upper and lower faces and a window packed with bone graft.",
    ["Window, packed with bone graft", "Teeth stop it backing out", "Blunt nose for entry", "Threaded hole for the inserter"],
    function () { var o = m("M54 74L88 52H272L306 66L300 128H92L54 110Z") + m("M54 74L88 52H272L306 66L268 88H92Z", "g"), i; o += '<path class="pl-graft" d="M112 78L132 62H236L252 70L234 80H120Z"/>'; for (i = 0; i < 10; i++) o += '<path class="pl-g" d="M' + (126 + i * 11) + " " + (68 + i % 3 * 4) + 'h4v3h-4z"/>';
      for (i = 0; i < 15; i++) o += ln("M" + (96 + i * 13) + " 88L" + (100 + i * 13) + " 82L" + (107 + i * 13) + " 88M" + (96 + i * 13) + " 128L" + (100 + i * 13) + " 134L" + (107 + i * 13) + " 128");
      return o + '<rect class="pl-hole" x="136" y="98" width="100" height="18" rx="8"/><path class="pl-graft" d="M142 101H230V113H142Z"/>' + '<circle class="pl-hole" cx="284" cy="104" r="6.5"/>' + n(1, 180, 26, 184, 70) + n(2, 120, 158, 126, 131) + n(3, 26, 60, 60, 88) + n(4, 332, 120, 288, 104); });
  plate("cplate", "Anterior cervical plate", "Anterior cervical plate with a gentle curve, two screws at each end held by a locking tab, and a window to see the graft.",
    ["Screw holes, two at each vertebra", "Lock that stops screws backing out", "Window over the graft"],
    function () { var o = m("M38 62Q60 44 100 54Q180 64 260 54Q300 44 322 62Q332 90 322 118Q300 136 260 126Q180 116 100 126Q60 136 38 118Q28 90 38 62Z"); [[70, 74], [70, 106], [290, 74], [290, 106]].forEach(function (q) { o += '<circle class="pl-hole" cx="' + q[0] + '" cy="' + q[1] + '" r="13"/>' + '<circle class="pl-o" fill="url(#' + GR + 's)" cx="' + q[0] + '" cy="' + q[1] + '" r="9.5"/>' + ln("M" + (q[0] - 4.5) + " " + q[1] + "H" + (q[0] + 4.5) + "M" + q[0] + " " + (q[1] - 4.5) + "V" + (q[1] + 4.5)); });
      return o + m("M86 84H100V96H86Z", "g") + m("M260 84H274V96H260Z", "g") + '<rect class="pl-hole" x="132" y="76" width="96" height="28" rx="12"/>' + n(1, 60, 26, 68, 66) + n(2, 118, 34, 95, 86) + n(3, 180, 150, 180, 100); });
  plate("clip", "Aneurysm clip", "Aneurysm clip, much enlarged: two slim blades with a grooved inner face, arms that cross just behind them, and a coil spring at the back. Squeezing the arms with the applier opens the blades.",
    ["Blades, 3 to 25 mm, close on the neck", "Arms cross here", "Applier squeezes here to open", "Coil spring", "Groove inside the blade stops it slipping"],
    function () { return tube("M304 62Q250 40 218 48Q196 56 184 88Q180 98 168 98H20", 6.5) + tube("M304 114Q250 136 218 128Q196 120 184 88Q180 78 168 78H20", 6.5) + ln("M24 81L28 84M34 81L38 84M44 81L48 84M54 81L58 84M64 81L68 84M74 81L78 84M84 81L88 84M94 81L98 84M104 81L108 84M24 95L28 92M34 95L38 92M44 95L48 92M54 95L58 92M64 95L68 92M74 95L78 92M84 95L88 92M94 95L98 92M104 95L108 92") + '<circle class="pl-r0" cx="306" cy="88" r="24"/><circle class="pl-r1" cx="306" cy="88" r="24"/><circle class="pl-d" cx="306" cy="88" r="21"/>' + pin(184, 88, 5) + n(1, 70, 48, 72, 76) + n(2, 170, 38, 183, 80) + n(3, 226, 156, 224, 131) + n(4, 336, 34, 320, 66) + n(5, 116, 136, 96, 94); });
  plate("shunt", "Ventriculoperitoneal shunt", "Shunt parts in the order the fluid flows: ventricular catheter with side holes near its tip, burr-hole reservoir, one-way valve with a flow arrow, and long lower catheter to the abdomen.",
    ["Ventricular catheter: side holes in the last 1 to 2 cm", "Reservoir under the scalp: can be tapped", "Valve: the arrow shows the flow", "Lower catheter to the abdomen", "Tie at every join"],
    function () { var o = tube("M16 90H92", 8, "is-sil"), i; for (i = 0; i < 6; i++) o += '<circle class="pl-hole" cx="' + (26 + i * 8) + '" cy="' + (88 + i % 2 * 4) + '" r="1.5"/>';
      return o + tube("M150 90H176M252 90H284Q322 90 322 58Q322 26 292 26Q262 26 262 46", 8, "is-sil") + m("M92 90Q92 68 122 68Q152 68 152 90Q152 112 122 112Q92 112 92 90Z", "b") + '<ellipse class="pl-h" cx="122" cy="82" rx="18" ry="7"/>' + m("M176 76Q178 72 184 72H244Q250 72 252 76V104Q250 108 244 108H184Q178 108 176 104Z", "b") + ln("M194 90H232M224 82L233 90L224 98") + ln("M86 84V96M89 84V96M158 84V96M161 84V96M170 84V96M258 84V96M261 84V96") + n(1, 42, 58, 44, 84) + n(2, 122, 42, 122, 70) + n(3, 214, 46, 214, 74) + n(4, 336, 104, 318, 76) + n(5, 162, 136, 160, 98); });
  plate("miniplate", "Burr-hole cover and miniplate", "Bone flap fixation: a thin round burr-hole cover and a straight plate bridging the cut in the skull, each held by short self-drilling screws.",
    ["Burr-hole cover", "Straight plate across the cut", "Short screws, about 4 to 5 mm", "Edge of the bone flap"],
    function () { var o = '<path class="pl-bone" d="M10 22H350V158H10Z"/><path class="pl-cut" d="M238 22V158"/><path class="pl-cut" d="M10 138Q60 138 72 128"/>' + m("M94 33A57 57 0 0 1 94 147A57 57 0 0 1 94 33Z") + '<circle class="pl-hole" cx="94" cy="90" r="15"/>', sc = function (x, y) { return '<circle class="pl-hole" cx="' + x + '" cy="' + y + '" r="9"/>' + pin(x, y, 6.5); };
      [[94, 50], [94, 130], [54, 90], [134, 90]].forEach(function (q) { o += sc(q[0], q[1]); }); for (var i = 0; i < 4; i++) { var a = Math.PI / 4 + i * Math.PI / 2; o += '<circle class="pl-hole" cx="' + (94 + 34 * Math.cos(a)).toFixed(1) + '" cy="' + (90 + 34 * Math.sin(a)).toFixed(1) + '" r="6"/>'; }
      return o + m("M178 80Q188 72 198 80H278Q288 72 298 80Q306 90 298 100Q288 108 278 100H198Q188 108 178 100Q170 90 178 80Z", "g") + sc(188, 90) + sc(214, 90) + sc(262, 90) + sc(288, 90) + n(1, 164, 40, 138, 56) + n(2, 206, 128, 228, 98) + n(3, 320, 60, 292, 86) + n(4, 262, 144, 239, 136); });

  /* The plates of one page. "Hide names" turns them into an identification test: tap a plate to see its name and parts. */
  function sheet(id, title, list) {
    G.add(id, { title: title, svg: null, html: function () {
      return '<figure class="pl-sheet" data-diagram-for="' + id + '"><div class="pl-bar"><button type="button" class="chip" data-pl="test" aria-pressed="false">Hide names and test me</button></div>' + list.map(function (k) { var d = PLATE[k];
        return '<div class="pl-card" data-pl="card">' + d.svg() + '<div class="pl-txt"><h4>' + d.title + "</h4><ol>" + d.parts.map(function (x) { return "<li>" + x + "</li>"; }).join("") + '</ol></div><button type="button" class="pl-show" data-pl="show">Show the name</button></div>'; }).join("") + '<figcaption class="diagram-cap">Generic shapes, not any maker’s product. Not to scale.</figcaption></figure>'; } });
  }
  document.addEventListener("click", function (ev) {
    var b = ev.target.closest && ev.target.closest("button[data-pl]"); if (!b) return;
    if (b.dataset.pl === "show") { var c0 = b.closest(".pl-card"); c0.classList.add("is-shown"); return; }
    var f = b.closest(".pl-sheet"), on = !f.classList.contains("is-test"); f.classList.toggle("is-test", on); b.setAttribute("aria-pressed", String(on)); b.textContent = on ? "Show all names" : "Hide names and test me";
    f.querySelectorAll(".pl-card").forEach(function (x) { x.classList.remove("is-shown"); x.querySelector("svg").setAttribute("aria-hidden", String(on)); });
  });
  sheet("instrument-sheet", "Instruments", ["kerrison", "rongeur", "leksell", "penfield", "elevator", "hudson", "gigli", "raney", "bipolar", "suction", "weitlaner", "clamp"]);
  sheet("implant-spine", "Spinal implants", ["pedicle", "cage", "cplate"]);
  sheet("implant-cranial", "Cranial implants", ["clip", "shunt", "miniplate"]);

  /* ---- bladder: nerves and pressure ---- */
  add("bladder-nerves", 340, 410, "Nerves of the bladder", "Solid line: parasympathetic. Dashed line: sympathetic. Dotted line: somatic.",
    "The frontal lobe holds the pontine micturition centre in check. From the cord at T10 to L2 the hypogastric nerve relaxes the bladder wall and closes the neck. From S2 to S4 the pelvic nerve contracts the bladder, and the pudendal nerve closes the outer sphincter.",
    function () {
      var o = p("M20 46C20 18 54 8 82 14C108 18 120 40 110 58C100 72 40 74 28 66C22 62 20 54 20 46Z", "fg-skin") + '<rect class="fg-metal" x="58" y="74" width="28" height="26" rx="7"/>';
      o += p("M65 100V300C65 312 79 312 79 300V100Z", "fg-cord") + '<rect class="fg-uln" x="63" y="168" width="18" height="46" rx="4"/><rect class="fg-med" x="63" y="254" width="18" height="40" rx="4"/>';
      o += p("M46 50C50 64 56 70 62 76", "fg-arrow") + p("M55 74L63 77L62 68", "fg-arrow");
      o += p("M250 228C286 228 300 256 292 284C286 304 268 314 258 322H242C232 314 214 304 208 284C200 256 214 228 250 228Z", "fg-skin") + p("M242 322V372M258 322V372", "fg-l");
      o += p("M230 316H242M258 316H270", "fg-bar") + '<rect class="fg-rad" x="226" y="342" width="16" height="16" rx="3"/><rect class="fg-rad" x="258" y="342" width="16" height="16" rx="3"/>';
      o += p("M81 190C150 190 196 200 218 236", "fg-arc") + p("M208 230L220 240L221 225", "fg-arrow") + p("M150 196C178 226 196 280 226 312", "fg-arc");
      o += p("M81 268C120 262 160 258 202 264", "fg-l") + p("M193 257L204 264L194 270", "fg-l");
      o += '<path class="fg-l" stroke-dasharray="1.5 5" d="M81 284C120 330 170 352 222 350"/>' + p("M213 343L224 350L214 357", "fg-l");
      o += t(124, 30, "Frontal lobe: says \"not yet\"") + t(94, 86, "Pons: switches between") + t(94, 100, "storing and emptying");
      o += t(4, 186, "T10", "dg-small") + t(4, 199, "to L2", "dg-small") + t(4, 270, "S2", "dg-small") + t(4, 283, "to S4", "dg-small");
      o += t(92, 166, "Hypogastric nerve: relaxes the wall,") + t(92, 180, "closes the neck") + t(88, 238, "Pelvic nerve:") + t(88, 252, "contracts") + t(84, 372, "Pudendal nerve:") + t(84, 386, "closes the outer sphincter");
      return o + t(250, 272, "Bladder", "", "middle") + t(282, 354, "Outer", "dg-small");
    });
  add("bladder-pressure", 340, 440, "Filling tests: five patterns", "Drawn patterns, not recordings. Upper line: pressure from the bladder muscle. Lower line: outer sphincter. The dashed line is 40 cmH2O.",
    "Five patterns. Normal: low pressure on filling, one contraction on voiding with a quiet sphincter. Overactive: contractions during filling. Overactive with sphincter dyssynergia: high contractions while the sphincter also contracts. Poor compliance: steady rise above 40. Underactive: no contraction on voiding.",
    function () {
      var emg = function (y, parts) { var d = "M6 " + y, x = 6; parts.forEach(function (q) { for (; x < q[0]; x += 3) d += "L" + x + " " + (y + (((x / 3) | 0) % 2 ? 1 : -1) * q[1]); }); return p(d + "L334 " + y, "fg-trace"); };
      var rows = [
        ["1  Normal", "M6 60C80 60 170 59 226 57C244 57 248 32 266 30C286 30 290 58 306 60H334", [[226, 2.5], [306, 0.3], [334, 2]]],
        ["2  Overactive, sphincter works in time", "M6 60H70C80 60 82 38 90 38C98 38 100 60 110 60H150C160 60 162 30 172 30C182 30 184 60 194 60H226C240 58 246 28 262 28C282 28 288 60 306 60H334", [[76, 2], [106, 0.4], [156, 2], [190, 0.4], [226, 2.2], [306, 0.4], [334, 2]]],
        ["3  Overactive, sphincter fights back", "M6 60H70C80 60 82 26 92 26C102 26 104 60 114 60H150C160 60 162 20 174 20C186 20 188 60 198 60H226C238 58 244 16 264 16C288 16 292 60 310 60H334", [[76, 1.6], [110, 6], [156, 1.6], [194, 6], [226, 1.8], [306, 7], [334, 1.8]]],
        ["4  Stiff wall, poor compliance", "M6 60C80 56 160 38 226 18C250 12 270 16 284 24C300 34 310 52 334 58", [[334, 1.4]]],
        ["5  Underactive", "M6 60C90 60 180 59 334 57", [[334, 1]]]];
      var o = t(110, 12, "Filling", "dg-small dg-m", "middle") + t(270, 12, "Passing urine", "dg-small dg-m", "middle") + p("M226 18V434", "fg-lead");
      rows.forEach(function (r, i) { var y = 16 + i * 84; o += '<g transform="translate(0 ' + y + ')">' + t(6, 12, r[0]) + '<path class="fg-lead" stroke-dasharray="3 4" d="M6 32H334"/>' + p(r[1], "fg-l") + emg(74, r[2]) + "</g>"; });
      return o;
    });

  /* ---- implants that read the brain or drive the cord ---- */
  function num(x, y, n) { return c(x, y, 9, "fg-hole") + t(x, y + 4, n, "dg-small", "middle"); }
  add("brain-spine-interface", 340, 372, "Brain-spine interface: the digital bridge", "Seen from behind. The signal goes round the injury and not through it.",
    "A brain with a recording implant over each motor cortex. The signal passes without a wire to a worn computer, which decodes the wish to move, and then to a pulse generator in the abdomen. A wire runs from the generator to a paddle electrode over the lumbosacral cord, below the injury in the neck.",
    function () {
      var o = p("M92 22C60 18 34 40 36 68C38 92 64 100 92 96C120 100 146 92 148 68C150 40 124 18 92 22Z", "fg-skin") + p("M92 22V96", "fg-thin");
      [[50, 46], [56, 72], [134, 46], [128, 72]].forEach(function (g) { o += p("M" + g[0] + " " + g[1] + "q10 -7 20 0".replace("20", g[0] > 92 ? "-20" : "20").replace("10", g[0] > 92 ? "-10" : "10"), "fg-thin"); });
      [64, 102].forEach(function (x) { o += '<rect class="fg-metal" x="' + x + '" y="28" width="18" height="18" rx="4"/>'; [5, 13].forEach(function (a) { [5, 13].forEach(function (b) { o += c(x + a, 28 + b, 1.7, "fg-dot"); }); }); });
      o += p("M85 96V236C80 244 79 262 84 276L92 300L100 276C105 262 104 244 99 236V96Z", "fg-cord");
      [-9, -4, 0, 4, 9].forEach(function (d) { o += p("M" + (92 + d * 0.5) + " " + (d ? 284 : 300) + "L" + (92 + d * 1.8) + " 344", "fg-thin"); });
      o += p("M80 132L90 126L94 136L104 130L104 142L94 148L90 138L80 144Z", "fg-dark");
      o += '<rect class="fg-metal" x="82" y="240" width="20" height="38" rx="4"/>'; [247, 255, 263, 271].forEach(function (y) { o += c(88, y, 1.8, "fg-dot") + c(96, y, 1.8, "fg-dot"); });
      o += p("M102 270C130 288 140 300 162 300", "fg-l") + '<rect class="fg-metal" x="162" y="284" width="40" height="30" rx="8"/>';
      o += '<rect class="fg-metal" x="184" y="118" width="48" height="32" rx="6"/>' + p("M193 134h6l4 -8l6 15l4 -10l3 3h8", "fg-trace");
      o += p("M124 42C164 50 192 78 204 112", "fg-arc") + p("M198 104L205 114L209 102", "fg-arrow") + p("M212 154C236 196 232 246 192 279", "fg-arc") + p("M194 266L190 280L205 279", "fg-arrow");
      o += num(162, 26, "1") + num(246, 110, "2") + num(216, 290, "3") + num(122, 250, "4");
      o += t(176, 24, "Recording implant over the") + t(176, 38, "leg area, one on each side");
      o += t(240, 138, "Worn computer") + t(240, 152, "decodes intent");
      o += t(212, 322, "Pulse generator") + t(212, 336, "in the abdomen") + t(114, 132, "Injury") + t(114, 146, "C5 to C6") + t(136, 246, "Electrode") + t(136, 260, "on the cord") + t(112, 344, "Nerves to the legs", "dg-small dg-m");
      return o;
    });
  add("bci-layers", 340, 268, "Where the electrodes sit", "Cut through the top of the head. The closer to the cells, the clearer the signal and the greater the risk.",
    "Layers from outside in: scalp, skull, dura and cortex. 1, electrode on the scalp. 2, grid between skull and dura. 3, stent electrode inside the superior sagittal sinus. 4, grid under the dura on the cortex. 5, needles in the cortex.",
    function () {
      var o = '<rect class="fg-skin" x="4" y="36" width="332" height="16"/><rect class="fg-metal" x="4" y="52" width="332" height="24"/>';
      o += p("M4 104C20 92 40 92 54 104C60 112 66 112 72 104C86 92 106 92 120 104C128 112 140 106 150 104L164 112V166H4Z", "fg-cord") + p("M336 104C320 92 300 92 286 104C280 112 274 112 268 104C254 92 234 92 220 104C212 112 200 106 190 104L176 112V166H336Z", "fg-cord");
      o += p("M4 86H152L170 116L188 86H336", "fg-l") + p("M152 86H188", "fg-l") + p("M170 116V166", "fg-l");
      o += '<rect class="fg-metal" x="22" y="28" width="24" height="8" rx="3"/>' + '<rect class="fg-metal" x="72" y="77" width="52" height="7" rx="2"/>';
      [80, 92, 104, 116].forEach(function (x) { o += c(x, 82, 1.8, "fg-dot"); });
      o += c(170, 95, 7, "fg-hole") + [0, 1, 2, 3, 4, 5].map(function (i) { return c(170 + 7 * Math.cos(i * 1.047), 95 + 7 * Math.sin(i * 1.047), 1.8, "fg-dot"); }).join("");
      o += '<rect class="fg-metal" x="222" y="88" width="42" height="6" rx="2"/>'; [229, 238, 247, 256].forEach(function (x) { o += c(x, 93, 1.8, "fg-dot"); });
      o += '<rect class="fg-metal" x="292" y="88" width="26" height="6" rx="2"/>'; [295, 300, 305, 310, 315].forEach(function (x) { o += p("M" + x + " 94V110", "fg-l"); });
      o += num(34, 14, "1") + p("M34 23V28", "fg-lead") + num(98, 14, "2") + p("M98 23V77", "fg-lead") + num(170, 14, "3") + p("M170 23V86", "fg-lead") + num(243, 14, "4") + p("M243 23V88", "fg-lead") + num(305, 14, "5") + p("M305 23V88", "fg-lead");
      o += t(8, 48, "Scalp", "dg-small") + t(8, 68, "Skull", "dg-small") + t(8, 83, "Dura", "dg-small") + t(8, 158, "Cortex", "dg-small");
      [["1  On the scalp (EEG)", 4, 190], ["2  Outside the dura", 4, 210], ["3  Inside the sagittal sinus", 4, 230], ["4  Under the dura, on the cortex", 4, 250], ].forEach(function (r) { o += t(r[1], r[2], r[0]); });
      return o + t(190, 190, "5  Needles in the cortex");
    });
})(window);
