/* =========================================================================
   Insula Neuro Score — Calculator & Guide renderer (UI layer)
   Renders input controls from inputDefinitions and displays the engine's
   ResultModel. Contains NO scoring rules: every number, state and message
   shown here comes from InsulaEngine.engine.calculate().
   ========================================================================= */
(function (global) {
  "use strict";
  var UI = global.UI, esc = UI.esc, Engine = global.InsulaEngine.engine;
  var Android = global.Android || null;

  /* ---------------- input controls ---------------- */
  function ntValue(a) { return a && typeof a === "object" && !Array.isArray(a) && a.nt; }
  function fieldId(d) { return "in-" + d.id; }

  function controlHTML(d, a) {
    var nt = ntValue(a), html = "";
    var help = d.help ? '<p class="field-help" id="' + fieldId(d) + '-help">' + esc(d.help) + "</p>" : "";
    var described = (d.help ? fieldId(d) + "-help " : "") + fieldId(d) + "-err";
    switch (d.type) {
      case "single":
        html = '<div class="choice-list" role="radiogroup" aria-labelledby="' + fieldId(d) + '-l" aria-describedby="' + described + '">' +
          d.options.map(function (o) { return choiceRow(d, "radio", o, !nt && a != null && String(a) === String(o.value)); }).join("") +
          (d.notTestable ? choiceRow(d, "radio", { value: "__nt", label: d.notTestable.label || "Not testable", detail: d.notTestable.description, code: d.notTestable.code || "NT", isNT: true }, !!nt) : "") + "</div>";
        break;
      case "multi":
        var sel = Array.isArray(a) ? a.map(String) : [];
        html = '<div class="choice-list" role="group" aria-labelledby="' + fieldId(d) + '-l" aria-describedby="' + described + '">' +
          d.options.map(function (o) { return choiceRow(d, "checkbox", o, sel.indexOf(String(o.value)) >= 0); }).join("") + "</div>";
        break;
      case "yesno":
        var labels = d.labels || { yes: "Yes", no: "No" }, cur = a === true ? "yes" : a === false ? "no" : a;
        html = '<div class="segmented choice-seg" role="radiogroup" aria-labelledby="' + fieldId(d) + '-l">' + ["no", "yes"].map(function (v) {
          return '<label' + (cur === v ? ' class="is-on"' : "") + '><input type="radio" class="vh" name="' + esc(d.id) + '" value="' + v + '" data-input="' + esc(d.id) + '"' + (cur === v ? " checked" : "") + ">" + esc(labels[v]) + "</label>";
        }).join("") + "</div>";
        break;
      case "dropdown":
        html = '<div class="select-wrap"><select id="' + fieldId(d) + '" data-input="' + esc(d.id) + '" aria-describedby="' + described + '"' + (nt ? " disabled" : "") + '><option value="">Select…</option>' +
          d.options.map(function (o) { return '<option value="' + esc(o.value) + '"' + (!nt && String(a) === String(o.value) ? " selected" : "") + ">" + esc(o.label) + "</option>"; }).join("") + "</select>" + UI.icon("down", "select-chev") + "</div>";
        break;
      case "number": case "integer": case "decimal":
        var step = d.type === "integer" ? 1 : d.type === "decimal" ? Math.pow(10, -(d.decimals || 1)) : "any";
        html = '<div class="number-field">' +
          (d.type === "integer" ? '<button type="button" class="stepper" data-step="-1" data-input="' + esc(d.id) + '" aria-label="Decrease ' + esc(d.short || d.label) + '"' + (nt ? " disabled" : "") + ">−</button>" : "") +
          '<input id="' + fieldId(d) + '" type="text" inputmode="' + (d.type === "integer" ? "numeric" : "decimal") + '" enterkeyhint="next" autocomplete="off" data-input="' + esc(d.id) + '" data-step-size="' + step + '" value="' + (nt || a == null ? "" : esc(a)) + '" aria-describedby="' + described + '"' + (nt ? " disabled" : "") + ">" +
          (d.type === "integer" ? '<button type="button" class="stepper" data-step="1" data-input="' + esc(d.id) + '" aria-label="Increase ' + esc(d.short || d.label) + '"' + (nt ? " disabled" : "") + ">+</button>" : "") +
          '<span class="unit">' + esc(d.unit || "") + " " + rangeText(d) + "</span></div>";
        break;
      case "measurement":
        var m = a && typeof a === "object" && !nt ? a : {}, unit = m.unit || d.units[0].id;
        html = '<div class="number-field"><input id="' + fieldId(d) + '" type="text" inputmode="decimal" autocomplete="off" data-input="' + esc(d.id) + '" data-part="value" value="' + esc(m.value == null ? "" : m.value) + '" aria-describedby="' + described + '"' + (nt ? " disabled" : "") + ">" +
          '<div class="select-wrap unit-select"><select data-input="' + esc(d.id) + '" data-part="unit" aria-label="Unit for ' + esc(d.short || d.label) + '"' + (nt ? " disabled" : "") + ">" +
          d.units.map(function (u) { return '<option value="' + esc(u.id) + '"' + (u.id === unit ? " selected" : "") + ">" + esc(u.label || u.id) + "</option>"; }).join("") + "</select>" + UI.icon("down", "select-chev") + "</div>" +
          '<span class="unit">' + rangeText(d, d.units[0].label) + "</span></div>";
        break;
    }
    if (d.notTestable && d.type !== "single") {
      html += '<label class="nt-toggle"><input type="checkbox" data-input="' + esc(d.id) + '" data-part="nt"' + (nt ? " checked" : "") + "> " + esc(d.notTestable.label || "Not testable") + "</label>";
    }
    if (d.notTestable && d.notTestable.reasons && nt) {
      html += '<div class="nt-reason"><label for="' + fieldId(d) + '-reason">Reason</label><div class="select-wrap"><select id="' + fieldId(d) + '-reason" data-input="' + esc(d.id) + '" data-part="reason"><option value="">Select reason…</option>' +
        d.notTestable.reasons.map(function (r) { return '<option' + (a.reason === r ? " selected" : "") + ">" + esc(r) + "</option>"; }).join("") + "</select>" + UI.icon("down", "select-chev") + "</div></div>";
    }
    var labelTag = (d.type === "dropdown" || ["number", "integer", "decimal", "measurement"].indexOf(d.type) >= 0) ? 'label for="' + fieldId(d) + '"' : "span";
    return '<fieldset class="field" id="f-' + esc(d.id) + '" data-field="' + esc(d.id) + '"><legend class="vh">' + esc(d.label) + "</legend>" +
      '<div class="field-head"><' + labelTag + ' class="field-label" id="' + fieldId(d) + '-l">' + esc(d.label) + "</" + labelTag.split(" ")[0] + ">" + (d.required === false ? '<span class="field-opt">Optional</span>' : "") + "</div>" +
      help + html + '<p class="field-error" id="' + fieldId(d) + '-err" role="alert"></p></fieldset>';
  }
  function rangeText(d, unitLabel) { return d.min != null && d.max != null ? "(" + d.min + "–" + d.max + (unitLabel ? " " + unitLabel : "") + ")" : ""; }
  var TYPE_LABEL = { score: "Score", grade: "Grade", classification: "Classification", measurement: "Measurement", rule: "Decision rule" };
  /** Range as the clinician reads it: grades and classes by their codes (MAS 0–4, Cognard I–V), not internal ordinals. */
  function rangeLabel(score) {
    var cm = score.calculationMethod;
    if (cm.type === "select") {
      var d = score.inputDefinitions.filter(function (x) { return x.id === cm.input; })[0], os = (d && d.options) || [];
      if (os.length && os.some(function (o) { return o.code != null && String(o.code) !== String(o.points); })) {
        if (os.every(function (o) { return String(o.code).toLowerCase() === String(o.label).toLowerCase(); })) return os.length + " categories";
        var codes = os.map(function (o) { return String(o.code); });
        return codes[0] + "–" + codes[codes.length - 1];
      }
    }
    return cm.range.min + "–" + cm.range.max;
  }
  /** The code/points tag beside an option; empty when it would only repeat the option's label (e.g. "Flexor"). */
  var sumTags = false;   // in a score that adds up, a worded code ("one", "≥80") gives way to the points it adds
  function ptsTag(code, points) { return code == null || (sumTags && points != null && !/^[A-Z]{0,2}\d+(\.\d+)?\+?$/.test(String(code))) ? points : code; }
  function optTag(o) {
    var t = ptsTag(o.code, o.points);
    if (/^(yes|no)$/.test(String(t))) return "";
    return t != null && String(t).toLowerCase() === String(o.label).toLowerCase() ? "" : t;
  }
  function choiceRow(d, kind, o, checked) {
    var tag = o.isNT ? (o.code || "NT") : optTag(o);
    return '<label class="choice' + (checked ? " is-on" : "") + (o.isNT ? " is-nt" : "") + '"><input type="' + kind + '" class="vh" name="' + esc(d.id) + '" value="' + esc(o.value) + '" data-input="' + esc(d.id) + '"' + (checked ? " checked" : "") + ">" +
      '<span class="mark ' + kind + '" aria-hidden="true"></span><span class="choice-text"><span class="choice-label">' + esc(o.label) + "</span>" + (o.detail ? '<span class="choice-detail">' + esc(o.detail) + "</span>" : "") + "</span>" +
      (tag != null && tag !== "" ? '<span class="choice-pts" aria-hidden="true">' + esc(tag) + "</span>" : "") + "</label>";
  }

  /* ---------------- result panel (renders ResultModel only) ---------------- */
  /** Avoid "7 · NIHSS 7": if the state label only restates the value, show the tone name. */
  function stateLabel(r) {
    var l = String(r.state.label || ""), d = String(r.display);
    return l && d !== "–" && l.indexOf(d) >= 0 && l.replace(d, "").replace(/[^A-Za-z]/g, "").length <= 6 ? UI.TONE_LABEL[r.state.tone] : l;
  }
  /* Result order: Score → Breakdown → Interpretation → Context → Considerations → Limitations → Confounders → Boundaries → Related */
  /** Short form for the narrow points column; the full wording is already in the middle column. */
  function ptsCell(r) {
    var d = String(r.status !== "complete" ? "–" : r.display);
    if (d.length <= 6) return d;
    var last = d.split(" ").pop();
    return last.length <= 6 && /[0-9IVX+\-]/.test(last) ? last : "–";
  }
  /* Case-note sites for scores graded one side (and limb, reflex or joint) at a time. Built from the score's own
     "side" detail input and, when present, its reflex / joint / muscle input; MRC power gets upper and lower limb.
     Nothing here changes a result: it only labels the line saved to case notes. */
  var CHART_MODE = {};   // per score, this session only: which recording view was last used
  var VIRTUAL_SITES = { mrc: [{ value: "upper limb", label: "Upper limb" }, { value: "lower limb", label: "Lower limb" }] };
  function sitePlan(score) {
    var side = score.inputDefinitions.filter(function (d) { return d.id === "side" && d.type === "single"; })[0];
    if (!side) return null;
    var siteDef = score.inputDefinitions.filter(function (d) { return d.detail && (d.type === "single" || d.type === "dropdown") && ["reflex", "site", "muscle"].indexOf(d.id) >= 0; })[0];
    var sites = siteDef ? siteDef.options.filter(function (o) { return o.value !== "other"; }) : (VIRTUAL_SITES[score.id] || [null]);
    var targets = [];
    sites.forEach(function (st) { side.options.forEach(function (sd) {
      var lab = sd.label + (st ? " " + (String(st.label).charAt(0).toLowerCase() + String(st.label).slice(1)) : "");
      targets.push({ side: sd.value, site: st ? st.value : null, label: lab, key: lab.toLowerCase(), sideCode: sd.code || sd.label.charAt(0), row: st ? st.label : "" });
    }); });
    var main = score.inputDefinitions.filter(function (d) { return !d.detail && d.type === "single"; })[0];
    return { sideId: side.id, side: side, siteId: siteDef ? siteDef.id : null, sites: sites, virtual: !siteDef && !!VIRTUAL_SITES[score.id], sides: side.options.length, targets: targets, main: main };
  }
  /* Both-sides chart: every site in rows, left and right in columns, one grade per cell. MRC power is charted by
     muscle group (plain movement names only). Empty cells are simply not recorded. */
  var CHART_ROWS = { mrc: ["Shoulder abduction", "Elbow flexion", "Elbow extension", "Wrist extension", "Finger flexion", "Finger abduction",
                           "Hip flexion", "Knee extension", "Knee flexion", "Ankle dorsiflexion", "Great toe extension", "Ankle plantarflexion"] };
  function chartRows(score, plan) {
    if (CHART_ROWS[score.id]) return CHART_ROWS[score.id].map(function (l) { return { value: null, label: l }; });
    return plan.sites.map(function (st) { return st ? { value: st.value, label: st.label } : { value: null, label: plan.main ? plan.main.label : score.abbreviation }; });
  }
  function chartLabel(sd, row, plan) { return sd.label + (plan.sites[0] || CHART_ROWS[plan.scoreId] ? " " + row.label.charAt(0).toLowerCase() + row.label.slice(1) : ""); }
  function chartHTML(score, plan, saved) {
    var savedBy = {}; (saved || []).forEach(function (x) { savedBy[String(x.label || "").toLowerCase()] = x; });
    var rows = chartRows(score, plan), filled = 0, total = rows.length * plan.side.options.length;
    var body = rows.map(function (row, ri) {
      return '<tr><th scope="row">' + esc(row.label) + "</th>" + plan.side.options.map(function (sd) {
        var lab = chartLabel(sd, row, plan), sv = savedBy[lab.toLowerCase()]; if (sv) filled++;
        return '<td><div class="select-wrap chart-sel' + (sv ? " is-saved" : "") + '"><select data-chart-cell="' + ri + '" data-side="' + esc(sd.value) + '" aria-label="' + esc(lab) + '"><option value="">–</option>' +
          plan.main.options.map(function (o) { var c = o.code != null ? o.code : o.value; return '<option value="' + esc(o.value) + '"' + (sv && String(sv.opt) === String(o.value) ? " selected" : "") + ' label="' + esc(c) + '">' + esc(String(c) === o.label ? c : c + " · " + o.label) + "</option>"; }).join("") +
          "</select>" + UI.icon("down", "select-chev") + "</div></td>";
      }).join("") + "</tr>";
    }).join("");
    return '<div class="calc-chart-in"><p class="field-help">Pick a grade for each site you examined. Leave the rest as –; they are not recorded.</p>' +
      '<div class="table-scroll"><table class="chart-table"><thead><tr><th scope="col"><span class="vh">Site</span></th>' + plan.side.options.map(function (sd) { return '<th scope="col">' + esc(sd.label) + "</th>"; }).join("") + "</tr></thead><tbody>" + body + "</tbody></table></div>" +
      '<p class="field-help chart-count" aria-live="polite">' + filled + " of " + total + " saved in case notes.</p>" +
      UI.PrimaryButton({ label: "Save chart to case notes", icon: "notes", act: "chart-save", block: true }) +
      '<details class="chart-key"><summary>Grade key</summary><ul>' + plan.main.options.map(function (o) { return "<li><b>" + esc(o.code != null ? o.code : o.value) + "</b> " + esc(o.label) + "</li>"; }).join("") + "</ul></details></div>";
  }
  function siteHTML(plan, cur, saved) {
    if (!plan) return "";
    var savedBy = {}; (saved || []).forEach(function (x) { savedBy[String(x.label || "").toLowerCase()] = x; });
    var done = plan.targets.filter(function (t) { return savedBy[t.key]; }).length;
    return '<div class="case-sites"><span class="case-sites-l" id="case-sites-l">Record for</span>' +
      '<div class="case-site-grid" role="group" aria-labelledby="case-sites-l" style="--cols:' + plan.sides + '">' + plan.targets.map(function (t) {
        var on = cur && t.side === cur.side && (t.site == null || t.site === cur.site), sv = savedBy[t.key];
        return '<button type="button" class="case-site' + (on ? " is-on" : "") + (sv ? " is-saved" : "") + '" data-act="case-site" data-side="' + esc(t.side) + '" data-site="' + esc(t.site == null ? "" : t.site) + '" aria-pressed="' + !!on + '">' +
          '<span class="case-site-mark" aria-hidden="true">' + (sv ? UI.icon("success") : "") + '</span><span class="case-site-t">' + esc(t.label) + "</span>" +
          (sv ? '<span class="case-site-v">' + esc(sv.value || "saved") + "</span>" : '<span class="case-site-v is-empty">not saved</span>') + "</button>";
      }).join("") + "</div>" +
      '<p class="field-help case-sites-help">' + done + " of " + plan.targets.length + " saved. Record only what you examined; the rest can stay empty.</p></div>";
  }
  function siteTarget(plan, answers, virtualSite) {
    if (!plan || answers[plan.sideId] == null || typeof answers[plan.sideId] === "object") return null;
    var site = plan.siteId ? answers[plan.siteId] : plan.virtual ? virtualSite : null;
    if ((plan.siteId || plan.virtual) && (site == null || site === "other")) return { side: answers[plan.sideId], site: null, partial: true };
    return plan.targets.filter(function (t) { return t.side === answers[plan.sideId] && t.site === (site == null ? null : site); })[0] || null;
  }

  /** Published figures for each result (score.outcomes): what happened to the patients in the paper. The row for this
      result is marked; in the guide (no result) none is. */
  function outcomeRowOn(row, r) {
    if (!r || r.status !== "complete") return false;
    if (row.states) return row.states.indexOf(r.state.id) >= 0;
    return typeof r.total === "number" && r.total >= row.min && r.total <= row.max;
  }
  function outcomesHTML(o, r) {
    return '<table class="breakdown outcomes"><thead><tr>' + o.cols.map(function (c) { return '<th scope="col">' + esc(c).replace(/(\d)–(\d)/g, "$1\u2060–\u2060$2") + "</th>"; }).join("") + "</tr></thead><tbody>" +
      o.rows.map(function (row) { var on = outcomeRowOn(row, r); return "<tr" + (on ? ' class="is-this"' : "") + ">" + row.cells.map(function (c, i) {
        return i ? "<td>" + esc(c) + "</td>" : '<th scope="row">' + esc(c) + (on ? '<span class="this-tag">This result</span>' : "") + "</th>"; }).join("") + "</tr>"; }).join("") + "</tbody></table>" +
      '<p class="outcomes-src">' + esc(o.source) + ". " + (o.note ? esc(o.note) + " " : "") + "These describe the patients studied, not this patient.</p>";
  }
  function resultHTML(score, r, links, guideHref, withCase, caseUI) {
    sumTags = score.calculationMethod.type === "sum";
    var tone = r.state.tone, pres = r.presentation || {};
    var meter = r.bands ? UI.ScaleMeter({ min: r.range.min, max: r.range.max, value: r.status === "complete" ? r.total : null, bands: r.bands, label: score.abbreviation }) : "";
    var h = UI.ResultCard({ tone: tone, label: stateLabel(r), value: r.display, typeLabel: pres.typeLabel,
      formula: r.formula, formulaJoin: r.formula && r.status === "complete" && r.formulaEquals !== false ? "=" : null,
      meta: UI.TONE_LABEL[tone] + (score.itemType === "rule" ? "" : " · " + score.abbreviation + " range " + rangeLabel(score)), summary: r.state.summary, meter: meter });
    if (r.warnings.length) h += '<div class="result-block" data-block="warnings">' + r.warnings.map(function (w) { return UI.WarningBanner({ title: "Check", message: w.message }); }).join("") + "</div>";
    var canShare = r.status === "complete" || r.status === "not-interpretable";
    // Case notes: straight under the result, so each entry is saved without scrolling
    var cu = caseUI || {};
    if (withCase) h += '<div class="result-block case-add">' + (cu.html || "") + '<div class="case-add-fields"><div class="cs-field"><label for="case-label">' + (cu.html ? "Extra label (optional)" : "Label for case notes (optional)") + '</label>' +
      '<input type="text" id="case-label" autocomplete="off" maxlength="60" placeholder="' + (cu.html ? "e.g. deltoid, Day 2, post-op" : "e.g. Right upper limb, Day 2, post-op") + '"></div>' +
      '<label class="cs-check-row"><input type="checkbox" id="case-detail"><span>Include each item in the note</span></label></div>' +
      (cu.html ? "" : '<p class="field-help">Each label is kept as its own line, so the same score can be added for each limb, side or time.</p>') +
      UI.PrimaryButton({ label: cu.target ? (cu.saved ? "Update: " : "Save: ") + cu.target : "Add to case notes", icon: "notes", act: "calc-case", disabled: !canShare, block: true }) + "</div>";
    // Breakdown
    var bdHTML = '<div class="table-scroll"><table class="breakdown result-breakdown"><colgroup><col class="c-item"><col class="c-value"><col class="c-pts"></colgroup><tbody>' + r.breakdown.map(function (c) {
      var shown = c.items.filter(function (it) { var d = score.inputDefinitions.filter(function (x) { return x.id === it.inputId; })[0]; return !(d && d.detail && it.status === "empty"); });
      if (!shown.length) return "";
      var rows = shown.map(function (it) {
        var tag = it.status === "ok" ? ptsTag(it.code, it.points) : it.status === "nt" ? it.code : "–";
        if (tag != null && String(tag).toLowerCase() === String(it.display).toLowerCase()) tag = "";
        return '<tr class="bd-' + it.status + '"><th scope="row">' + esc(it.short) + "</th><td>" + esc(it.display) + (it.reason ? " (" + esc(it.reason) + ")" : "") +
          '</td><td class="pts">' + esc(tag) + "</td></tr>";
      }).join("");
      var head = shown.length > 1 && c.showSubtotal !== false ? '<tr class="bd-group"><th scope="rowgroup" colspan="2">' + esc(c.label) + '</th><td class="pts">' + (c.subtotal == null ? "–" : c.subtotal) + "</td></tr>" : "";
      return head + rows;
    }).join("") + '<tr class="bd-total"><th scope="row">Result</th><td>' + esc(r.state.label) + '</td><td class="pts">' + esc(ptsCell(r)) + "</td></tr></tbody></table></div>";
    h += '<div class="result-block" data-block="breakdown">' + UI.Collapsible({ key: "breakdown", title: "Breakdown", icon: "list", body: bdHTML }) + "</div>";
    // Interpretation
    var interpItems = [];
    if (r.state.detail) interpItems.push({ text: r.state.detail, importance: tone === "high" || tone === "critical" ? "major" : "standard" });
    if (pres.describes) interpItems.push({ title: "Result type: " + pres.typeLabel, text: pres.describes });
    if (interpItems.length) h += '<div class="result-block" data-block="interpretation">' + UI.InsightSection({ section: { type: "interpretation", title: "Interpretation", question: "What does the result represent?", items: interpItems }, collapsible: true }) + "</div>";
    if (score.outcomes) h += '<div class="result-block" data-block="outcomes">' + UI.Collapsible({ key: "outcomes", title: score.outcomes.title, icon: "chart", body: outcomesHTML(score.outcomes, r) }) + "</div>";
    // Insight sections (same structured content as the guide)
    (r.insightSet ? r.insightSet.sections : []).forEach(function (sec) {
      h += '<div class="result-block" data-block="' + sec.type + '">' + UI.InsightSection({ section: sec, collapsible: true }) + "</div>";
    });
    if (r.related.length) h += '<div class="result-block" data-block="related"><h3 class="result-h">Related scores</h3><div class="chip-row">' + r.related.map(function (x) {
      var l = links(x.id); return l ? '<a class="chip" href="' + l.href + '" data-nav>' + esc(l.label) + ' <span class="n">' + esc(x.relation) + "</span></a>" : ""; }).join("") + "</div></div>";
    h += '<div class="result-block btn-row">' + (guideHref ? UI.SecondaryButton({ label: "Guide", icon: "guide", href: guideHref, replace: true, data: { role: "open-guide" } }) : "") +
      UI.SecondaryButton({ label: "Reset", icon: "reset", act: "calc-reset" }) +
      UI.SecondaryButton({ label: "Copy result", icon: "copy", act: "calc-copy", disabled: !canShare }) +
      UI.SecondaryButton({ label: "Share", icon: "share", act: "calc-share", disabled: !canShare }) + "</div>";
    h += '<p class="fineprint">' + esc(score.version.label) + " · content v" + esc(score.contentVersion) + ". Calculation and reference support; it does not diagnose or recommend treatment.</p>";
    return h;
  }
  function shareText(score, r) {
    var lines = [r.shareText || (score.abbreviation + " " + r.display)];
    r.breakdown.forEach(function (c) { c.items.forEach(function (it) { if (it.status === "ok" || it.status === "nt") lines.push(it.short + ": " + it.display + (it.reason ? " (" + it.reason + ")" : "") + " [" + (it.status === "nt" ? it.code : ptsTag(it.code, it.points)) + "]"); }); });
    r.warnings.forEach(function (w) { lines.push("Note: " + w.message); });
    lines.push(score.version.label + ". Calculated with Insula Neuro Score; interpret in clinical context.");
    return lines.join("\n");
  }

  /* ---------------- mount ---------------- */
  /** Draws the calculator again in a new, empty copy of its box, so the old box takes its listeners with it.
      (Mounting twice in the same box made every tap count twice: + added 2.) Returns the new box. */
  function remount(el, score, answers, opts) {
    if (!el.parentNode) return el;   // the page was left; the answers are kept for the next visit
    var box = el.cloneNode(false); el.parentNode.replaceChild(box, el); mount(box, score, answers, opts); return box;
  }
  /** mount(el, score, answers, opts) — answers object is mutated in place (session memory only). */
  function mount(el, score, answers, opts) {
    opts = opts || {};
    var links = opts.links || function () { return null; };
    sumTags = score.calculationMethod.type === "sum";
    var plan = opts.onCase ? sitePlan(score) : null, virtualSite = null, diagramKey = null;
    if (plan) plan.scoreId = score.id;
    var details = score.inputDefinitions.filter(function (d) { return d.detail && !(plan && (d.id === plan.sideId || d.id === plan.siteId)); });
    var grouped = score.components.map(function (c) {
      var defs = c.inputs.map(function (id) { return score.inputDefinitions.filter(function (d) { return d.id === id; })[0]; }).filter(function (d) { return !d.detail; });
      if (!defs.length) return "";
      var inner = defs.map(function (d) { return controlHTML(d, answers[d.id]); }).join("");
      return score.components.length > 1 && defs.length > 1 ? '<section class="input-group"><h3 class="input-group-h">' + esc(c.label) + "</h3>" + inner + "</section>" : inner;
    }).join("") +
      (details.length ? '<section class="input-group input-details"><h3 class="input-group-h">Details for your note</h3><p class="field-help">Optional. Added to the copied result; they never change the result.</p>' +
        details.map(function (d) { return controlHTML(d, answers[d.id]); }).join("") + "</section>" : "");
    var chartOn = !!(plan && CHART_MODE[score.id]);
    var modeSeg = plan ? '<div class="segmented calc-mode" role="tablist" aria-label="How to record">' +
      '<button type="button" role="tab" data-act="calc-mode" data-value="one" aria-selected="' + !chartOn + '"' + (chartOn ? "" : ' class="is-on"') + ">One at a time</button>" +
      '<button type="button" role="tab" data-act="calc-mode" data-value="chart" aria-selected="' + chartOn + '"' + (chartOn ? ' class="is-on"' : "") + ">Both sides chart</button></div>" : "";
    el.innerHTML = modeSeg + (plan ? '<div class="calc-chart"' + (chartOn ? "" : " hidden") + "></div>" : "") + '<div class="detail-grid two calc"' + (chartOn ? " hidden" : "") + '><form class="calc-inputs" novalidate onsubmit="return false" aria-label="' + esc(score.abbreviation) + ' inputs">' +
      (score.calculatorNotice ? '<div class="calc-notice">' + UI.Notice(score.calculatorNotice) + "</div>" : "") +
      (global.Diagrams && Diagrams.has(score.id) ? '<div class="calc-diagram">' + UI.Collapsible({ key: "diagram", title: Diagrams.title(score.id), icon: "target", open: true, cls: "diagram-sec", body: Diagrams.html(score.id, true) }) + "</div>" : "") +
      '<div class="calc-progress" aria-live="polite"></div>' + grouped + '</form><div class="aside"><section id="result" aria-label="Result" tabindex="-1"></section></div></div>' +
      '<button type="button" class="result-bar" data-act="calc-jump" aria-label="Jump to result"></button>';

    var last = null, lastSig = null, barHidden = false;
    el.addEventListener("focusin", function (ev) { var k = ev.target.getAttribute && ev.target.getAttribute("data-input"); if (global.Diagrams && k !== diagramKey) { diagramKey = k; Diagrams.sync(el, score.id, answers, k); } });
    function caseUI() {
      if (!plan) return null;
      var saved = opts.caseSaved ? opts.caseSaved(score.id) : [], t = siteTarget(plan, answers, virtualSite);
      var sv = t && !t.partial && saved.some(function (x) { return String(x.label || "").toLowerCase() === t.key; });
      return { html: siteHTML(plan, t, saved), target: t && !t.partial ? t.label : "", saved: sv, key: JSON.stringify([saved, t, virtualSite]) };
    }
    var FIELDS = {}, lastProg = null, lastBar = null;
    var requiredCount = score.inputDefinitions.filter(function (d) { return d.required !== false; }).length;
    function fieldEl(id) { var f = FIELDS[id]; if (!f || !f.isConnected) f = FIELDS[id] = el.querySelector('[data-field="' + id + '"]'); return f; }
    function update(changedId) {
      var r = Engine.calculate(score, answers); last = r;
      // Avoid unnecessary DOM work: rebuild the result panel only when the result actually changed.
      if (global.Diagrams) Diagrams.sync(el, score.id, answers, diagramKey);
      var cui = caseUI();
      var sig = JSON.stringify([r.status, r.display, r.formula, r.state, r.warnings, r.insights, r.limitations, r.breakdown, cui && cui.key]);
      if (sig !== lastSig) {
        var keep = document.getElementById("case-label"), kept = keep ? keep.value : "";
        document.getElementById("result").innerHTML = resultHTML(score, r, links, opts.guideHref, !!opts.onCase, cui); lastSig = sig;
        var nl = document.getElementById("case-label"); if (nl && kept) nl.value = kept;
      }
      // per-field errors & warning highlights (touch the DOM only where something changed)
      var errBy = {}, warnBy = {}, missBy = {};
      r.errors.forEach(function (e) { if (e.inputId && !errBy[e.inputId]) errBy[e.inputId] = e; });
      r.warnings.forEach(function (w) { (w.inputs || []).forEach(function (i) { warnBy[i] = true; }); });
      r.missing.forEach(function (i) { missBy[i] = true; });
      score.inputDefinitions.forEach(function (d) {
        var f = fieldEl(d.id); if (!f) return;
        var err = errBy[d.id], msg = err && !(changedId === d.id && opts.typing) ? err.message : "";   // don't nag while a number is mid-entry
        var errEl = f.querySelector(".field-error"); if (errEl && errEl.textContent !== msg) errEl.textContent = msg;
        f.classList.toggle("has-error", !!err); f.classList.toggle("has-warning", !!warnBy[d.id] && !err); f.classList.toggle("is-missing", !!missBy[d.id]);
      });
      var total = requiredCount, done = total - r.missing.length;
      var prog = '<span class="bar"><i style="width:' + Math.round(done / total * 100) + '%"></i></span>' + done + " of " + total + " answered";
      if (prog !== lastProg) {
        var pg = el.querySelector(".calc-progress"), pi = pg.querySelector(".bar i");
        if (pi) { pi.style.width = Math.round(done / total * 100) + "%"; pg.lastChild.nodeValue = done + " of " + total + " answered"; }   // keep the bar so it glides
        else pg.innerHTML = prog;
        lastProg = prog;
      }
      var bar = el.querySelector(".result-bar");
      var barCls = "result-bar tone-" + r.state.tone + (barHidden ? " is-hidden" : "");
      if (bar && bar.className !== barCls) bar.className = barCls;
      // Compact only code-style formulas (e.g. "E3 + V4 + M5" → "E3 V4 M5"); other formulas are not shown in the bar.
      var compact = r.formula && /^[A-Z]+[A-Z0-9]*( \+ [A-Z]+[A-Z0-9]*)+$/.test(r.formula) ? r.formula.replace(/ \+ /g, " ") : null;
      var barValue = compact ? (r.status === "complete" ? compact + " = " + r.display : compact) : r.display;
      var barHTML = UI.stateIcon(r.state.tone) + '<span class="rb-value' + (compact ? " has-formula" : "") + '">' + esc(barValue) + '</span><span class="rb-label">' + esc(r.status === "incomplete" ? done + " of " + total + " answered" : stateLabel(r)) + "</span>" + UI.icon("down");
      if (bar) bar.style.setProperty("--done", total ? (done / total).toFixed(3) : "1");
      if (bar && barHTML !== lastBar) { bar.innerHTML = barHTML; lastBar = barHTML; }
      if (opts.onResult) opts.onResult(r);
    }
    function setAnswer(id, v) { if (v === undefined) delete answers[id]; else answers[id] = v; }
    function def(id) { return score.inputDefinitions.filter(function (d) { return d.id === id; })[0]; }
    function syncChoices(id) {
      var f = fieldEl(id); if (!f) return;
      [].forEach.call(f.querySelectorAll("label.choice, .choice-seg > label"), function (l) { var i = l.querySelector("input"); var on = !!(i && i.checked); if (l.classList.contains("is-on") !== on) l.classList.toggle("is-on", on); });
    }
    function rerenderField(id) {
      var d = def(id), f = el.querySelector('[data-field="' + id + '"]'), tmp = document.createElement("div");
      if (!f) return; tmp.innerHTML = controlHTML(d, answers[id]); f.replaceWith(tmp.firstChild);
    }

    el.addEventListener("keydown", function (ev) {
      var t = ev.target; if (ev.key !== "Enter" || t.tagName !== "INPUT" || t.type !== "text") return;
      ev.preventDefault();
      var all = [].slice.call(el.querySelectorAll('input[type=text][data-input]:not([disabled])')), i = all.indexOf(t);
      if (i >= 0 && i < all.length - 1) all[i + 1].focus(); else t.blur();
    });
    /* Minimal taps: after answering a choice, bring the next unanswered question into view (scroll only; focus stays put). */
    var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
    function revealNext(id) {
      var f = el.querySelector('[data-field="' + id + '"]'); if (!f) return;
      var fields = [].slice.call(el.querySelectorAll(".field")), i = fields.indexOf(f);
      for (var j = i + 1; j < fields.length; j++) {
        var nid = fields[j].getAttribute("data-field");
        if (answers[nid] === undefined) {
          var r = fields[j].getBoundingClientRect(), barH = (document.querySelector(".result-bar:not(.is-hidden)") || { offsetHeight: 0 }).offsetHeight + 72;
          if (r.top > window.innerHeight - barH - 40) window.scrollBy({ top: r.top - 120, behavior: reduce ? "auto" : "smooth" });
          return;
        }
      }
    }
    el.addEventListener("change", function (ev) {
      var t = ev.target, id = t.getAttribute("data-input"); if (!id) return;
      var d = def(id), part = t.getAttribute("data-part");
      if (part === "nt") { setAnswer(id, t.checked ? { nt: true } : undefined); rerenderField(id); }
      else if (part === "reason") { setAnswer(id, { nt: true, reason: t.value || undefined }); }
      else if (part === "unit") { var cur = answers[id] && !ntValue(answers[id]) ? answers[id] : {}; setAnswer(id, { value: cur.value, unit: t.value }); }
      else if (d.type === "single") {
        var wasNT = !!ntValue(answers[id]);
        setAnswer(id, t.value === "__nt" ? { nt: true } : t.value);
        // A plain choice only moves the highlight: no need to rebuild the field (keeps focus, avoids a layout pass).
        if (wasNT || t.value === "__nt") rerenderField(id); else syncChoices(id);
        if (t.value !== "__nt") setTimeout(function () { revealNext(id); }, 0);
      }
      else if (d.type === "multi") {
        var checked = [].slice.call(el.querySelectorAll('input[name="' + id + '"]:checked')).map(function (x) { return x.value; });
        setAnswer(id, checked.length ? checked : undefined); rerenderField(id);
      }
      else if (d.type === "yesno") { setAnswer(id, t.value); syncChoices(id); }
      else if (d.type === "dropdown") setAnswer(id, t.value || undefined);
      else return;
      var nf = el.querySelector('[data-field="' + id + '"] [data-input="' + id + '"]' + (part ? '[data-part="' + part + '"]' : ':checked') ) || el.querySelector('[data-field="' + id + '"] [data-input]');
      if (nf && nf !== document.activeElement && (part || d.type !== "dropdown")) nf.focus({ preventScroll: true });
      opts.typing = false; update(id);
    });
    el.addEventListener("input", function (ev) {
      var t = ev.target, id = t.getAttribute("data-input"); if (!id || t.tagName !== "INPUT" || t.type !== "text") return;
      var d = def(id);
      if (d.type === "measurement") { var cur = answers[id] && !ntValue(answers[id]) ? answers[id] : {}; setAnswer(id, t.value === "" && !cur.unit ? undefined : { value: t.value, unit: cur.unit || d.units[0].id }); }
      else setAnswer(id, t.value === "" ? undefined : t.value);
      opts.typing = true; update(id);
    });
    el.addEventListener("focusout", function (ev) {
      if (ev.target.getAttribute && ev.target.getAttribute("data-input") && ev.target.type === "text") { opts.typing = false; update(); }
    });
    el.addEventListener("click", function (ev) {
      var b = ev.target.closest("button"); if (!b) return;
      if (b.getAttribute("data-act") === "case-site" && plan) {
        setAnswer(plan.sideId, b.getAttribute("data-side")); rerenderField(plan.sideId);
        var st = b.getAttribute("data-site") || null;
        if (plan.siteId) { setAnswer(plan.siteId, st == null ? undefined : st); rerenderField(plan.siteId); } else virtualSite = st;
        opts.typing = false; update(plan.sideId);
        var nb = document.querySelector('.case-site[aria-pressed="true"]'); if (nb) nb.focus({ preventScroll: true });
        return;
      }
      if (b.hasAttribute("data-step")) {
        var id = b.getAttribute("data-input"), d = def(id), inp = el.querySelector("#" + fieldId(d)), cur = Number(inp.value);
        var next = inp.value === "" || isNaN(cur) ? (Number(b.getAttribute("data-step")) > 0 ? d.min : d.max) : Math.round(cur) + Number(b.getAttribute("data-step"));
        next = Math.max(d.min, Math.min(d.max, next)); inp.value = next; setAnswer(id, String(next)); opts.typing = false; update(id); return;
      }
      var act = b.getAttribute("data-act");
      if (act === "calc-reset") {
        var snap = JSON.parse(JSON.stringify(answers));
        Object.keys(answers).forEach(function (k) { delete answers[k]; }); var now = remount(el, score, answers, opts);
        if (opts.toast) opts.toast("Inputs cleared", { label: "Undo", run: function () { Object.keys(answers).forEach(function (k) { delete answers[k]; }); Object.keys(snap).forEach(function (k) { answers[k] = snap[k]; }); now = remount(now, score, answers, opts); } });
        var first = now.querySelector("[data-input]"); if (first) first.focus({ preventScroll: true }); window.scrollTo(0, 0);
      }
      else if (act === "calc-copy" && last) UI.copyText(shareText(score, last), function (ok) { if (opts.toast) opts.toast(ok ? "Result copied" : "Copy failed"); });
      else if (act === "calc-share" && last) UI.shareText(shareText(score, last), function (ok) { if (opts.toast) opts.toast(ok ? "Result copied" : "Copy failed"); });
      else if (act === "calc-case" && last && opts.onCase) {
        var lab = el.querySelector("#case-label"), det = el.querySelector("#case-detail");
        var lines = shareText(score, last).split("\n"), items = lines.slice(1, -1).filter(function (l) { return l.indexOf("Note: ") !== 0; });
        var tg = siteTarget(plan, answers, virtualSite), extra = lab ? lab.value.trim() : "";
        var site = tg && !tg.partial ? tg.label : "";
        var mo = plan && plan.main ? plan.main.options.filter(function (o) { return String(o.value) === String(answers[plan.main.id]); })[0] : null;
        opts.onCase(score, last, { label: site ? site + (extra ? ", " + extra : "") : extra, site: site, extra: extra, row: tg && !tg.partial ? tg.row : "", side: tg && !tg.partial ? tg.sideCode : "",
          code: mo ? (mo.code != null ? mo.code : mo.value) : "", opt: mo ? mo.value : "", details: det && det.checked ? items : [] });
        if (lab) lab.value = "";
        if (plan) { lastSig = null; update(); }
      }
      else if (act === "calc-jump") { var res = document.getElementById("result"); res.scrollIntoView({ block: "start" }); res.focus({ preventScroll: true }); }
    });
    if (opts.noBar) { var nb = el.querySelector(".result-bar"); if (nb) nb.remove(); }
    function renderChart() {
      var box = el.querySelector(".calc-chart"); if (!box) return;
      box.innerHTML = chartHTML(score, plan, opts.caseSaved ? opts.caseSaved(score.id) : []);
    }
    function setMode(chart) {
      CHART_MODE[score.id] = chart; el.classList.toggle("is-chart", chart);
      el.querySelector(".calc-chart").hidden = !chart; el.querySelector(".detail-grid.calc").hidden = chart;
      [].forEach.call(el.querySelectorAll('[data-act="calc-mode"]'), function (b) { var on = (b.getAttribute("data-value") === "chart") === chart; b.classList.toggle("is-on", on); b.setAttribute("aria-selected", String(on)); });
      if (chart) renderChart(); else { lastSig = null; update(); }
      if (UI.refreshSegs) UI.refreshSegs();
    }
    function saveChart() {
      var rows = chartRows(score, plan), saved = opts.caseSaved ? opts.caseSaved(score.id) : [], n = 0, removed = 0;
      var savedBy = {}; saved.forEach(function (x) { savedBy[String(x.label).toLowerCase()] = x; });
      [].forEach.call(el.querySelectorAll("[data-chart-cell]"), function (sel) {
        var row = rows[+sel.getAttribute("data-chart-cell")], sv = sel.getAttribute("data-side");
        var sd = plan.side.options.filter(function (o) { return o.value === sv; })[0], lab = chartLabel(sd, row, plan);
        if (!sel.value) { if (savedBy[lab.toLowerCase()] && opts.caseRemove) { opts.caseRemove(score.id, lab); removed++; } return; }
        var a = {}; a[plan.main.id] = sel.value; a[plan.sideId] = sv; if (plan.siteId && row.value != null) a[plan.siteId] = row.value;
        var r = Engine.calculate(score, a); if (r.status !== "complete" && r.status !== "not-interpretable") return;
        var op = plan.main.options.filter(function (o) { return String(o.value) === sel.value; })[0];
        opts.onCase(score, r, { label: lab, site: lab, row: row.label, side: sd.code || sd.label.charAt(0), code: op && op.code != null ? op.code : sel.value, opt: sel.value, quiet: true, details: [] });
        n++;
      });
      renderChart();
      if (opts.toast) opts.toast(n ? n + " site" + (n === 1 ? "" : "s") + " saved to case notes" + (removed ? ", " + removed + " cleared" : "") : removed ? removed + " cleared from case notes" : "Pick at least one grade first", n || removed ? { label: "Open", run: function () { location.hash = "#/notes"; } } : null);
    }
    if (plan) {
      el.addEventListener("click", function (ev) {
        var b = ev.target.closest && ev.target.closest('[data-act="calc-mode"], [data-act="chart-save"]'); if (!b) return;
        if (b.getAttribute("data-act") === "calc-mode") setMode(b.getAttribute("data-value") === "chart"); else saveChart();
      });
      el.addEventListener("change", function (ev) { if (ev.target.hasAttribute && ev.target.hasAttribute("data-chart-cell")) ev.target.parentNode.classList.toggle("is-set", !!ev.target.value); });
      el.classList.toggle("is-chart", chartOn); if (chartOn) renderChart();
    }
    update();
    // Show the sticky result bar only while the result panel is out of view (any layout, any text size).
    var bar0 = el.querySelector(".result-bar"), resEl = document.getElementById("result");
    if (window.IntersectionObserver && bar0 && resEl) {
      var io = new IntersectionObserver(function (es) {
        if (!resEl.isConnected) { io.disconnect(); return; }   // the page was left: release the old calculator
        es.forEach(function (e) { barHidden = e.isIntersecting; bar0.classList.toggle("is-hidden", barHidden); });
      }, { threshold: [0, 0.15] });
      io.observe(resEl);
      window.addEventListener("hashchange", function stop() { if (!resEl.isConnected) { io.disconnect(); window.removeEventListener("hashchange", stop); } });
    }
    return { result: function () { return last; } };
  }

  /* ---------------- guide (renders model data only) ---------------- */
  var SELECT_TEXT = { grade: "The result is the single grade selected.", classification: "The result is the single category selected." };
  var COMP_HEAD = { score: "Scoring components", grade: "Grade definitions", classification: "Category definitions", measurement: "Inputs", rule: "Rule criteria" };
  var METHOD_TEXT = { sum: "The result is the sum of the item points.", select: "The result is the single level selected.", expression: "The result is derived from the item points using the published formula." };
  var NT_TEXT = { block: "If any item is not testable, no total is reported; the testable components are shown instead.",
    exclude: "Items marked untestable contribute no points and are flagged; the total may underestimate the true value." };
  /** The 14 Guide sections, in order. `id` is a stable anchor (g-<id>). */
  var GUIDE = [["overview", "Overview"], ["purpose", "Purpose"], ["population", "Intended population"], ["when", "When to use"], ["calculation", "Calculation"],
    ["interpretation", "Interpretation"], ["context", "Clinical context"], ["limitations", "Limitations"], ["confounders", "Confounders"], ["mistakes", "Common mistakes"],
    ["boundaries", "What it does not tell you"], ["related", "Related scores"], ["version", "Version"], ["sources", "Sources"]];
  function sentences(t) { return String(t || "").split(/(?<=[.;])\s+(?=[A-Z0-9])/).map(function (x) { return x.trim(); }).filter(Boolean); }
  function infoBox(title, html, tone) { return '<div class="g-box tone-' + (tone || "info") + '">' + (title ? '<b class="g-box-title">' + esc(title) + "</b>" : "") + html + "</div>"; }
  function factTable(rows) {
    return '<table class="g-facts"><tbody>' + rows.filter(function (r) { return r[1]; }).map(function (r) { return '<tr><th scope="row">' + esc(r[0]) + "</th><td>" + r[1] + "</td></tr>"; }).join("") + "</tbody></table>";
  }

  /** guideHTML(score, links, calcHref, ctx) — ctx: { clusters: [...], entry: id → catalogue entry } */
  function guideHTML(score, links, calcHref, ctx) {
    sumTags = score.calculationMethod.type === "sum";
    ctx = ctx || {}; var entry = ctx.entry || function () { return null; };
    var g = score.guideSections || {}, cm = score.calculationMethod, I = global.InsulaEngine.insights;
    var GI = I.forGuide(score), pres = I.presentation(score);
    var sec = function (t) { return GI.filter(function (x) { return x.type === t; })[0]; };
    var cards = function (t) { var x = sec(t); return x && x.items.length ? UI.InsightSection({ section: x, hideTitle: true }) : '<p class="lede">None listed.</p>'; };
    var notice = score.calculatorNotice ? UI.Notice(score.calculatorNotice) : "";
    var noticeKey = score.calculatorNotice ? score.calculatorNotice.title.toLowerCase().slice(0, 30) : null;
    var majors = sec("limitation").items.filter(function (i) { return i.importance === "major" && !(noticeKey && i.text.toLowerCase().indexOf(noticeKey) === 0); });
    var allLims = sec("limitation").items.length;

    /* 1 Overview: highlight box, at-a-glance table, key warnings (limitations surfaced at the top) */
    var overview = infoBox(null, "<p>" + esc(g.what) + "</p>", "primary") +
      (global.Diagrams && Diagrams.has(score.id) ? '<div class="guide-diagram" data-block="diagram"><h4 class="sub-h">' + UI.icon("target") + " " + esc(Diagrams.title(score.id)) + "</h4>" + Diagrams.html(score.id) + "</div>" : "") +
      factTable([["Type", esc(TYPE_LABEL[score.itemType] || "Score")], ["Result type", pres ? esc(pres.typeLabel) : ""]].concat(score.itemType === "rule" ? [] : [["Range", esc(rangeLabel(score))]]).concat([
                 ["Components", (function () { var n = score.inputDefinitions.filter(function (d) { return !d.detail; }).length; return n + (score.itemType === "score" ? " scored input" : " input") + (n === 1 ? "" : "s"); })()],
                 ["Version", esc(score.version.label)], ["Category", esc(score.subcategory)], ["Review", /pending/i.test(score.reviewStatus) ? "Pending independent clinician review" : esc(score.reviewStatus)]])) +
      '<div class="guide-warnings" data-block="key-warnings"><h4 class="sub-h">' + UI.icon("warning") + " Key warnings and limitations</h4>" + (notice || "") +
      (majors.length ? '<ul class="insight-list">' + majors.map(function (i) { return UI.InsightCard({ type: "limitation", item: { text: i.text, importance: "major" } }); }).join("") + "</ul>" : "") +
      '<a class="g-jump" href="#" data-jump="g-limitations">See all ' + allLims + " limitation" + (allLims === 1 ? "" : "s") + " →</a></div>";

    /* 4 When to use: bullet points */
    var whenList = sentences(g.whenToUse);
    var when = whenList.length > 1 ? '<ul class="g-points">' + whenList.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>" : "<p>" + esc(g.whenToUse) + "</p>";

    /* 5 Calculation: numbered steps, method box, component tables */
    var steps = sentences(g.howToPerform);
    var TYPE_COL = { score: "Value", grade: "Grade", classification: "Class", measurement: "Value" };
    var colHead = function (d) {
      if (d.type === "multi" || d.pointBands) return "Points";
      var asCode = !sumTags && (d.options || []).some(function (o) { return o.code != null && String(o.code) !== String(o.points); });
      if (!asCode) return "Points";
      return cm.type === "select" && cm.input === d.id ? (TYPE_COL[score.itemType] || "Value") : "Code";
    };
    var detailDefs = score.inputDefinitions.filter(function (d) { return d.detail; });
    var comps = score.components.map(function (c) {
      var defs = c.inputs.map(function (id) { return score.inputDefinitions.filter(function (x) { return x.id === id; })[0]; }).filter(function (d) { return !d.detail; });
      if (!defs.length) return "";
      var plain = defs.length > 1 && defs.every(function (d) { return !d.options && !d.pointBands && d.min != null; });
      if (plain) return '<div class="guide-comp"><h4>' + esc(c.label) + '</h4><div class="table-scroll"><table class="breakdown"><thead><tr><th scope="col">Input</th><th scope="col" class="pts">Range</th></tr></thead><tbody>' +
        defs.map(function (d) { return "<tr><td>" + esc(d.label) + (d.help ? '<br><span class="choice-detail">' + esc(d.help) + "</span>" : "") + '</td><td class="pts">' + d.min + "–" + d.max + (d.unit ? " " + esc(d.unit) : "") + "</td></tr>"; }).join("") +
        "</tbody></table></div></div>";
      return '<div class="guide-comp"><h4>' + esc(defs.length === 1 ? defs[0].label : c.label) + "</h4>" + defs.map(function (d) {
        var rows;
        if (d.options) rows = d.options.map(function (o) {
          return "<tr><td>" + esc(o.label) + (o.detail ? '<br><span class="choice-detail">' + esc(o.detail) + "</span>" : "") + '</td><td class="pts">' + esc(o.exclusive ? "—" : optTag(o)) + "</td></tr>"; }).join("") +
          (d.notTestable ? '<tr class="bd-nt"><td><i>' + esc(d.notTestable.label) + "</i>" + (d.notTestable.reasons ? '<br><span class="choice-detail">Allowed for: ' + esc(d.notTestable.reasons.join(", ")) + "</span>" : "") + '</td><td class="pts">' + esc(d.notTestable.code || "NT") + "</td></tr>" : "");
        else if (d.pointBands) rows = d.pointBands.map(function (bd) { return "<tr><td>" + (bd.min == null ? "≤ " + bd.max : bd.max == null ? "≥ " + bd.min : bd.min === bd.max ? bd.min : bd.min + "–" + bd.max) + (d.unit ? " " + esc(d.unit) : "") + '</td><td class="pts">' + bd.points + "</td></tr>"; }).join("");
        else rows = "<tr><td>Whole number " + d.min + "–" + d.max + (d.unit ? " " + esc(d.unit) : "") + '</td><td class="pts">value</td></tr>';
        var oneCol = d.options && !d.notTestable && d.options.every(function (o) { return optTag(o) === "" || optTag(o) == null; });
        if (oneCol) rows = rows.replace(/<td class="pts">[^<]*<\/td>/g, "");
        return (defs.length > 1 ? '<p class="guide-item">' + esc(d.label) + (d.required === false ? " (optional)" : "") + "</p>" : "") + (d.help ? '<p class="field-help">' + esc(d.help) + "</p>" : "") +
          '<div class="table-scroll"><table class="breakdown"><thead><tr><th scope="col">' + (d.type === "multi" ? "Select all that apply" : oneCol ? "Category" : "Option") + "</th>" + (oneCol ? "" : '<th scope="col" class="pts">' + (d.options || d.pointBands ? colHead(d) : "Value") + "</th>") + "</tr></thead><tbody>" + rows + "</tbody></table></div>";
      }).join("") + "</div>";
    }).join("") +
      (detailDefs.length ? '<p class="lede">Optional details for your note (not scored): ' + esc(detailDefs.map(function (d) { return d.label.toLowerCase(); }).join(", ")) + ".</p>" : "");
    var calculation = (steps.length ? '<ol class="g-steps">' + steps.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ol>" : "") +
      infoBox("Method", "<p>" + esc(score.itemType === "rule" ? "The result follows the rule's steps from the criteria entered." : cm.type === "select" ? (SELECT_TEXT[score.itemType] || METHOD_TEXT.select) : METHOD_TEXT[cm.type]) + (score.itemType === "rule" ? "" : " Range: " + esc(rangeLabel(score)) + ".") + (cm.formula ? " Components are reported individually alongside the result." : "") + "</p>" +
        (score.inputDefinitions.some(function (d) { return d.notTestable; }) ? "<p>" + esc(NT_TEXT[cm.notTestablePolicy || "block"]) + "</p>" : ""), "info") +
      '<h4 class="sub-h">' + esc(cm.type === "select" ? (COMP_HEAD[score.itemType] || "Scoring components") : "Scoring components") + "</h4>" + comps;

    /* 6 Interpretation: result type card + state cards */
    var interp = (pres ? UI.InsightSection({ section: { type: "interpretation", title: "Result type", question: "", items: [{ title: pres.typeLabel, text: pres.describes }] }, hideTitle: true }) : "") +
      '<h4 class="sub-h">Result states</h4><ul class="insight-list">' + score.resultStates.map(function (st) {
        return UI.StateCard({ tone: st.tone, range: st.range, label: st.label.replace(/\{[^}]+\}/g, "").trim() || UI.TONE_LABEL[st.tone], summary: st.summary, detail: st.detail }); }).join("") + "</ul>" +
      (score.outcomes ? '<h4 class="sub-h">' + esc(score.outcomes.title) + "</h4>" + outcomesHTML(score.outcomes, null) : "");

    /* 7 Clinical context */
    var context = (g.clinicalContext ? infoBox(null, "<p>" + esc(g.clinicalContext) + "</p>", "primary") : "") +
      '<h4 class="sub-h">What it helps describe</h4>' + cards("context") + '<h4 class="sub-h">Important considerations</h4>' + cards("consideration");

    /* 12 Related scores: own list with relation + clinical clusters */
    var relRow = function (id, relation, current) {
      var e = entry(id); if (!e) return "";
      var gl = links(id, "guide"), cl = e.status === "implemented" ? links(id, "calculate") : null;
      var badge = e.status === "implemented" ? "" : UI.StatusBadge({ tone: "neutral", label: "Placeholder", icon: false });
      return '<li class="score-card related-row' + (current ? " is-current" : "") + '" data-related="' + esc(id) + '"><a class="open" href="' + gl.href + '" data-nav><span class="row-icon" aria-hidden="true">' + UI.icon("guide") + '</span><span class="text"><span class="title">' + esc(e.abbreviation) + " " + badge + '</span><span class="sub">' + esc(relation || e.name) + "</span></span></a>" +
        (cl ? '<a class="alt-view" href="' + cl.href + '" data-nav aria-label="Open ' + esc(e.abbreviation) + ' calculator">' + UI.icon("calculate") + '<span aria-hidden="true">Calculate</span></a>' : "") + "</li>";
    };
    var own = score.relatedScores.map(function (r) { return relRow(r.id, r.relation); }).filter(Boolean);
    var groups = (ctx.clusters || []).filter(function (c) { return c.members.indexOf(score.id) >= 0; });
    var related = (own.length ? '<h4 class="sub-h">Directly related</h4><ul class="card-list">' + own.join("") + "</ul>" : "") +
      groups.map(function (c) {
        var shownIds = score.relatedScores.map(function (r) { return r.id; });
        var rest = c.members.filter(function (m) { return m !== score.id && shownIds.indexOf(m) < 0; });
        var members = rest.map(function (m) { return relRow(m, null); }).filter(Boolean);
        return '<div class="g-cluster" data-cluster="' + esc(c.id) + '"><h4 class="sub-h">' + UI.icon("compass") + " " + esc(c.title) + '</h4><p class="lede">' + esc(c.description) + "</p>" +
          (members.length ? '<ul class="card-list">' + members.join("") + "</ul>" : '<p class="lede">All other scores in this group are listed above.</p>') + "</div>";
      }).join("");

    var version = factTable([["Version", esc(score.version.label)], ["Details", esc(score.version.detail)], ["Specialties", esc(score.specialties.join(", "))], ["Content", "v" + esc(score.contentVersion)],
      ["Last reviewed", esc(score.lastReviewed)], ["Review status", esc(score.reviewStatus)], ["Licensing", score.licensing ? esc(score.licensing.status) + ". " + esc(score.licensing.note) : ""]]);
    var sources = '<ol class="sources">' + score.sources.map(function (src) {
      var href = src.doi ? "https://doi.org/" + src.doi : src.url; return "<li>" + esc(src.citation) + (href ? ' <a href="' + esc(href) + '" data-ext>' + esc(src.doi ? "doi:" + src.doi : "Source") + "</a>" : "") + "</li>"; }).join("") + "</ol>";

    var body = { overview: overview, purpose: infoBox(null, "<p>" + esc(score.purpose) + "</p>", "info"), population: "<p>" + esc(score.intendedPopulation) + "</p>", when: when,
      calculation: calculation, interpretation: interp, context: context, limitations: cards("limitation"), confounders: cards("confounder"),
      mistakes: '<ul class="insight-list">' + score.commonErrors.map(function (t) { return UI.InsightCard({ type: "warning", item: { text: t } }); }).join("") + "</ul>",
      boundaries: cards("boundary"), related: related || '<p class="lede">None listed.</p>', version: version, sources: sources };
    // v0.31: the 14 sections, in their usual order, as folding sections on one sheet; Overview starts open.
    var card = function (x) { var i = GUIDE.map(function (y) { return y[0]; }).indexOf(x); return UI.Acc(x, GUIDE[i][1], body[x], x === "overview", null, "g-" + x); };
    return '<div class="guide-body acc-page">' + UI.AccGroup(GUIDE.map(function (y) { return card(y[0]); }).join("")) + "</div>" +
      '<div class="section guide-nav bottom" data-block="guide-nav-bottom">' + UI.PrimaryButton({ label: "Calculate this score", icon: "calculate", href: calcHref, replace: true, block: true }) + "</div>";
  }
  guideHTML.SECTIONS = GUIDE;
  global.Calculator = { remount: remount, mount: mount, guideHTML: guideHTML };
})(window);
