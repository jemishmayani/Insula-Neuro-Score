/* =========================================================================
   Insula Neuro Score — the app's own dropdown menu (v0.46.1), used for every <select>.
   The <select> stays in the page and keeps the value, so forms, labels and screen readers work as before; only the
   phone's plain list is replaced. Long lists get a search box, and named groups fold open and shut.
   Opt out with data-native on the <select>.
   ========================================================================= */
(function (global) {
  "use strict";
  var UI = global.UI, esc = UI.esc, open = null, SEARCH_FROM = 12;
  function groupsOf(sel) {   // [{label, items: [{v, t, on, off}]}]: loose options before or between groups have no label
    var out = [], loose = null;
    var item = function (o) { return { i: o.index, t: o.textContent.trim(), on: o.selected, off: o.disabled }; };
    [].forEach.call(sel.children, function (c) {
      if (c.tagName === "OPTGROUP") { loose = null; out.push({ label: c.label, items: [].map.call(c.children, item) }); }
      else if (c.tagName === "OPTION" && !c.hidden) { if (!loose) out.push(loose = { label: "", items: [] }); loose.items.push(item(c)); }
    });
    return out;
  }
  function optHTML(o) { return '<button type="button" class="dd-o" role="option" data-i="' + o.i + '" aria-selected="' + !!o.on + '"' + (o.off ? " disabled" : "") + ">" + label(o.t) + UI.icon("check") + "</button>"; }
  /** "4 · Against gravity and resistance" shows its grade in a small badge; a lone dash is written out. */
  function label(t) {
    var m = /^([0-9]{1,3}[+-]?|[A-Z]{1,3}|[IVX]+[a-c]?) · (.+)$/.exec(t);
    return m ? '<span class="dd-k">' + esc(m[1]) + '</span><span class="dd-t">' + esc(m[2]) + "</span>" : '<span class="dd-t' + (/^[–-]$/.test(t) ? ' is-none">Not recorded' : '">' + esc(t)) + "</span>";
  }
  function name(sel) {
    var l = sel.getAttribute("aria-label") || (sel.labels && sel.labels[0] && sel.labels[0].textContent) || ""; return l.trim() || "Choose";
  }
  function close(focus) {
    if (!open) return false;
    var o = open; open = null; window.removeEventListener("resize", place); o.sel.removeAttribute("data-dd-open");
    if (o.el.hidePopover) try { o.el.hidePopover(); } catch (e) {}
    o.el.remove(); if (focus !== false && o.sel.isConnected) o.sel.focus({ preventScroll: true }); return true;
  }
  function choose(i) {
    var sel = open.sel, was = sel.selectedIndex; close();
    if (i === was) return;
    sel.selectedIndex = i; sel.dispatchEvent(new Event("input", { bubbles: true })); if (sel.isConnected) sel.dispatchEvent(new Event("change", { bubbles: true }));
  }
  /** Under the field when there is room, above it when there is not; never past the edge of the screen. */
  function place() {
    if (!open) return;
    var vv = global.visualViewport, H = vv ? vv.height : innerHeight, W = innerWidth, r = open.sel.getBoundingClientRect(), box = open.box, pad = 12;
    var w = Math.min(W - 2 * pad, Math.max(r.width, open.long ? 340 : 200)), x = Math.max(pad, Math.min(r.left, W - w - pad));
    var below = H - r.bottom - 8 - pad, above = r.top - 8 - pad, need = Math.min(open.want || 460, 460);
    var up = below < need && above > below, room = Math.max(up ? above : below, 0);
    box.style.width = w + "px"; box.style.left = x + "px";
    if (room < Math.min(need, 260)) { box.style.top = pad + "px"; box.style.bottom = "auto"; room = H - 2 * pad; }   // a keyboard, or a very small screen
    else if (up) { box.style.top = "auto"; box.style.bottom = (innerHeight - r.top + 8) + "px"; } else { box.style.bottom = "auto"; box.style.top = (r.bottom + 8) + "px"; }
    box.style.maxHeight = Math.min(room, 460) + "px"; box.classList.toggle("is-up", up);
  }
  function show(sel, keys) {
    if (sel.disabled || sel.multiple) return; close(false);
    var G = groupsOf(sel), n = sel.options.length, named = G.filter(function (g) { return g.label; }), hit = named.filter(function (g) { return g.items.some(function (o) { return o.on; }); })[0];
    var el = document.createElement("div"); el.className = "dd-layer";
    el.innerHTML = '<div class="dd-scrim" data-dd-close></div><div class="dd" role="listbox" tabindex="-1" aria-label="' + esc(name(sel)) + '">' +
      (n >= SEARCH_FROM ? '<div class="dd-find">' + UI.icon("search") + '<input type="text" class="dd-q" placeholder="Search" aria-label="Search this list" autocomplete="off" autocapitalize="off" spellcheck="false"></div>' : "") +
      '<div class="dd-list">' + G.map(function (g, i) {
        if (!g.label) return '<div class="dd-loose">' + g.items.map(optHTML).join("") + "</div>";
        var on = g === hit || named.length < 3;
        return '<div class="dd-g' + (on ? " is-open" : "") + '" role="group" aria-label="' + esc(g.label) + '"><button type="button" class="dd-h" aria-expanded="' + on + '"><span class="dd-t">' + esc(g.label) + '</span><span class="dd-n">' + g.items.length + "</span>" + UI.icon("chevron") + '</button><div class="dd-b"><div class="dd-in">' + g.items.map(optHTML).join("") + "</div></div></div>";
      }).join("") + '<p class="dd-none" hidden>Nothing matches</p></div></div>';
    (sel.closest("dialog[open]") || document.body).appendChild(el);
    open = { sel: sel, el: el, box: el.querySelector(".dd"), long: n >= SEARCH_FROM || named.length > 0 || [].some.call(sel.options, function (o) { return o.textContent.length > 22; }) }; sel.setAttribute("data-dd-open", "");
    if (el.showPopover) { el.setAttribute("popover", "manual"); try { el.showPopover(); } catch (e) {} }   // above everything, dialogs included
    open.want = 0; place(); open.want = open.box.scrollHeight + (named.length ? 60 : 4); place(); window.addEventListener("resize", place); if (global.visualViewport) global.visualViewport.onresize = place;
    var cur = el.querySelector('.dd-o[aria-selected="true"]'), list = el.querySelector(".dd-list");
    if (cur) { list.scrollTop = cur.getBoundingClientRect().top - list.getBoundingClientRect().top - list.clientHeight / 2 + 24; }
    (keys ? cur || el.querySelector(".dd-o, .dd-h") : open.box).focus({ preventScroll: true });
  }
  function fold(h) { var g = h.parentNode, on = !g.classList.contains("is-open"); g.classList.toggle("is-open", on); h.setAttribute("aria-expanded", String(on)); if (on) setTimeout(function () { if (g.isConnected) g.scrollIntoView({ block: "nearest", behavior: "smooth" }); }, 240); }
  function filter(q) {
    var el = open.el, any = false; q = q.trim().toLowerCase();
    el.querySelectorAll(".dd-g, .dd-loose").forEach(function (g) {
      var head = (g.getAttribute("aria-label") || "").toLowerCase(), k = 0, all = q && head.indexOf(q) >= 0;
      g.querySelectorAll(".dd-o").forEach(function (o) { var ok = !q || all || o.textContent.toLowerCase().indexOf(q) >= 0; o.hidden = !ok; if (ok) k++; });
      g.hidden = !k; g.classList.toggle("is-found", !!q && k > 0); any = any || k > 0;
    });
    el.querySelector(".dd-none").hidden = any; el.querySelector(".dd-list").scrollTop = 0;
  }
  var mine = function (t) { var s = t && t.closest && t.closest("select"); return s && !s.multiple && !s.hasAttribute("data-native") ? s : null; };
  document.addEventListener("mousedown", function (ev) { var s = mine(ev.target); if (s && ev.button === 0) { ev.preventDefault(); s.focus({ preventScroll: true }); } }, true);   // stops the phone's own list
  document.addEventListener("click", function (ev) {
    var t = ev.target, s = mine(t); if (s && !open) { ev.preventDefault(); show(s); return; }
    if (!open || !t.closest || !t.closest(".dd-layer")) return;
    ev.stopPropagation();
    var o = t.closest(".dd-o"), h = t.closest(".dd-h");
    if (o) choose(+o.dataset.i); else if (h) fold(h); else if (t.closest("[data-dd-close]")) close();
  }, true);
  document.addEventListener("input", function (ev) { if (open && ev.target.classList.contains("dd-q")) { ev.stopPropagation(); filter(ev.target.value); } }, true);
  document.addEventListener("keydown", function (ev) {
    var s = !open && mine(ev.target);
    if (s && /^( |Enter|ArrowDown|ArrowUp)$/.test(ev.key)) { ev.preventDefault(); show(s, true); return; }
    if (!open) return;
    if (ev.key === "Escape") { ev.preventDefault(); ev.stopPropagation(); close(); return; }
    if (ev.key === "Tab") { close(); return; }
    if (!/^(ArrowDown|ArrowUp|Home|End)$/.test(ev.key)) return;
    var L = [].filter.call(open.el.querySelectorAll(".dd-o, .dd-h, .dd-q"), function (x) { return x.offsetParent && !x.disabled && (!x.closest(".dd-b") || x.closest(".is-open, .is-found")); }), i = L.indexOf(document.activeElement);
    ev.preventDefault(); var to = L[ev.key === "Home" ? 0 : ev.key === "End" ? L.length - 1 : Math.max(0, Math.min(L.length - 1, i + (ev.key === "ArrowDown" ? 1 : -1)))]; if (to) to.focus();
  }, true);
  window.addEventListener("hashchange", function () { close(false); });
  global.Picker = { close: function () { return close(); } };
})(window);
