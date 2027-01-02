/* =========================================================================
   Insula Neuro Score — UI component library
   Every screen is composed from these functions. Components never contain
   colour values; tone is expressed through semantic classes (tone-*).
   ========================================================================= */
(function (global) {
  "use strict";

  function esc(s) {
    return s == null ? "" : String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function attrs(o) {
    if (!o) return "";
    return Object.keys(o).filter(function (k) { return o[k] != null && o[k] !== false; })
      .map(function (k) { return o[k] === true ? " " + k : " " + k + '="' + esc(o[k]) + '"'; }).join("");
  }

  /* ---------------- Icons ---------------- */
  function svg(paths, cls) {
    return '<svg class="icon' + (cls ? " " + cls : "") + '" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">' + paths + "</svg>";
  }
  var P = {
    home: '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
    calculate: '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 7h8M8 12h2M14 12h2M8 16h2M14 16h2"/>',
    guide: '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5M9 7h6M9 11h6"/>',
    settings: '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-2.8 1.2V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-2.9-1.2l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0-1.2-2.9H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.2-2.9l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 2.9-1.2V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 2.9 1.2l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0 1.2 2.9H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
    search: '<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>',
    star: '<path d="M12 3l2.8 5.7 6.2.9-4.5 4.4 1.1 6.2L12 17.3 6.4 20.2l1.1-6.2L3 9.6l6.2-.9z"/>',
    pin: '<path d="M9 4h6l-1 6 4 3v2H6v-2l4-3z"/><path d="M12 15v6"/>',
    chevron: '<path d="M9 6l6 6-6 6"/>',
    back: '<path d="M15 6l-6 6 6 6"/>',
    close: '<path d="M6 6l12 12M18 6L6 18"/>',
    up: '<path d="M6 15l6-6 6 6"/>',
    down: '<path d="M6 9l6 6 6-6"/>',
    plus: '<path d="M12 5v14M5 12h14"/>',
    minus: '<path d="M5 12h14"/>',
    print: '<path d="M7 9V3h10v6"/><path d="M7 17H5a2 2 0 0 1-2-2v-4a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2h-2"/><path d="M7 14h10v7H7z"/>',
    pill: '<rect x="3.5" y="8.5" width="17" height="7" rx="3.5" transform="rotate(-45 12 12)"/><path d="M9.5 9.5l5 5"/>',
    notes: '<path d="M8 4h8v3H8z"/><path d="M7 5.5H5V21h14V5.5h-2"/><path d="M8 11h8M8 15h8M8 19h4"/>',
    grid: '<rect x="4" y="4" width="7" height="7" rx="1.5"/><rect x="13" y="4" width="7" height="7" rx="1.5"/><rect x="4" y="13" width="7" height="7" rx="1.5"/><rect x="13" y="13" width="7" height="7" rx="1.5"/>',
    eye: '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    check: '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    calendar: '<rect x="4" y="5.5" width="16" height="15" rx="2.5"/><path d="M4 10.5h16M8.5 3v4M15.5 3v4"/>',
    clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    info: '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.6v.2"/>',
    warning: '<path d="M12 3.5l9.5 16.5h-19z"/><path d="M12 10v4.5M12 17.3v.2"/>',
    error: '<circle cx="12" cy="12" r="9"/><path d="M9 9l6 6M15 9l-6 6"/>',
    inbox: '<path d="M3 13l3-8h12l3 8v6H3z"/><path d="M3 13h5l1 2h6l1-2h5"/>',
    reset: '<path d="M4 12a8 8 0 1 0 2.3-5.7"/><path d="M4 4v4h4"/>',
    consent: '<path d="M9 3h6v3H9z"/><path d="M8 4.5H6a1 1 0 0 0-1 1V20a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V5.5a1 1 0 0 0-1-1h-2"/><path d="M9 13.5l2 2 4-4.5"/>',
    list: '<path d="M9 6h11M9 12h11M9 18h11"/><circle cx="4.5" cy="6" r="1"/><circle cx="4.5" cy="12" r="1"/><circle cx="4.5" cy="18" r="1"/>',
    compass: '<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
    bulb: '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.4 1 1.1 1 1.8V16h5v-.3c0-.7.4-1.4 1-1.8A6 6 0 0 0 12 3z"/>',
    filter: '<path d="M3 5h18l-7 8v5l-4 2v-7z"/>',
    boundary: '<circle cx="12" cy="12" r="9"/><path d="M8 12h8"/>',
    target: '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
    copy: '<rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h8"/>',
    share: '<circle cx="18" cy="5" r="2.5"/><circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="19" r="2.5"/><path d="M8.2 10.8l7.6-4.4M8.2 13.2l7.6 4.4"/>',
    /* category glyphs */
    consciousness: '<circle cx="12" cy="12" r="3"/><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/>',
    stroke: '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
    ich: '<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/>',
    sah: '<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/><path d="M9 14h6"/>',
    tbi: '<path d="M12 3a8 8 0 0 0-8 8v3l-1 3h3v3h5l1-2"/><path d="M14 9l-2 3h3l-2 3"/>',
    spine: '<rect x="9" y="2" width="6" height="4" rx="1"/><rect x="9" y="8" width="6" height="4" rx="1"/><rect x="9" y="14" width="6" height="4" rx="1"/><path d="M12 18v4"/>',
    oncology: '<circle cx="12" cy="12" r="4"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4M5 5l3 3M16 16l3 3M5 19l3-3M16 8l3-3"/>',
    functional: '<circle cx="12" cy="5" r="2"/><path d="M12 7v6l-3 8M12 13l3 8M7 10h10"/>',
    icu: '<path d="M3 12h4l2-5 4 10 2-5h6"/>',
    anaes: '<path d="M18 2l4 4M20 4l-3.5 3.5"/><path d="M14 5l5 5-8.5 8.5H5.500V13.500z"/><path d="M5.500 18.500L2.500 21.500M10 9l2.500 2.500M7.500 11.500l2.500 2.500"/>',
    skull: '<path d="M12 3a8 8 0 0 0-8 8c0 3 1.500 4.500 3 5.500V20h10v-3.500c1.500-1 3-2.500 3-5.500a8 8 0 0 0-8-8z"/><circle cx="9" cy="11.500" r="1.600"/><circle cx="15" cy="11.500" r="1.600"/><path d="M10.500 20v-2.500M13.500 20v-2.500"/>',
    child: '<circle cx="12" cy="12" r="9"/><path d="M9 14.500s1 1.500 3 1.500 3-1.500 3-1.500"/><path d="M9 10v.5M15 10v.5"/><path d="M12 3c1.500 1 1.500 3 0 3.500"/>',
    nerve: '<circle cx="6" cy="6" r="2.500"/><path d="M7.800 7.800L16 16"/><path d="M16 16l4.500-1.500M16 16l-1.500 4.500M16 16l4 4M6 3.500V1.500M3.500 6h-2"/>',
    infection: '<circle cx="12" cy="12" r="5"/><path d="M12 7V3M12 21v-4M7 12H3M21 12h-4M8.500 8.500L5.700 5.700M18.300 18.300l-2.800-2.800M15.500 8.500l2.800-2.800M5.700 18.300l2.800-2.800"/>',
    flask: '<path d="M9 3h6M10 3v6L4.500 18.500A1.700 1.700 0 0 0 6 21h12a1.700 1.700 0 0 0 1.500-2.500L14 9V3"/><path d="M7.500 15h9"/>',
    seizure: '<path d="M2 12h3l1.500-4 2.500 9 2.500-13 2.500 13 2-7 1.500 2H22"/>',
    neurology: '<circle cx="12" cy="8" r="3"/><path d="M12 11v4M12 15l-4.5 5M12 15l4.5 5M9.5 6.5L6 4M14.5 6.5L18 4M9 9.5L5 11M15 9.5l4 1.5"/>',
    exam: '<path d="M14.5 3.5l6 6-2.5 2.5-6-6z"/><path d="M13.25 7.25L4 16.5 7.5 20l9.25-9.25"/>',
    library: '<path d="M4 4.5h4v15H4zM8 4.5h4v15H8z"/><path d="m13.2 5.6 3.8-1 3.8 14.4-3.8 1z"/><path d="M4 8h8"/>',
    drip: '<path d="M8 3h8v8a4 4 0 0 1-8 0z"/><path d="M8 7.5h8"/><path d="M12 15v2.5"/><path d="M12 17.5c0 2 4 1 4 3.5"/><path d="M10 3V1.8h4V3"/>',
    doc: '<path d="M6 3h8.5L19 7.5V20a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1z"/><path d="M14 3v5h5"/><path d="M8.5 12h7M8.5 15.5h7"/>',
    history: '<path d="M4 12a8 8 0 1 1 2.4 5.7"/><path d="M4 6v4h4"/><path d="M12 8v4.2l3 1.8"/>',
    viva: '<path d="M4 5.5A1.5 1.5 0 0 1 5.5 4h13A1.5 1.5 0 0 1 20 5.5v9a1.5 1.5 0 0 1-1.5 1.5H10l-4.5 4v-4h0A1.5 1.5 0 0 1 4 14.5z"/><path d="M10 8.2a2 2 0 1 1 2.6 1.9c-.4.2-.6.5-.6.9v.4"/><path d="M12 13.4v.1"/>'
  };
  var STATE_ICON = {
    favorable: '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.7 2.7L16 9.8"/>',
    normal: '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.7 2.7L16 9.8"/>',
    success: '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.7 2.7L16 9.8"/>',
    low: '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.7 2.7L16 9.8"/>',
    mild: '<circle cx="12" cy="12" r="9"/><path d="M8 12h8"/>',
    warning: P.warning,
    moderate: P.warning,
    high: '<path d="M8.2 2.8h7.6l5.4 5.4v7.6l-5.4 5.4H8.2l-5.4-5.4V8.2z"/><path d="M12 7.5v6M12 16.5v.2"/>',
    concern: '<path d="M8.2 2.8h7.6l5.4 5.4v7.6l-5.4 5.4H8.2l-5.4-5.4V8.2z"/><path d="M12 7.5v6M12 16.5v.2"/>',
    critical: '<path d="M8.2 2.8h7.6l5.4 5.4v7.6l-5.4 5.4H8.2l-5.4-5.4V8.2z" fill="currentColor"/><path d="M12 7.5v6M12 16.5v.2" stroke="var(--color-surface)" stroke-width="2.4"/>',
    error: P.error,
    info: P.info,
    informational: P.info,
    "not-interpretable": '<circle cx="12" cy="12" r="9"/><path d="M5.6 18.4L18.4 5.6"/>',
    incomplete: '<circle cx="12" cy="12" r="9" stroke-dasharray="3 3"/><path d="M8.5 12h.1M12 12h.1M15.5 12h.1"/>',
    neutral: '<circle cx="12" cy="12" r="9" stroke-dasharray="3 3"/>',
    primary: P.info
  };
  function icon(name, cls) { return svg(P[name] || STATE_ICON[name] || P.info, cls); }
  function stateIcon(tone) { return svg(STATE_ICON[tone] || STATE_ICON.info); }

  var TONE_LABEL = { favorable: "Favorable", normal: "Favorable", low: "Low concern", mild: "Mild", moderate: "Moderate", high: "High concern",
    critical: "Very high concern", info: "Informational", informational: "Informational", "not-interpretable": "Not interpretable", incomplete: "Incomplete", success: "Success", warning: "Warning",
    concern: "High concern", error: "Error", neutral: "Neutral", primary: "Primary" };

  /* ---------------- Components ---------------- */

  /** AppBar({title, back, brand, actions: [html]}) */
  function AppBar(o) {
    return '<header class="appbar' + (o.back ? " has-back" : "") + '">' +
      (o.back ? IconButton({ icon: "back", label: "Back", act: "back" }) : "") +
      '<h1 class="appbar-title">' + (o.brand ? '<img class="appbar-mark" src="img/mark.png" alt="">' : "") + "<span>" + esc(o.title) + "</span></h1>" +
      (o.actions || []).join("") + "</header>";
  }

  /** IconButton({icon, label, act, href, pressed, data}) — 48dp target, always labelled */
  function IconButton(o) {
    var a = { "class": "icon-button", "aria-label": o.label, "data-act": o.act, "aria-pressed": o.pressed == null ? null : String(!!o.pressed), disabled: o.disabled };
    if (o.data) Object.keys(o.data).forEach(function (k) { a["data-" + k] = o.data[k]; });
    if (o.href) { a.href = o.href; a["data-nav"] = true; delete a.disabled; return "<a" + attrs(a) + ">" + icon(o.icon) + "</a>"; }
    a.type = "button";
    return "<button" + attrs(a) + ">" + icon(o.icon) + "</button>";
  }

  /** BottomNavigation({active, items:[{id,label,icon,href}]}) — rail on wide/landscape via CSS */
  function BottomNavigation(o) {
    return '<nav class="bottomnav" aria-label="Main">' + o.items.map(function (it) {
      return '<a href="' + esc(it.href) + '" data-nav data-tab="' + esc(it.id) + '"' + (o.active === it.id ? ' aria-current="page"' : "") + '>' +
        '<span class="indicator">' + icon(it.icon) + '</span><span class="nav-label">' + esc(it.label) + "</span></a>";
    }).join("") + "</nav>";
  }

  /** SearchBar({id, placeholder, value, label}) */
  function SearchBar(o) {
    return '<div class="searchbar" role="search">' + icon("search", "search-icon") +
      '<label class="vh" for="' + esc(o.id) + '">' + esc(o.label || "Search") + "</label>" +
      '<input id="' + esc(o.id) + '" type="search" enterkeyhint="search" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="' + esc(o.placeholder) + '" value="' + esc(o.value || "") + '">' +
      '<span class="clear"' + (o.value ? "" : " hidden") + ">" + IconButton({ icon: "close", label: "Clear search", act: "clear-search", data: { for: o.id } }) + "</span></div>";
  }

  /** StatusBadge({tone, label, icon}) — icon + text, never colour alone */
  function StatusBadge(o) {
    return '<span class="status-badge tone-' + esc(o.tone) + '">' + (o.icon === false ? "" : stateIcon(o.tone)) + esc(o.label || TONE_LABEL[o.tone]) + "</span>";
  }

  /** ScoreCard({score, href, sub, badge, favorite, trailing}) — list row (render inside CardList) */
  function ScoreCard(o) {
    var s = o.score;
    var noun = o.favKey === "favoriteGuides" ? "favourite guides" : "favourite scores";
    var fav = o.favorite == null ? "" : IconButton({ icon: "star", label: (o.favorite ? "Remove " : "Add ") + s.abbreviation + (o.favorite ? " from " : " to ") + noun, act: "toggle-favorite", pressed: o.favorite, data: { id: s.id, key: o.favKey || "favorites" } });
    return '<li class="score-card"><a class="open" href="' + esc(o.href) + '" data-nav><span class="text"><span class="title">' + esc(s.abbreviation) +
      (o.badge ? " " + o.badge : "") + '</span><span class="sub">' + esc(o.sub != null ? o.sub : s.name) + "</span></span>" + icon("chevron", "chev") + "</a>" + fav + (o.trailing || "") + "</li>";
  }
  function CardList(items, label) { return '<ul class="card-list"' + (label ? ' aria-label="' + esc(label) + '"' : "") + ">" + items.join("") + "</ul>"; }

  /** CategoryCard({category, href, count}) */
  function CategoryCard(o) {
    var c = o.category;   // clearer glyphs for groups whose content still names a shared one
    var glyph = { anaesthesia: "anaes", skullbase: "skull", paediatric: "child", peripheral: "nerve" }[c.id] || c.glyph;
    return '<a class="category-card" href="' + esc(o.href) + '" data-nav><span class="glyph">' + icon(glyph) + '</span><span class="text"><span class="name">' + esc(c.name) +
      '</span><span class="count">' + o.count + " " + (o.noun || "item") + (o.count === 1 ? "" : "s") + (c.description ? " · " + esc(c.description) : "") + "</span></span>" + icon("chevron", "chev") + "</a>";
  }

  /** ScaleMeter({min, max, value, bands:[{min,max,tone,label}], label}) — position on a score's own scale.
      Bars and range labels share one grid, so each label sits centred under its own segment;
      the marker sits inside the active segment, so it stays aligned at any width or text size. */
  function ScaleMeter(o) {
    var active = null;
    var rng = function (b) { return b.min === b.max ? String(b.min) : b.min + "–" + b.max; };
    var floor = (100 / (o.bands.length * 2)).toFixed(3) + "%";   // every band keeps at least half an equal share, so narrow bands stay readable
    var cols = o.bands.map(function (b) { return "minmax(" + floor + "," + (b.max - b.min + 1) + "fr)"; }).join(" ");
    var segs = o.bands.map(function (b) {
      var on = o.value != null && o.value >= b.min && o.value <= b.max; if (on) active = b;
      var mk = on ? '<span class="meter-marker" style="left:' + ((o.value - b.min + 0.5) / (b.max - b.min + 1) * 100).toFixed(3) + '%"></span>' : "";
      return '<span class="meter-seg tone-' + esc(b.tone) + (on ? " is-on" : "") + '">' + mk + '<i></i><span class="meter-lbl">' + esc(rng(b)) + "</span></span>";
    }).join("");
    var desc = o.value == null ? o.label + ": not yet calculated" : o.label + " " + o.value + " on a scale of " + o.min + " to " + o.max + (active ? ", band " + active.label + " (" + rng(active) + ")" : "");
    return '<div class="meter" role="img" aria-label="' + esc(desc) + '"><div class="meter-track" aria-hidden="true" style="grid-template-columns:' + cols + '">' + segs + "</div></div>";
  }

  /* ---------------- Insight cards ---------------- */
  var INSIGHT_TYPES = {
    interpretation: { icon: "target", tone: "primary", label: "Interpretation" },
    context: { icon: "compass", tone: "primary", label: "Clinical context" },
    consideration: { icon: "bulb", tone: "info", label: "Consideration" },
    limitation: { icon: "warning", tone: "warning", label: "Limitation" },
    confounder: { icon: "filter", tone: "neutral", label: "Confounder" },
    boundary: { icon: "boundary", tone: "neutral", label: "Does not tell you" },
    warning: { icon: "warning", tone: "warning", label: "Warning" }
  };
  /** InsightCard({type, item:{text, factor, effect, importance, contextual, conditional, title}}) — icon + type label + text; colour is never the only signal. */
  function InsightCard(o) {
    var t = INSIGHT_TYPES[o.type] || INSIGHT_TYPES.consideration, it = o.item, major = it.importance === "major";
    var tone = major && (o.type === "limitation" || o.type === "confounder" || o.type === "boundary") ? "warning" : t.tone;
    var tags = (major ? '<span class="ins-tag tag-major">' + icon("warning") + "Important</span>" : "") +
      (it.contextual ? '<span class="ins-tag tag-ctx">' + icon("target") + "Applies to this result</span>" : "") +
      (it.conditional ? '<span class="ins-tag">When applicable</span>' : "");
    var body = it.factor ? '<p class="ins-text"><b>' + esc(it.factor) + "</b>" + (it.effect ? " — " + esc(it.effect) : "") + "</p>" : '<p class="ins-text">' + esc(it.text) + "</p>";
    return '<li class="insight-card tone-' + tone + (major ? " is-major" : "") + (it.contextual ? " is-contextual" : "") + '" data-type="' + esc(o.type) + '">' +
      '<span class="ins-icon" aria-hidden="true">' + icon(t.icon) + '</span><div class="ins-body"><span class="ins-type' + (o.quietType ? " vh" : "") + '">' + esc(t.label) + "</span>" +
      (it.title ? '<b class="ins-title">' + esc(it.title) + "</b>" : "") + body + (tags ? '<div class="ins-tags">' + tags + "</div>" : "") + "</div></li>";
  }
  /* ---------------- Collapsible sections ----------------
     Heading = a full-width button with a chevron; body animates open/closed (grid-rows), reduced motion snaps.
     Open/closed choices are remembered per key for the session, so re-rendering a result keeps them. */
  var collapseState = {}, lazyBodies = {};
  /* o.lazy: a function that builds the body; a closed section is left empty until it is first opened (smaller pages). */
  function Collapsible(o) {
    var open = o.key && collapseState.hasOwnProperty(o.key) ? collapseState[o.key] : o.open !== false;
    var id = "cl-" + (o.key || Math.random().toString(36).slice(2)).replace(/[^a-z0-9-]/gi, "-");
    if (o.lazy) { if (open) { o.body = o.lazy(); delete lazyBodies[id]; } else { o.body = ""; lazyBodies[id] = o.lazy; } }
    return '<section class="collapsible' + (open ? " is-open" : "") + (o.cls ? " " + o.cls : "") + '"' + (o.attrs || "") + ">" +
      '<h3 class="result-h cl-h"><button type="button" class="cl-btn" data-collapse="' + esc(o.key || "") + '" aria-expanded="' + open + '" aria-controls="' + id + '">' +
      (o.icon ? '<span class="cl-icon" aria-hidden="true">' + icon(o.icon) + "</span>" : "") +
      '<span class="cl-title">' + esc(o.title) + (o.sub ? ' <span class="ins-q">' + esc(o.sub) + "</span>" : "") + "</span>" +
      (o.count != null ? '<span class="cl-count" aria-label="' + o.count + " item" + (o.count === 1 ? "" : "s") + '">' + o.count + "</span>" : "") +
      (o.flag ? '<span class="cl-flag">' + icon("warning") + esc(o.flag) + "</span>" : "") +
      icon("chevron", "cl-chev") + "</button></h3>" +
      '<div class="cl-body" id="' + id + '"><div class="cl-inner"><div class="cl-pad">' + o.body + "</div></div></div></section>";
  }
  function toggleCollapsible(btn) {
    var sec = btn.closest(".collapsible"), open = !sec.classList.contains("is-open");
    if (open) { var bid = btn.getAttribute("aria-controls"), fn = lazyBodies[bid], pad = fn && sec.querySelector(":scope > .cl-body > .cl-inner > .cl-pad");
      if (pad) { pad.innerHTML = fn(); delete lazyBodies[bid]; } }
    sec.classList.toggle("is-open", open); btn.setAttribute("aria-expanded", String(open));
    if (btn.dataset.collapse) collapseState[btn.dataset.collapse] = open;
  }
  if (typeof document !== "undefined") document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-collapse]"); if (b) { e.preventDefault(); toggleCollapsible(b); }
  });

  /** InsightSection({section:{type,title,question,items}, collapsible, hideTitle, showQuestion}).
      Collapsible sections open by default when they hold an important or result-specific item. */
  function InsightSection(o) {
    var sec = o.section; if (!sec.items.length) return "";
    var pri = sec.items.filter(function (i) { return i.contextual || i.importance === "major"; });
    var card = function (i) { return InsightCard({ type: sec.type, item: i, quietType: o.collapsible }); };
    var list = '<ul class="insight-list">' + pri.concat(sec.items.filter(function (i) { return pri.indexOf(i) < 0; })).map(card).join("") + "</ul>";
    if (o.collapsible) {
      var open = o.open != null ? o.open : (pri.length > 0 || sec.type === "interpretation" || sec.type === "context");
      return Collapsible({ key: "ins-" + sec.type, title: sec.title, count: sec.items.length, open: open, icon: (INSIGHT_TYPES[sec.type] || {}).icon,
        flag: pri.some(function (i) { return i.importance === "major"; }) && sec.type !== "interpretation" ? "Important" : "",
        cls: "insight-section tone-" + ((INSIGHT_TYPES[sec.type] || {}).tone || "neutral"), attrs: ' data-section="' + esc(sec.type) + '" aria-label="' + esc(sec.title) + '"', body: list });
    }
    return '<section class="insight-section" data-section="' + esc(sec.type) + '" aria-label="' + esc(sec.title) + '">' + (o.hideTitle ? "" : '<h3 class="result-h">' + esc(sec.title) +
      (o.showQuestion ? ' <span class="ins-q">' + esc(sec.question) + "</span>" : "") + "</h3>") + list + "</section>";
  }
  /** StateCard — one result state as used in guides (icon + label + range + explanation). */
  function StateCard(st) {
    return '<li class="state-card tone-' + esc(st.tone) + '"><span class="ins-icon" aria-hidden="true">' + stateIcon(st.tone) + '</span><div class="ins-body">' +
      '<span class="ins-type">' + esc(TONE_LABEL[st.tone] || st.tone) + (st.range ? " · " + esc(st.range) : "") + '</span><b class="ins-title">' + esc(st.label) + "</b>" +
      '<p class="ins-text">' + esc(st.summary) + "</p>" + (st.detail ? '<p class="ins-text ins-detail">' + esc(st.detail) + "</p>" : "") + "</div></li>";
  }

  /** ResultCard({tone, value, meta, summary, detail, label, typeLabel, formula, meter}) */
  function ResultCard(o) {
    var isText = /[A-Za-z]/.test(String(o.value)) && String(o.value).length > 5;
    return '<section class="result-card tone-' + esc(o.tone) + '" aria-live="polite" aria-label="Result">' +
      (o.typeLabel ? '<div class="result-type">' + esc(o.typeLabel) + "</div>" : "") +
      '<div class="state">' + stateIcon(o.tone) + "<span>" + esc(o.label || TONE_LABEL[o.tone]) + "</span></div>" +
      (o.formula ? '<div class="formula">' + esc(o.formula) + (o.formulaJoin ? ' <span class="eq">' + esc(o.formulaJoin) + "</span>" : "") + "</div>" : "") +
      '<div class="value' + (isText ? " text" : "") + '">' + esc(o.value) + "</div>" + (o.meta ? '<div class="meta">' + esc(o.meta) + "</div>" : "") + (o.meter || "") +
      (o.summary ? '<p class="summary">' + esc(o.summary) + "</p>" : "") + (o.detail ? '<p class="detail">' + esc(o.detail) + "</p>" : "") + "</section>";
  }

  /** SectionCard({id, number, title, body(html)}) */
  function SectionCard(o) {
    return '<section class="section-card"' + (o.id ? ' id="' + esc(o.id) + '"' : "") + "><h3>" + (o.number != null ? '<span class="num">' + o.number + "</span>" : "") + esc(o.title) + "</h3>" + (o.body || "") + "</section>";
  }

  /** PrimaryButton / SecondaryButton({label, icon, href, act, block, disabled, data}) */
  function Button(kind, o) {
    var a = { "class": "btn btn-" + kind + (o.block ? " btn-block" : ""), "data-act": o.act };
    if (o.data) Object.keys(o.data).forEach(function (k) { a["data-" + k] = o.data[k]; });
    var inner = (o.icon ? icon(o.icon) : "") + "<span>" + esc(o.label) + "</span>";
    if (o.href) { a.href = o.href; a["data-nav"] = !o.replace; a["data-replace"] = o.replace; if (o.disabled) a["aria-disabled"] = "true"; return "<a" + attrs(a) + ">" + inner + "</a>"; }
    a.type = "button"; a.disabled = o.disabled;
    return "<button" + attrs(a) + ">" + inner + "</button>";
  }
  function PrimaryButton(o) { return Button("primary", o); }
  function SecondaryButton(o) { return Button("secondary", o); }

  /** Toggle({id, label, description, checked, act, data}) — switch with full-row label */
  function Toggle(o) {
    var a = { type: "checkbox", id: o.id, role: "switch", "data-act": o.act, checked: !!o.checked, "aria-describedby": o.description ? o.id + "-d" : null };
    if (o.data) Object.keys(o.data).forEach(function (k) { a["data-" + k] = o.data[k]; });
    return '<div class="toggle-row"><label class="text" for="' + esc(o.id) + '"><span class="label">' + esc(o.label) + "</span>" +
      (o.description ? '<span class="desc" id="' + esc(o.id) + '-d">' + esc(o.description) + "</span>" : "") + "</label>" +
      '<span class="toggle"><input' + attrs(a) + '><span class="track"></span></span></div>';
  }

  /** Segmented({label, options:[{value,label,icon}], value, act, key}) */
  function Segmented(o) {
    return '<div class="segmented" role="group" aria-label="' + esc(o.label) + '">' + o.options.map(function (op) {
      return '<button type="button" data-act="' + esc(o.act) + '" data-key="' + esc(o.key || "") + '" data-value="' + esc(op.value) + '" aria-pressed="' + (o.value === op.value) + '">' + (op.icon ? icon(op.icon) : "") + esc(op.label) + "</button>";
    }).join("") + "</div>";
  }

  /** EmptyState({icon, title, message, action(html), compact}) */
  function EmptyState(o) {
    return '<div class="empty-state' + (o.compact ? " compact" : "") + '"><span class="glyph">' + icon(o.icon || "inbox") + "</span><div>" +
      "<h3>" + esc(o.title) + "</h3>" + (o.message ? "<p>" + esc(o.message) + "</p>" : "") + (o.action || "") + "</div></div>";
  }

  /** InfoBanner / WarningBanner({title, message}) */
  function Banner(tone, iconName, o) {
    return '<div class="banner tone-' + tone + '" role="' + (tone === "warning" ? "note" : "note") + '">' + icon(iconName) + '<div class="text">' +
      (o.title ? "<b>" + esc(o.title) + "</b>" : "") + esc(o.message || "") + "</div></div>";
  }
  function InfoBanner(o) { return Banner("info", "info", o); }
  function WarningBanner(o) { return Banner("warning", "warning", o); }

  /** AlertChip({label, title, tone, items:[{label, text}], icon}) — a small, quiet indicator. Tapping it opens the full
      alert text in a dialog, so warnings are available without being shouted on every screen. */
  function AlertChip(o) {
    var payload = JSON.stringify({ title: o.title || o.label, tone: o.tone || "warning", items: o.items });
    return '<button type="button" class="alert-chip tone-' + esc(o.tone || "warning") + '" data-alert="' + esc(payload) + '" aria-haspopup="dialog">' +
      icon(o.icon || (o.tone === "info" ? "info" : "warning")) + "<span>" + esc(o.label) + "</span></button>";
  }
  /** Notice({tone, title, message}) — a one-line note that opens its detail on tap (calculator notices etc.) */
  function Notice(o) { return AlertChip({ label: o.title, title: o.title, tone: o.tone === "warning" ? "warning" : "info", items: [{ text: o.message }] }); }
  function alertDialog() {
    var d = document.getElementById("alert-dialog");
    if (d) return d;
    d = document.createElement("dialog"); d.id = "alert-dialog"; d.className = "alert-dialog";
    d.setAttribute("aria-labelledby", "alert-dialog-h");
    d.addEventListener("click", function (ev) {
      if (ev.target === d || (ev.target.closest && ev.target.closest("[data-alert-close]"))) closeAlert();
    });
    document.body.appendChild(d); return d;
  }
  function openAlert(btn) {
    var o; try { o = JSON.parse(btn.getAttribute("data-alert")); } catch (e) { return; }
    var d = alertDialog();
    d.className = "alert-dialog tone-" + (o.tone || "warning");
    d.innerHTML = '<div class="alert-dialog-in"><div class="alert-dialog-h">' + icon(o.tone === "info" ? "info" : "warning") + '<h2 id="alert-dialog-h">' + esc(o.title) + "</h2>" +
      '<button type="button" class="icon-btn" data-alert-close aria-label="Close">' + icon("close") + "</button></div>" +
      '<div class="alert-dialog-body">' + (o.items || []).map(function (it) {
        return '<div class="alert-item">' + (it.label ? "<b>" + esc(it.label) + "</b>" : "") + "<p>" + esc(it.text) + "</p></div>";
      }).join("") + "</div></div>";
    lastAlertBtn = btn;
    if (d.showModal) { try { d.showModal(); } catch (e) { d.setAttribute("open", ""); } } else d.setAttribute("open", "");
    var c = d.querySelector("[data-alert-close]"); if (c) c.focus();
  }
  var lastAlertBtn = null;
  function closeAlert() {
    var d = document.getElementById("alert-dialog");
    if (!d || !d.hasAttribute("open")) return false;
    if (d.close) d.close(); else d.removeAttribute("open");
    if (lastAlertBtn && document.contains(lastAlertBtn)) lastAlertBtn.focus();
    return true;
  }
  document.addEventListener("click", function (ev) {
    var b = ev.target.closest && ev.target.closest("[data-alert]");
    if (b) { ev.preventDefault(); openAlert(b); }
  });

  /** ErrorState({title, message, action(html)}) */
  function ErrorState(o) {
    return '<div class="error-state" role="alert"><span class="glyph">' + icon("error") + "</span><h3>" + esc(o.title) + "</h3>" +
      (o.message ? "<p>" + esc(o.message) + "</p>" : "") + (o.action || "") + "</div>";
  }

  /** LoadingState({message, rows}) */
  function LoadingState(o) {
    o = o || {};
    var rows = ""; for (var i = 0; i < (o.rows || 0); i++) rows += "<i></i>";
    return '<div class="loading-state" role="status" aria-live="polite"><div class="spinner" aria-hidden="true"></div>' + esc(o.message || "Loading…") +
      (rows ? '<div class="skeleton" aria-hidden="true">' + rows + "</div>" : "") + "</div>";
  }

  /** Section({title, action(html), body(html), id}) — titled page section */
  function Section(o) {
    return '<section class="section"' + (o.id ? ' id="' + esc(o.id) + '"' : "") + ' aria-labelledby="' + esc(o.id || o.title) + '-h"><div class="section-head"><h2 class="section-title" id="' + esc(o.id || o.title) + '-h">' + esc(o.title) + "</h2>" + (o.action || "") + "</div>" + o.body + "</section>";
  }

  /* ---------------- Page head and tabs (v0.28 calm design) ----------------
     A page shows one part at a time: a plain head (kicker, title, subtitle, a quiet meta line) with underline tabs,
     and one panel per tab. Hidden panels stay in the page, so search, jump links and the browser's find still work.
     The chosen tab is remembered per page for this session only (in memory). */
  var tabMemo = {};
  function tabKey(k) { return String(k).replace(/[^a-z0-9-]/gi, "-"); }
  function mk(key) { return (typeof location !== "undefined" ? location.hash : "") + "|" + key; }
  function tabActive(key, items) { var a = tabMemo[mk(key)]; return items.some(function (i) { return i.id === a; }) ? a : items[0].id; }
  /** TabBar({key, label, items:[{id, label, href}]}) — buttons switch panels; items with href are page links (Calculate | Guide). */
  function TabBar(t) {
    var act = t.active || tabActive(t.key, t.items);
    return '<div class="ptabs" role="tablist" aria-label="' + esc(t.label || "Sections") + '" data-ptabs="' + esc(t.key) + '">' + t.items.map(function (it) {
      var on = it.id === act;
      if (it.href) return '<a class="ptab" role="tab" href="' + esc(it.href) + '" data-replace aria-selected="' + on + '"' + (on ? ' aria-current="page"' : "") + ">" + esc(it.label) + "</a>";
      return '<button type="button" class="ptab" role="tab" id="ptab-' + tabKey(t.key) + "-" + esc(it.id) + '" aria-controls="ppanel-' + tabKey(t.key) + "-" + esc(it.id) +
        '" aria-selected="' + on + '" tabindex="' + (on ? 0 : -1) + '" data-ptab="' + esc(it.id) + '">' + esc(it.label) + (it.count != null ? ' <span class="ptab-n">' + esc(it.count) + "</span>" : "") + "</button>";
    }).join("") + "</div>";
  }
  /** TabPanels({key, items:[{id, body}]}) — the panel bodies, one shown. */
  function TabPanels(t) {
    var act = tabActive(t.key, t.items);
    return t.items.map(function (it) {
      return '<section class="ppanel" role="tabpanel" id="ppanel-' + tabKey(t.key) + "-" + esc(it.id) + '" aria-labelledby="ptab-' + tabKey(t.key) + "-" + esc(it.id) +
        '" data-ppanel="' + esc(it.id) + '" data-ptabs-for="' + esc(t.key) + '" tabindex="-1"' + (it.id === act ? "" : " hidden") + ">" + it.body + "</section>";
    }).join("");
  }
  /** PageHead({kicker, title, titleCls, sub, meta(html), extra(html), tabs:{key,label,items}, cls}) */
  function PageHead(o) {
    return '<header class="phead' + (o.tabs ? " has-tabs" : "") + (o.cls ? " " + o.cls : "") + '">' + (o.kicker ? '<p class="phead-k">' + esc(o.kicker) + "</p>" : "") +
      '<h2 class="phead-t' + (o.titleCls ? " " + o.titleCls : "") + '">' + esc(o.title) + "</h2>" + (o.sub ? '<p class="phead-s">' + esc(o.sub) + "</p>" : "") +
      (o.meta ? '<div class="phead-m">' + o.meta + "</div>" : "") + (o.extra || "") + (o.tabs ? TabBar(o.tabs) : "") + "</header>";
  }
  /** A page opened afresh starts on its first tab; going back keeps the tab that was open. */
  function forgetTabs(hash) { Object.keys(tabMemo).forEach(function (k) { if (k.indexOf(hash + "|") === 0) delete tabMemo[k]; }); }
  function showTab(key, id, focus, noScroll) {
    var bar = document.querySelector('[data-ptabs="' + key + '"]'); if (!bar) return false;
    var btn = bar.querySelector('[data-ptab="' + id + '"]'); if (!btn) return false;
    tabMemo[mk(key)] = id;
    bar.querySelectorAll("[data-ptab]").forEach(function (b) { var on = b === btn; b.setAttribute("aria-selected", String(on)); b.tabIndex = on ? 0 : -1; });
    document.querySelectorAll('[data-ptabs-for="' + key + '"]').forEach(function (p) { p.hidden = p.getAttribute("data-ppanel") !== id; });
    if (focus) btn.focus({ preventScroll: true });
    // keep the tabs in view: if the page was scrolled past them, bring them up under the app bar
    var app = document.querySelector(".appbar"), top = app ? app.getBoundingClientRect().bottom : 0, r = bar.getBoundingClientRect();
    if (!noScroll && r.top < top) window.scrollBy(0, r.top - top - 4);
    return true;
  }
  /** Re-apply the remembered tab after a panel set was put back from a cache. */
  function syncTabs(key) {
    var bar = document.querySelector('[data-ptabs="' + key + '"]'); if (!bar) return;
    var ids = [].map.call(bar.querySelectorAll("[data-ptab]"), function (b) { return { id: b.getAttribute("data-ptab") }; });
    if (ids.length) showTab(key, tabActive(key, ids), false, true);
  }
  /** If el sits in a hidden tab panel, show that tab first (jump links, search hits, tests). */
  function reveal(el) {
    for (var d = el && el.closest && el.closest("details"); d; d = d.parentElement && d.parentElement.closest("details")) d.open = true;
    var p = el && el.closest && el.closest("[data-ptabs-for]");
    if (p && p.hidden) showTab(p.getAttribute("data-ptabs-for"), p.getAttribute("data-ppanel"));
    return el;
  }
  if (typeof document !== "undefined") {
    // remember which folding sections are open, per page, so Back and a redraw keep them (the toggle event does not bubble)
    document.addEventListener("toggle", function (e) {
      var d = e.target; if (d && d.classList && d.classList.contains("acc") && d.id) tabMemo[mk("acc:" + d.id)] = d.open;
    }, true);
    document.addEventListener("click", function (e) {
      var b = e.target.closest && e.target.closest("button[data-ptab]"); if (!b) return;
      var bar = b.closest("[data-ptabs]"); if (bar) { e.preventDefault(); showTab(bar.getAttribute("data-ptabs"), b.getAttribute("data-ptab")); }
    });
    document.addEventListener("keydown", function (e) {
      var b = e.target.closest && e.target.closest("button[data-ptab]"); if (!b || ["ArrowLeft", "ArrowRight", "Home", "End"].indexOf(e.key) < 0) return;
      var bar = b.closest("[data-ptabs]"), all = [].slice.call(bar.querySelectorAll("button[data-ptab]")), i = all.indexOf(b);
      var n = e.key === "Home" ? 0 : e.key === "End" ? all.length - 1 : (i + (e.key === "ArrowRight" ? 1 : -1) + all.length) % all.length;
      e.preventDefault(); showTab(bar.getAttribute("data-ptabs"), all[n].getAttribute("data-ptab"), true);
    });
  }

  /* ---------------- Sliding toggles ----------------
     Every .segmented control gets a gold thumb that slides to the chosen option, including across re-renders
     (positions are remembered per control label). Reduced motion: the thumb simply appears in place. */
  var segMemo = {}, segClickAt = 0;   // the thumb slides only after a tap on a toggle (not on page loads or navigation)
  if (typeof document !== "undefined") document.addEventListener("click", function (e) { if (e.target.closest && e.target.closest(".segmented, .bottomnav")) segClickAt = Date.now(); }, true);
  if (typeof document !== "undefined") document.addEventListener("pointerdown", function (e) { if (e.target.closest && e.target.closest(".segmented, .bottomnav")) segClickAt = Date.now(); }, true);
  function segKey(g) { return g.getAttribute("aria-label") || g.getAttribute("aria-labelledby") || ""; }
  function segTarget(g) { return g.querySelector(':scope > [aria-pressed="true"], :scope > [aria-current="page"], :scope > .is-on'); }
  function segGroups() { return document.querySelectorAll(".segmented"); }
  function placeSeg(g, animate) {
    var t = segTarget(g); if (!t) { if (g.classList.contains("has-thumb")) g.classList.remove("has-thumb"); return; }
    var x = t.offsetLeft, w = t.offsetWidth, y = t.offsetTop, h = t.offsetHeight;
    if (!w) { if (g.classList.contains("has-thumb")) g.classList.remove("has-thumb"); return; }   // hidden for now: placed when it appears
    var key = g.classList.contains("bottomnav") ? "nav" : segKey(g), prev = g._seg || segMemo[key];
    var same = prev && prev.x === x && prev.w === w && prev.y === y && prev.h === h;
    if (same && g._seg && g.classList.contains("has-thumb")) return;   // nothing moved: never interrupt a running slide
    g._seg = segMemo[key] = { x: x, w: w, y: y, h: h };
    g.style.setProperty("--seg-x", x + "px"); g.style.setProperty("--seg-w", w + "px"); g.style.setProperty("--seg-y", y + "px"); g.style.setProperty("--seg-h", h + "px");
    if (!g.classList.contains("has-thumb")) g.classList.add("has-thumb");
    var reduce = global.matchMedia && global.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (!animate || !prev || same || reduce || Date.now() - segClickAt > 1500 || !g.animate) return;
    // Slide the gold thumb from where it was to the chosen option (Web Animations on the ::before thumb).
    g.classList.add("is-sliding");
    try {
      var anim = g.animate([
        { transform: "translate(" + prev.x + "px, " + prev.y + "px)", width: prev.w + "px", height: prev.h + "px" },
        { transform: "translate(" + x + "px, " + y + "px)", width: w + "px", height: h + "px" }
      ], { duration: 320, easing: "cubic-bezier(.2, 0, 0, 1)", pseudoElement: "::before" });
      anim.onfinish = anim.oncancel = function () { g.classList.remove("is-sliding"); };
    } catch (e) { g.classList.remove("is-sliding"); }
    clearTimeout(g._segT); g._segT = setTimeout(function () { g.classList.remove("is-sliding"); }, 420);
  }
  function refreshSegs(animate) { if (typeof document === "undefined") return; segGroups().forEach(function (g) { placeSeg(g, animate); }); }
  if (typeof document !== "undefined" && global.MutationObserver) {
    var segQueued = false;
    // Runs as a microtask right after the DOM changes, before the next paint, so the new state never flashes.
    new MutationObserver(function (records) {
      // ignore the class changes this code makes on the toggles themselves (has-thumb, is-sliding)
      // Only changes that can move a thumb: inside a toggle, a toggle added, or a hidden toggle being revealed.
      // (Re-rendering unrelated content, such as a live preview on every keystroke, no longer forces a layout read.)
      var relevant = records.some(function (m) {
        var t = m.target; if (!t || t.nodeType !== 1) return false;
        if (m.type === "attributes") {
          if (m.attributeName === "class" && (t.classList.contains("segmented") || t.classList.contains("bottomnav"))) return false;
          if (t.parentElement && t.parentElement.closest && t.parentElement.closest(".segmented, .bottomnav")) return true;
          return !!(t.querySelector && t.querySelector(".segmented:not(.has-thumb), .bottomnav:not(.has-thumb)"));
        }
        if (t.closest && t.closest(".segmented, .bottomnav")) return true;
        for (var i = 0; i < m.addedNodes.length; i++) { var n = m.addedNodes[i]; if (n.nodeType === 1 && (n.matches(".segmented, .bottomnav") || n.querySelector(".segmented, .bottomnav"))) return true; }
        return false;
      });
      if (!relevant || segQueued) return; segQueued = true;
      Promise.resolve().then(function () { segQueued = false; refreshSegs(true); });
    }).observe(document.documentElement, { subtree: true, childList: true, attributes: true, attributeFilter: ["aria-pressed", "aria-current", "class", "hidden"] });
    global.addEventListener("resize", function () { refreshSegs(false); });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { refreshSegs(false); });
  }

  /* Copy and share that never leave an unhandled error: the Android bridge first, then the web APIs, then a
     hidden-textarea fallback. done(ok) is called once with whether the text reached the clipboard. */
  function legacyCopy(text) {
    try { var t = document.createElement("textarea"); t.value = text; t.setAttribute("readonly", ""); t.style.position = "fixed"; t.style.opacity = "0";
      document.body.appendChild(t); t.select(); var ok = document.execCommand && document.execCommand("copy"); t.remove(); return !!ok; } catch (e) { return false; }
  }
  function copyText(text, done) {
    done = done || function () {};
    var A = global.Android;
    try { if (A && A.copy) { A.copy(text); done(true); return; } } catch (e) {}
    if (global.navigator && navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(function () { done(true); }, function () { done(legacyCopy(text)); });
    } else done(legacyCopy(text));
  }
  function shareText(text, done) {
    var A = global.Android;
    try { if (A && A.share) { A.share(text); return; } } catch (e) {}
    if (global.navigator && navigator.share) navigator.share({ text: text }).catch(function (e) { if (!e || e.name !== "AbortError") copyText(text, done); });
    else copyText(text, done);
  }
  /* Folding sections (v0.30): a white sheet of <details> rows, one open by default, and an Expand all button.
     The click handler for [data-act=acc-all] lives in drugs.js and works inside .drug-page or .acc-page. */
  function Acc(id, title, body, open, count, domId, glyph) {
    if (!body) return "";
    var el = domId || "acc-" + id, m = tabMemo[mk("acc:" + el)], def = !!open;
    if (typeof m === "boolean") open = m;   // going back keeps the sections that were open; a fresh visit forgets them
    return '<details class="acc" id="' + esc(el) + '"' + (def ? ' data-default-open=""' : "") + (open ? " open" : "") + '><summary>' + (glyph ? '<span class="acc-i" aria-hidden="true">' + icon(glyph) + "</span>" : "") + '<span class="acc-t">' + esc(title) + "</span>" +
      (count != null ? '<span class="acc-n">' + esc(String(count)) + "</span>" : "") + '<span class="acc-chev" aria-hidden="true">' + icon("down") + "</span></summary>" +
      '<div class="acc-body">' + body + "</div></details>";
  }
  /** After cached HTML is put back: open the sections remembered for this page, else the ones open by default. */
  function syncAcc(root) {
    (root || document).querySelectorAll("details.acc[id]").forEach(function (d) {
      var m = tabMemo[mk("acc:" + d.id)]; d.open = typeof m === "boolean" ? m : d.hasAttribute("data-default-open");
    });
  }
  /* Jump bar (v0.36): sticks under the app bar and jumps to a section, opening it. Built from the sections themselves,
     so it can never list one that is missing. */
  var JUMP_SHORT = { "acc-adult": "Adult dose", "acc-paeds": "Children", "acc-calc": "Calculator", "acc-organ": "Kidney and liver", "acc-preg": "Pregnancy", "acc-inter": "Interactions", "acc-warn": "Warnings",
    "acc-admin": "How to give", "acc-verify": "To verify", "acc-doses": "Doses", "acc-drugs": "Drugs", "acc-related": "Related" };
  function JumpBar(items, tools) {
    return '<div class="jumpbar"><nav class="jumps" aria-label="On this page">' + items.map(function (x) { return '<a class="jump" href="#" data-jump="' + esc(x.id) + '">' + x.html + "</a>"; }).join("") + "</nav>" +
      (tools === false ? "" : '<button type="button" class="acc-all" data-act="acc-all" aria-pressed="false">Expand all</button>') + "</div>";
  }
  function AccGroup(secs, tools) {
    var items = [], re = /<details class="acc" id="([^"]+)"[^>]*><summary><span class="acc-t">([^<]*)</g, m;
    while ((m = re.exec(secs))) items.push({ id: m[1], html: JUMP_SHORT[m[1]] || m[2] });
    return (tools === false ? "" : JumpBar(items)) + '<div class="acc-group">' + secs + "</div>";
  }
  /** Keeps a reference number on the same line as the last word before it. */
  function Glue(html, sup) { return sup ? html.replace(/([^\s<>]*)$/, function (w) { return '<span class="nb">' + w + sup + "</span>"; }) : html; }
  /** Cite(ids, order, sources) — the numbers after a statement; a tap shows the full references. */
  function Cite(ids, order, sources) {
    if (!ids || !ids.length) return "";
    ids = ids.slice().sort(function (a, b) { return order.indexOf(a) - order.indexOf(b); });
    var ns = ids.map(function (s) { return order.indexOf(s) + 1; });
    var payload = JSON.stringify({ title: ns.length > 1 ? "Sources" : "Source", tone: "info", items: ids.map(function (s, i) { return { label: String(ns[i]), text: sources[s] || s }; }) });
    return '<sup class="drug-ref"><button type="button" class="cite" data-alert="' + esc(payload) + '" aria-haspopup="dialog" aria-label="Source ' + ns.join(", ") + '">' + ns.join(", ") + "</button></sup>";
  }
  /* Articles (v0.42): the running text of a protocol page or an exam note. Format: content_src/article.py.
     Article({body, order, sources, link, tool}): link(text) returns escaped HTML with cross-links, tool is the page's calculator. */
  /** Keeps a figure with its unit ("0.25 mg/kg", "60 mmHg") on one line. */
  function units(text) {
    return String(text == null ? "" : text).replace(/(\d) (?=(?:mg|g|kg|mcg|mL|L|mmol|mOsm|mEq|units|unit|mmHg|cmH2O|cm|mm|kPa|ppm|MAC|°C|PE)\b|[µ]g|°C)/g, "$1\u00a0")
      .replace(/([A-Za-z0-9²])\/(?=(?:kg|min|h|hour|day|dL|mL|L|mm3|m2|m²|g|24)\b)/g, "$1/\u2060");
  }
  /* A value in two unit systems, written in a table cell as {{SI ~ conventional}} (v0.51). Both are always shown, one under the
     other; <html data-units> says which comes first (Settings, Appearance, or the switch on the page). */
  var DUAL = /\{\{(.+?) ~ (.+?)\}\}/g;
  function dualText(t) { return String(t).replace(DUAL, "$1 ($2)"); }
  function cellHTML(c, o, head) {
    var out = "", at = 0, one = function (x) { return x ? o.cell(units(x), head) : ""; };
    String(c).replace(DUAL, function (m, si, cv, i) {
      out += one(c.slice(at, i)) + '<span class="du"><span class="du-si">' + esc(units(si)) + '</span><span class="du-cv">' + esc(units(cv)) + "</span></span>"; at = i + m.length;
    });
    return out + one(c.slice(at));
  }
  function UnitSwitch() {
    var u = global.Store && global.Store.get().units === "cv" ? "cv" : "si";
    return '<div class="unit-sw"><span class="unit-sw-l" id="unit-sw-l">Show first</span><div class="segmented" role="group" aria-labelledby="unit-sw-l">' + [["si", "International (SI)"], ["cv", "Conventional"]].map(function (x) {
      return '<button type="button" data-units-set="' + x[0] + '" aria-pressed="' + (x[0] === u) + '">' + x[1] + "</button>"; }).join("") + "</div></div>";
  }
  function artSegs(segs, o) {
    return segs.map(function (s) { var html = o.link(units(s[0])); return Glue(html, Cite(s[1], o.order, o.sources)); }).join(" ");
  }
  function ArtTable(t, o) {
    // on a phone a wide table becomes one short block per row; two-column and brief three-column tables stay tables
    var longest = Math.max.apply(null, t.rows.map(function (r) { return r.join("").replace(DUAL, "$1").length; })), stack = t.cols.length >= 4 || (t.cols.length === 3 && longest > 84),
      // four columns of short figures read best as a grid (v0.51)
      grid = t.cols.length === 4 && !!t.cols[0] && t.cols.slice(1).every(function (c) { return c.length < 16; }) && t.rows.every(function (r) { return r[0].length < 29 && !/[^\s\/-]{13,}/.test(r[0]) && r.slice(1).every(function (c) { return c.length < 15 && !/[^\s\/-]{10,}/.test(c); }); });
    if (grid) stack = false;
    // the label column of a stacked table is as wide as its longest single word, so a label never runs into its value
    var word = Math.max.apply(null, t.cols.slice(1).join(" ").split(/[\s\/-]+/).map(function (w) { return w.length; })), lab = Math.min(9.5, Math.max(6.5, word * 0.54));
    // a yes / some / no table is a chart: it stays a grid, with a mark in each cell
    var MARK = { Yes: ["yes", ""], Some: ["some", ""], No: ["no", ""] }, matrix = t.cols.length > 3 && t.rows.every(function (r) { return r.slice(1).every(function (c) { return MARK[c]; }); });
    if (matrix) return '<figure class="art-table is-matrix"><figcaption>' + Glue(esc(t.title), Cite(t.src, o.order, o.sources)) + '</figcaption><table><thead><tr>' + t.cols.map(function (c, i) { return '<th scope="col">' + (i ? "<span>" + esc(c) + "</span>" : esc(c)) + "</th>"; }).join("") + "</tr></thead><tbody>" +
      t.rows.map(function (r) { return "<tr>" + r.map(function (c, i) { return i ? '<td><span class="mx mx-' + MARK[c][0] + '" role="img" aria-label="' + c + '">' + MARK[c][1] + "</span></td>" : '<th scope="row">' + o.cell(c, true) + "</th>"; }).join("") + "</tr>"; }).join("") +
      '</tbody></table><p class="art-note"><span class="mx mx-yes"></span> yes &nbsp; <span class="mx mx-some"></span> some &nbsp; <span class="mx mx-no"></span> no</p></figure>';
    var bare = t.cols.every(function (c) { return !c; });
    // a long drug name in the first of three columns gets a wider column, so it never touches the next one
    var wide1 = !stack && t.cols.length === 3 && t.rows.some(function (r) { return r[0].split(/[\s\/-]+/).some(function (w) { return w.length > 11; }); });
    return '<figure class="art-table' + (bare ? " is-bare" : "") + (wide1 ? " is-wide1" : "") + (grid ? " is-grid4" : "") + (stack ? ' is-stack" style="--lab:' + lab.toFixed(1) + 'rem' : "") + '"><figcaption>' + Glue(esc(t.title), Cite(t.src, o.order, o.sources)) + '</figcaption><div class="table-scroll"><table><thead><tr>' +
      t.cols.map(function (c) { return '<th scope="col">' + esc(c) + "</th>"; }).join("") + "</tr></thead><tbody>" +
      t.rows.map(function (r) { return "<tr>" + r.map(function (c, i) { return i ? "<td" + (c ? "" : ' class="is-none"') + ' data-label="' + esc(t.cols[i]) + '"><span class="td-v">' + cellHTML(c, o) + "</span></td>" : '<th scope="row">' + cellHTML(c, o, true) + "</th>"; }).join("") + "</tr>"; }).join("") +
      "</tbody></table></div>" + (t.note ? '<p class="art-note">' + esc(t.note) + "</p>" : "") + "</figure>";
  }
  function Article(o) {
    var n = 0, out = "", warn = false, lead = true;
    o.link = o.link || esc; o.cell = o.cell || o.link;
    o.body.forEach(function (b) {
      if (warn && !b.w) { out += "</div>"; warn = false; }
      if (b.h) out += '<h3 class="art-h" id="art-' + (++n) + '">' + esc(b.h) + "</h3>";
      else if (b.p) { out += "<p" + (lead ? ' class="art-lead"' : "") + ">" + artSegs(b.p, o) + "</p>"; lead = false; }
      else if (b.ul || b.ol) { var k = b.ul ? "ul" : "ol"; out += "<" + k + (b.n ? ' start="' + b.n + '" style="counter-reset:step ' + (b.n - 1) + '"' : "") + ">" + b[k].map(function (x) { return "<li>" + artSegs(x, o) + "</li>"; }).join("") + "</" + k + ">"; }
      else if (b.w) { if (!warn) { out += '<div class="art-warn" role="note" aria-label="Caution">'; warn = true; } out += "<p>" + artSegs(b.w, o) + "</p>"; }
      else if (b.t) out += ArtTable(b.t, o);
      else if (b.fig) out += global.Diagrams ? global.Diagrams.html(b.fig) : "";
      else if (b.live) out += o.live && o.live[b.live] || "";
      else if (b.tool) out += o.tool || "";
    });
    return '<div class="art">' + out + (warn ? "</div>" : "") + "</div>";
  }
  /** The jump bar of an article: its headings, when there are enough to need one. */
  function ArticleJumps(body) {
    var n = 0, items = body.filter(function (b) { return b.h; }).map(function (b) { return { id: "art-" + (++n), html: esc(b.h) }; });
    return items.length > 2 ? JumpBar(items, false) : "";
  }
  /* A date or time that can be picked or set to now (v0.46.1). The phone's own picker opens when the button is tapped.
     WhenField({kind: "datetime" | "date" | "time", value, label, attrs}); the value is the input's own ("2026-12-31T00:53"). */
  var MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" ");
  function whenText(v) {
    var m = /^(?:(\d{4})-(\d\d)-(\d\d))?T?(\d\d:\d\d)?/.exec(v || ""); if (!m) return "";
    return [m[1] ? +m[3] + " " + MON[m[2] - 1] + " " + m[1] : "", m[4] || ""].filter(Boolean).join(", ");
  }
  function whenNow(kind) {
    var d = new Date(), p = function (n) { return ("0" + n).slice(-2); }, day = d.getFullYear() + "-" + p(d.getMonth() + 1) + "-" + p(d.getDate()), t = p(d.getHours()) + ":" + p(d.getMinutes());
    return kind === "date" ? day : kind === "time" ? t : day + "T" + t;
  }
  var WHEN = { datetime: ["Pick date and time", "Now", "datetime-local"], date: ["Pick a date", "Today", "date"], time: ["Pick a time", "Now", "time"] };
  function WhenField(o) {
    var k = WHEN[o.kind], tx = whenText(o.value);
    return '<div class="when" data-when="' + o.kind + '"><span class="when-b' + (tx ? " has-v" : "") + '">' + icon(o.kind === "time" ? "clock" : "calendar") + '<span class="when-v">' + esc(tx || (o.empty || k[0])) + '</span><input type="' + k[2] + '" aria-label="' + esc(o.label || k[0]) + '" value="' + esc(o.value || "") + '"' + (o.attrs || "") + '></span><button type="button" class="when-now" data-when-now aria-label="' + esc((o.label ? o.label + ": " : "") + (o.kind === "date" ? "today" : "the time now")) + '">' + k[1] + "</button></div>";
  }
  if (typeof document !== "undefined") {
    document.addEventListener("click", function (ev) {
      var b = ev.target.closest && ev.target.closest("[data-when-now]"); if (!b) return;
      var w = b.closest(".when"), i = w.querySelector("input"); i.value = whenNow(w.dataset.when); i.dispatchEvent(new Event("input", { bubbles: true }));
    });
    document.addEventListener("input", function (ev) {
      var w = ev.target.closest && ev.target.closest(".when"); if (!w) return;
      var tx = whenText(ev.target.value); w.querySelector(".when-v").textContent = tx || WHEN[w.dataset.when][0]; w.querySelector(".when-b").classList.toggle("has-v", !!tx);
    }, true);
  }
  /** All the words of an article, for search. */
  function articleText(body) {
    var seg = function (x) { return x.map(function (s) { return s[0]; }).join(" "); };
    return body.map(function (b) { return b.h || (b.p || b.w ? seg(b.p || b.w) : b.ul || b.ol ? (b.ul || b.ol).map(seg).join(" ") : b.t ? b.t.title + " " + dualText(b.t.rows.map(function (r) { return r.join(" "); }).join(" ")) : ""); }).join(" | ");
  }
  /** Prints one A4 sheet (an .print-sheet article): built in memory only when asked, and removed after printing.
      The sheet always prints black on white: its colours are the fixed --print-* tokens and the print CSS forces a light
      page, so the app's theme is left alone (switching it made a dark-mode screen flash light before the PDF opened). */
  function printHTML(html, title) {
    var host = document.getElementById("print-root");
    if (!host) { host = document.createElement("div"); host.id = "print-root"; document.body.appendChild(host); }
    host.innerHTML = html;
    var done = false, cleanup = function () {
      if (done) return; done = true;
      host.innerHTML = "";
      global.removeEventListener("afterprint", cleanup); document.removeEventListener("visibilitychange", onVis);
    };
    var onVis = function () { if (document.visibilityState === "visible") setTimeout(cleanup, 400); };
    global.addEventListener("afterprint", cleanup);
    setTimeout(function () { document.addEventListener("visibilitychange", onVis); }, 300);
    setTimeout(cleanup, 600000);   // names never linger in the page
    try {
      if (global.Android && global.Android.print) global.Android.print(title);
      else global.print();
    } catch (e) { cleanup(); return false; }
    return true;
  }
  global.UI = { WhenField: WhenField, whenText: whenText, printHTML: printHTML, Article: Article, ArticleJumps: ArticleJumps, articleText: articleText, UnitSwitch: UnitSwitch, units: units, esc: esc, refreshSegs: refreshSegs, copyText: copyText, shareText: shareText, icon: icon, stateIcon: stateIcon, TONE_LABEL: TONE_LABEL,
    AppBar: AppBar, IconButton: IconButton, BottomNavigation: BottomNavigation, SearchBar: SearchBar, StatusBadge: StatusBadge,
    ScoreCard: ScoreCard, CardList: CardList, ScaleMeter: ScaleMeter, Collapsible: Collapsible, InsightCard: InsightCard, InsightSection: InsightSection, StateCard: StateCard, INSIGHT_TYPES: INSIGHT_TYPES, CategoryCard: CategoryCard, ResultCard: ResultCard, SectionCard: SectionCard,
    PrimaryButton: PrimaryButton, SecondaryButton: SecondaryButton, Toggle: Toggle, Segmented: Segmented,
    PageHead: PageHead, TabBar: TabBar, TabPanels: TabPanels, showTab: showTab, reveal: reveal, forgetTabs: forgetTabs, syncTabs: syncTabs,
    EmptyState: EmptyState, InfoBanner: InfoBanner, WarningBanner: WarningBanner, AlertChip: AlertChip, Notice: Notice, closeAlert: closeAlert, ErrorState: ErrorState, LoadingState: LoadingState, Section: Section, Acc: Acc, AccGroup: AccGroup, JumpBar: JumpBar, Cite: Cite, Glue: Glue, syncAcc: syncAcc };
})(window);
