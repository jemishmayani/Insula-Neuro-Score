/* =========================================================================
   Insula Neuro Score — Timers for procedures, emergencies and exam practice.
   A timer is a preset and a start time, so it stays right in the background and after the app is closed. No text is typed.
   Each mark is shown and gives a clear vibration; the Android shell also gives it with the screen off (setTimerMarks).
   ========================================================================= */
(function (global) {
  "use strict";
  var UI = global.UI, esc = UI.esc, M = 60;
  /* id, group, name, marks [[seconds, what]], repeat (seconds) */
  var P = [
    ["stopwatch", "General", "Stopwatch", []],
    ["status", "Emergencies", "Status epilepticus", [[5 * M, "Give a benzodiazepine"], [20 * M, "Second medicine"], [40 * M, "Third phase: anaesthetic"]], 0, "#/drugs/t/status"],
    ["stroke", "Emergencies", "Stroke: door to needle", [[25 * M, "Brain scan done"], [60 * M, "Needle target"]], 0, "#/drugs/t/ais-reperfusion"],
    ["cpr", "Emergencies", "CPR cycle, 2 minutes", [], 2 * M],
    ["antibiotic", "Emergencies", "Meningitis: first antibiotic", [[60 * M, "Given within the hour"]], 0, "#/drugs/t/meningitis"],
    ["tempclip", "Theatre", "Temporary clip", [[5 * M, "Tell the surgeon"], [10 * M, "Tell the surgeon"], [15 * M, "Tell the surgeon"], [20 * M, "Tell the surgeon"]], 0, "#/exam/t/na-intraop-rupture-temp-clip"],
    ["apnoea", "ICU", "Apnoea test", [[8 * M, "Blood gas"], [10 * M, "Blood gas if not sent"]], 0, "#/drugs/t/brain-death"],
    ["obs15", "ICU", "Neuro observations, every 15 minutes", [], 15 * M],
    ["station5", "Exam practice", "Viva station, 5 minutes", [[4 * M, "One minute left"], [5 * M, "Time"]]],
    ["station8", "Exam practice", "OSCE station, 8 minutes", [[6 * M, "Two minutes left"], [8 * M, "Time"]]],
    ["short10", "Exam practice", "Short case, 10 minutes", [[8 * M, "Two minutes left"], [10 * M, "Time"]]]
  ].map(function (p) { return { id: p[0], group: p[1], name: p[2], marks: p[3], repeat: p[4] || 0, href: p[5] }; });
  function preset(id) { return P.filter(function (p) { return p.id === id; })[0]; }
  function secs(t) { return Math.max(0, Math.floor(((t.held != null ? t.held : Date.now()) - t.start) / 1000)); }
  function clock(s) { var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60, z = function (n) { return (n < 10 ? "0" : "") + n; }; return (h ? h + ":" + z(m) : m) + ":" + z(x); }
  function next(p, s) {
    if (p.repeat) return "Round " + (Math.floor(s / p.repeat) + 1) + ", next in " + clock(p.repeat - s % p.repeat);
    var n = p.marks.filter(function (m) { return m[0] > s; })[0], past = p.marks.filter(function (m) { return m[0] <= s; }).pop();
    return (past ? past[1] + " (" + clock(past[0]) + ")" : "") + (past && n ? ". " : "") + (n ? "Next: " + n[1].toLowerCase() + " at " + clock(n[0]) : "");
  }
  function body() {
    var ts = global.Store.get().timers.filter(function (t) { return preset(t.p); }), groups = []; P.forEach(function (p) { if (groups.indexOf(p.group) < 0) groups.push(p.group); });
    return (ts.length ? UI.Section({ id: "timers-on", title: "Running", body: ts.map(function (t) { var p = preset(t.p), s = secs(t);
        return '<div class="timer' + (t.held != null ? " is-held" : "") + '" data-id="' + t.id + '"><div class="timer-t"><span class="timer-n">' + esc(p.name) + '</span><b class="timer-c" role="timer">' + clock(s) + '</b><span class="timer-x">' + esc(next(p, s)) + '</span></div><div class="btn-row">' +
          UI.SecondaryButton({ label: t.held != null ? "Go on" : "Pause", icon: "clock", act: "timer-hold", data: { id: t.id } }) + UI.SecondaryButton({ label: "Restart", icon: "reset", act: "timer-again", data: { id: t.id } }) + UI.SecondaryButton({ label: "Remove", icon: "close", act: "timer-off", data: { id: t.id } }) + "</div></div>"; }).join("") }) : "") +
      groups.map(function (g) { return UI.Section({ id: "tm-" + g.toLowerCase().replace(/ /g, "-"), title: g, body: UI.CardList(P.filter(function (p) { return p.group === g; }).map(function (p) {
        var sub = p.repeat ? "Repeats until you stop it" : p.marks.length ? p.marks.map(function (m) { return m[0] / 60; }).join(", ") + " min" : "Counts up";
        return '<li class="score-card timer-row"><button type="button" class="open" data-act="timer-start" data-p="' + p.id + '"><span class="text"><span class="title">' + esc(p.name) + '</span><span class="sub">' + esc(sub) + '</span></span><span class="timer-go">Start</span></button>' + (p.href ? '<a class="alt-view" href="' + p.href + '" data-nav aria-label="Open the page on ' + esc(p.name) + '">' + UI.icon("guide") + '<span aria-hidden="true">Page</span></a>' : "") + "</li>"; }), g) }); }).join("") +
      UI.Section({ id: "tm-buzz", title: "Alert", body: UI.Toggle({ id: "timer-buzz", label: "Vibrate at each mark", description: "Three pulses at the next goal, also with the screen off.", checked: global.Store.get().timerBuzz, act: "timer-buzz" }) }) +
      '<p class="drug-note">A timer here does not replace a theatre clock or a monitor alarm.</p>';
  }
  function native(name, arg) { try { var A = global.Android; if (A && A[name]) { if (arg === undefined) A[name](); else A[name](arg); return true; } } catch (e) {} return false; }
  function buzz() { if (!native("buzz") && global.navigator && navigator.vibrate) try { navigator.vibrate([450, 180, 450, 180, 700]); } catch (e) {} }
  /** Times of the coming marks of every running timer. A repeating timer gives its next 40 rounds. */
  function coming() {
    var st = global.Store.get(), now = Date.now(), out = []; if (!st.timerBuzz) return out;
    st.timers.forEach(function (t) {
      var p = preset(t.p); if (!p || t.held != null) return;
      if (p.repeat) { var k = Math.floor((now - t.start) / 1000 / p.repeat); for (var i = 1; i <= 40; i++) out.push(t.start + (k + i) * p.repeat * 1000); }
      else p.marks.forEach(function (m) { var at = t.start + m[0] * 1000; if (at > now) out.push(at); });
    });
    return out.sort(function (a, b) { return a - b; }).slice(0, 120);
  }
  function plan() { native("setTimerMarks", coming().join(",")); }
  function setBuzz(on) { global.Store.update(function (x) { x.timerBuzz = !!on; return x; }); plan(); if (on) buzz(); }
  var iv = 0, last = {}, HOOK = {};
  function tick() {
    var ts = global.Store.get().timers; if (!ts.length) { clearInterval(iv); iv = 0; return; }
    ts.forEach(function (t) {
      var p = preset(t.p); if (!p) return; var s = secs(t), el = document.querySelector('.timer[data-id="' + t.id + '"]'), was = last[t.id];
      if (el) { el.querySelector(".timer-c").textContent = clock(s); el.querySelector(".timer-x").textContent = next(p, s); }
      if (was != null && s > was && s - was < 5) {
        var hit = p.repeat ? (Math.floor(s / p.repeat) > Math.floor(was / p.repeat) ? "next round" : null) : (p.marks.filter(function (m) { return m[0] > was && m[0] <= s; })[0] || [])[1];
        if (hit) { if (global.Store.get().timerBuzz) buzz(); if (HOOK.mark) HOOK.mark(p.name + ": " + hit); }
      }
      last[t.id] = s;
    });
  }
  function start() { plan(); if (!iv && global.Store.get().timers.length) iv = setInterval(tick, 500); }
  var MAX = 6;
  /** Returns false, and changes nothing, when a seventh timer is asked for: a running timer is never dropped to make room. */
  function click(act, d) {
    if (act === "timer-start" && global.Store.get().timers.length >= MAX) return false;
    global.Store.update(function (x) {
      if (act === "timer-start") x.timers.unshift({ id: "t" + Date.now().toString(36) + Math.floor(Math.random() * 1296).toString(36), p: d.p, start: Date.now(), held: null });
      x.timers.forEach(function (t) { if (t.id !== d.id) return; delete last[t.id];
        if (act === "timer-hold") { if (t.held != null) { t.start += Date.now() - t.held; t.held = null; } else t.held = Date.now(); }
        if (act === "timer-again") { t.start = Date.now(); t.held = null; } });
      if (act === "timer-off") x.timers = x.timers.filter(function (t) { return t.id !== d.id; });
      return x;
    });
    start(); return true;
  }
  global.Timers = { MAX: MAX, body: body, click: click, start: start, setBuzz: setBuzz, coming: coming, hook: function (h) { HOOK = h; }, presets: P, clock: clock };
})(window);
