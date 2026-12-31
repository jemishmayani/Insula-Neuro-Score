/* =========================================================================
   Insula Neuro Score — search help shared by every section.
   Each section ranks its own items for one literal query (0 exact … 8 anywhere in the text). wrap() adds, around that:
   - synonyms, abbreviations and US or UK spellings ("SAH", "subarachnoid hemorrhage"),
   - queries of several words in any order ("steroids head injury"),
   - spelling mistakes, only when nothing matches as typed ("manitol", "epilepsi").
   Pure functions; nothing is stored. Works in the browser (window.Find) and in Node tests.
   ========================================================================= */
(function (root) {
  "use strict";
  /* Each line is one meaning. A query that contains one form is also tried with the others. */
  var GROUPS = [
    "sah|subarachnoid haemorrhage|asah", "ich|intracerebral haemorrhage|brain haemorrhage", "ivh|intraventricular haemorrhage", "sdh|subdural haematoma|subdural", "csdh|chronic subdural", "edh|extradural haematoma|epidural haematoma|extradural",
    "tbi|head injury|traumatic brain injury|head trauma", "sci|spinal cord injury", "icp|intracranial pressure|raised icp", "cpp|cerebral perfusion pressure", "ais|ischaemic stroke", "tia|transient ischaemic attack",
    "cvt|cerebral venous thrombosis|cvst|sinus thrombosis", "avm|arteriovenous malformation", "davf|dural arteriovenous fistula|dural fistula", "evd|external ventricular drain|ventriculostomy", "vp shunt|ventriculoperitoneal shunt", "etv|endoscopic third ventriculostomy",
    "nph|normal pressure hydrocephalus", "iih|idiopathic intracranial hypertension|pseudotumor cerebri|pseudotumour cerebri", "se|status epilepticus", "gbs|guillain-barre|guillain barre|aidp", "mg|myasthenia gravis|myasthenia", "ms|multiple sclerosis",
    "pd|parkinson", "mnd|motor neurone disease|als|amyotrophic lateral sclerosis", "gbm|glioblastoma", "tbm|tb meningitis|tuberculous meningitis", "ncc|neurocysticercosis", "hsv|herpes simplex", "dvt|vte|deep vein thrombosis|venous thromboembolism",
    "di|diabetes insipidus|avp deficiency", "siadh|hyponatraemia|low sodium", "hypernatraemia|high sodium", "hypokalaemia|low potassium", "hyperkalaemia|high potassium", "lp|lumbar puncture|spinal tap", "acdf|anterior cervical discectomy",
    "mvd|microvascular decompression", "tn|trigeminal neuralgia", "dbs|deep brain stimulation", "dc|decompressive craniectomy", "gcs|glasgow coma scale|coma scale", "nihss|stroke scale", "mrs|modified rankin|rankin", "hb|house-brackmann|facial nerve grade",
    "cts|carpal tunnel", "csm|dcm|cervical myelopathy", "ces|cauda equina", "mscc|metastatic cord compression|cord compression", "rsi|rapid sequence", "vae|venous air embolism|air embolism", "mh|malignant hyperthermia", "ponv|postoperative nausea|nausea",
    "psh|paroxysmal sympathetic hyperactivity|storming", "nms|neuroleptic malignant", "lamotrigine|ltg", "levetiracetam|lev|keppra", "phenytoin|pht|dilantin|eptoin", "valproate|vpa|valproic acid", "carbamazepine|cbz", "tranexamic acid|txa", "alteplase|tpa|rtpa",
    "tenecteplase|tnk", "noradrenaline|norepinephrine|norad", "adrenaline|epinephrine", "paracetamol|acetaminophen", "pethidine|meperidine", "salbutamol|albuterol", "suxamethonium|succinylcholine|sux", "thiopental|thiopentone", "glyceryl trinitrate|nitroglycerin|gtn|ntg",
    "hypertonic saline|3% saline|hts", "potassium chloride|kcl", "lmwh|enoxaparin|clexane", "aspirin|ecosprin|acetylsalicylic acid", "ufh|heparin", "doac|noac|anticoagulant", "asm|aed|antiseizure|antiepileptic", "anti-tb|att|tuberculosis", "ncs|ncv|nerve conduction", "emg|electromyography", "eeg|electroencephalogram",
    "ssep|somatosensory evoked", "mep|motor evoked", "baep|baer|brainstem auditory", "ihc|immunohistochemistry", "csf|cerebrospinal fluid", "abg|blood gas|acid base", "oculocephalic|dolls eye|doll's eye", "oculovestibular|caloric", "fits|seizure", "bleed|haemorrhage",
    "slipped disc|disc herniation|disc prolapse|pivd", "bell's palsy|bells palsy", "brain death|brainstem death|brain-stem death", "tumour marker|molecular marker", "op note|operative note|operation note", "syringe pump|infusion"
  ].map(function (g) { return g.split("|"); });
  var UK = [["haem", "hem"], ["oedema", "edema"], ["tumour", "tumor"], ["paed", "ped"], ["anaes", "anes"], ["ischaem", "ischem"], ["aemia", "emia"], ["oesoph", "esoph"], ["centre", "center"], ["colour", "color"], ["fibre", "fiber"], ["diarrhoea", "diarrhea"], ["leucocyt", "leukocyt"], ["grey", "gray"], ["neurone ", "neuron "], ["isation", "ization"], ["orrhage", "orrage"]];
  var WORDS = Object.create(null), BYLEN = {}, N = 0;

  function norm(q) { return String(q == null ? "" : q).toLowerCase().replace(/[\u2019\u2018]/g, "'").replace(/\s+/g, " ").trim(); }
  function esc(s) { return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }
  var RES = null;
  function res() { return RES || (RES = GROUPS.map(function (g) { return g.map(function (w) { return new RegExp("(^|[^a-z0-9])" + esc(w) + "(?=$|[^a-z0-9])"); }); })); }

  /** Other ways to write q, best first, without q itself. */
  function variants(q) {
    q = norm(q); var out = [], add = function (x) { x = norm(x); if (x && x !== q && out.indexOf(x) < 0) out.push(x); };
    if (q.length < 2) return out;
    var uk = q; UK.forEach(function (p) { if (uk.indexOf(p[0]) < 0) uk = uk.split(p[1]).join(p[0]); }); add(uk);
    var us = q; UK.forEach(function (p) { us = us.split(p[0]).join(p[1]); }); add(us);
    var bases = uk === q ? [q] : [q, uk];
    res().forEach(function (g, i) {
      bases.forEach(function (b) {
        for (var k = 0; k < g.length; k++) if (g[k].test(b)) {
          GROUPS[i].forEach(function (w, j) { if (j !== k) add(b.replace(g[k], function (m, pre) { return pre + w; })); });
          break;   // the first form that is there is enough
        }
      });
    });
    return out.slice(0, 10);
  }
  /** Adds the words of a text to the list that spelling is corrected against. */
  function learn(text) {
    norm(text).split(/[^a-z0-9]+/).forEach(function (w) {
      if (w.length < 4 || w.length > 24 || /\d/.test(w) || WORDS[w]) return;
      WORDS[w] = 1; N++; (BYLEN[w.length] = BYLEN[w.length] || []).push(w);
    });
  }
  /** Edits between a and b (insert, delete, change, swap neighbours); max + 1 when there are more than max. */
  function dist(a, b, max) {
    var la = a.length, lb = b.length; if (Math.abs(la - lb) > max) return max + 1;
    var p2 = [], p = [], c = [], i, j; for (j = 0; j <= lb; j++) p[j] = j;
    for (i = 1; i <= la; i++) {
      c = [i]; var low = i;
      for (j = 1; j <= lb; j++) {
        var k = a.charCodeAt(i - 1) === b.charCodeAt(j - 1) ? 0 : 1;
        c[j] = Math.min(p[j] + 1, c[j - 1] + 1, p[j - 1] + k);
        if (i > 1 && j > 1 && a.charCodeAt(i - 1) === b.charCodeAt(j - 2) && a.charCodeAt(i - 2) === b.charCodeAt(j - 1)) c[j] = Math.min(c[j], p2[j - 2] + 1);
        if (c[j] < low) low = c[j];
      }
      if (low > max) return max + 1;
      p2 = p; p = c;
    }
    return p[lb];
  }
  function known(w) {   // a word, or the start of one
    if (WORDS[w]) return true;
    for (var L in BYLEN) if (Number(L) >= w.length) { var a = BYLEN[L]; for (var i = 0; i < a.length; i++) if (a[i].indexOf(w) === 0) return true; }
    return false;
  }
  /** q with its misspelt words put right, or null when there is nothing to correct or no close word. */
  function correct(q) {
    q = norm(q); var changed = false, lost = false;
    var out = q.split(" ").map(function (w) {
      if (w.length < 4 || !/^[a-z'-]+$/.test(w) || known(w)) return w;
      var max = w.length >= 8 ? 2 : 1, best = null, bd = max + 1;
      for (var L = w.length - max; L <= w.length + max; L++) (BYLEN[L] || []).forEach(function (x) {
        if (x[0] !== w[0] && bd <= 1) return;
        var d = dist(w, x, Math.min(max, bd)) + (x[0] === w[0] ? 0 : 0.5);
        if (d < bd) { bd = d; best = x; }
      });
      if (best && bd <= max) { changed = true; return best; }
      // the start of a longer word, misspelt: "levitirac"
      if (w.length >= 6) for (var M in BYLEN) if (Number(M) > w.length + max && !best) BYLEN[M].forEach(function (x) { if (!best && x[0] === w[0] && dist(w, x.slice(0, w.length), 1) <= 1) best = x; });
      if (best) { changed = true; return best; }
      lost = true; return w;
    }).join(" ");
    return changed && !lost ? out : null;
  }
  function merge(lists, key) {
    var seen = new Map(), out = [];
    lists.forEach(function (l) { l.forEach(function (x) { var k = key(x), o = seen.get(k); if (!o) { seen.set(k, x); out.push(x); } else if (x.r < o.r) Object.assign(o, x); }); });
    return out;
  }
  /** rank(q, …) for the literal query → rank with synonyms, words in any order and, when nothing matches, corrected spelling.
      key(row) identifies an item; opts.fix === false leaves spelling alone. */
  function wrap(rank, key) {
    key = key || function (x) { return x.item; };
    function run(q, rest) {
      var a = [q].concat(rest), first = rank.apply(null, a), lists = [first];
      variants(q).forEach(function (v) { lists.push(rank.apply(null, [v].concat(rest)).map(function (x) { return Object.assign({}, x, { r: x.r + 0.5 }); })); });
      var out = lists.length > 1 && lists.some(function (l, i) { return i && l.length; }) ? merge(lists, key).sort(function (x, y) { return x.r - y.r; }) : first;
      if (!out.length) {   // every word, in any order
        var ws = q.split(" ").filter(function (w) { return w.length > 1 && !/^(of|in|the|and|for|with|to|a|on)$/.test(w); });
        if (ws.length > 1) {
          var sets = ws.map(function (w) { var l = rank.apply(null, [w].concat(rest)); variants(w).forEach(function (v) { l = l.concat(rank.apply(null, [v].concat(rest))); }); var m = new Map(); l.forEach(function (x) { var k = key(x), o = m.get(k); if (!o || x.r < o.r) m.set(k, x); }); return m; });
          sets[0].forEach(function (x, k) { var r = x.r; for (var i = 1; i < sets.length; i++) { var y = sets[i].get(k); if (!y) return; r += y.r; } out.push(Object.assign({}, x, { r: 2 + r / sets.length })); });
          out.sort(function (x, y) { return x.r - y.r; });
        }
      }
      return out;
    }
    return function (q) {
      q = norm(q); var rest = [].slice.call(arguments, 1); if (!q) return [];
      var out = run(q, rest);
      if (!out.length && !api.literal) { var c = correct(q); if (c) out = run(c, rest); }
      return out;
    };
  }
  var api = { wrap: wrap, variants: variants, correct: correct, learn: learn, dist: dist, size: function () { return N; },
    literal: false,   // the app-wide search sets this for its first pass, so spelling is corrected only when no section matches
    _forget: function () { WORDS = Object.create(null); BYLEN = {}; N = 0; } };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.Find = api;
})(typeof window !== "undefined" ? window : this);
