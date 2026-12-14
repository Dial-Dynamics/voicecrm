# Stats dashboard page

The complete page is the HTML in the fenced block below. To show stats, copy everything between the opening ```html line and the closing ``` line, fill in the CRM placeholder as SKILL.md section 8 says, and show the result as an interactive page. Change nothing else.

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Prospecting stats</title>
<style>
  :root {
    --bg: #f6f7f9; --card: #ffffff; --ink: #14202e; --muted: #5d6b7a; --line: #e3e7ec;
    --accent: #0f5b8a; --accent-soft: #d8e9f4; --good: #1d7a4f; --warn: #a15c00;
    --c-calls: #0f5b8a; --c-vm: #5aa0cf; --c-email: #7a5ab8; --c-letters: #d07a2c;
    --c-visits: #c9a227; --c-meetings: #1d7a4f; --c-other: #9aa5b1;
  }
  :root.dark { --bg: #10161d; --card: #18212b; --ink: #e8edf2; --muted: #9aa7b4; --line: #2a3542;
      --accent: #5aa9dd; --accent-soft: #1d3446; --good: #4cc18a; --warn: #e0a050; }
  * { box-sizing: border-box; }
  body { margin: 0; font: 15px/1.45 -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    background: var(--bg); color: var(--ink); }
  main { max-width: 1040px; margin: 0 auto; padding: 20px 16px 48px; }
  h1 { font-size: 22px; margin: 0 0 2px; }
  h2 { font-size: 16px; margin: 0 0 12px; }
  .sub { color: var(--muted); font-size: 13px; margin-bottom: 18px; }
  .card { background: var(--card); border: 1px solid var(--line); border-radius: 12px; padding: 16px; margin-bottom: 16px; }
  .row { display: grid; gap: 12px; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); }
  .stat .label { color: var(--muted); font-size: 12px; text-transform: uppercase; letter-spacing: .04em; }
  .stat .value { font-size: 28px; font-weight: 650; font-variant-numeric: tabular-nums; }
  .stat .note { color: var(--muted); font-size: 12px; }
  .goalbar { height: 10px; background: var(--accent-soft); border-radius: 6px; overflow: hidden; margin-top: 8px; }
  .goalbar > div { height: 100%; background: var(--accent); }
  .days { display: grid; grid-template-columns: repeat(7, 1fr); gap: 8px; }
  .day { border: 1px solid var(--line); border-radius: 10px; padding: 8px; text-align: center; cursor: pointer; }
  .day.today { border-color: var(--accent); }
  .day .d { font-size: 12px; color: var(--muted); }
  .day .g { font-size: 20px; font-weight: 650; font-variant-numeric: tabular-nums; }
  .day .u { font-size: 12px; color: var(--muted); }
  .chart { overflow-x: auto; }
  svg { display: block; width: 100%; min-width: 620px; height: auto; }
  svg text { fill: var(--muted); font-size: 11px; }
  .bar { cursor: pointer; }
  .bar:hover { opacity: .8; }
  .legend { display: flex; flex-wrap: wrap; gap: 12px; font-size: 12px; color: var(--muted); margin-top: 8px; }
  .legend span::before { content: ""; display: inline-block; width: 10px; height: 10px; border-radius: 2px;
    background: var(--sw); margin-right: 5px; vertical-align: -1px; }
  select { font: inherit; padding: 4px 8px; border-radius: 8px; border: 1px solid var(--line); background: var(--card); color: var(--ink); }
  .head { display: flex; justify-content: space-between; align-items: center; gap: 8px; flex-wrap: wrap; margin-bottom: 12px; }
  .head h2 { margin: 0; }
  table { width: 100%; border-collapse: collapse; font-size: 13px; }
  th, td { text-align: left; padding: 6px 8px; border-bottom: 1px solid var(--line); vertical-align: top; }
  th { color: var(--muted); font-weight: 600; }
  #records { scroll-margin-top: 12px; }
  .muted { color: var(--muted); }
  .warn { color: var(--warn); }
  .hint { font-size: 12px; color: var(--muted); margin-top: 6px; }
</style>
</head>
<body>
<main>
  <h1>Prospecting stats</h1>
  <div class="sub" id="asof"></div>

  <section class="card">
    <h2>This week</h2>
    <div class="row" id="weekcards"></div>
    <div id="goal"></div>
  </section>

  <section class="card">
    <h2>Daily activity</h2>
    <div class="days" id="days"></div>
    <div class="hint">Big number: touches. Small: unique people. Tap a day to see the records.</div>
  </section>

  <section class="card">
    <h2>Unique people per week</h2>
    <div class="chart" id="weekly"></div>
    <div class="hint">Last 12 weeks. The dashed line is your weekly goal. Tap a bar to see the people behind it.</div>
  </section>

  <section class="card">
    <h2>Monthly activity</h2>
    <div class="chart" id="monthly"></div>
    <div class="legend" id="legend"></div>
    <div class="hint">Last 12 months, by type. Tap a coloured segment to see its records.</div>
  </section>

  <section class="card">
    <div class="head">
      <h2>Results and conversion</h2>
      <select id="window">
        <option value="month">This month</option>
        <option value="90" selected>Last 90 days</option>
        <option value="all">All time</option>
      </select>
    </div>
    <div class="row" id="results"></div>
    <div class="hint" id="resultsnote"></div>
  </section>

  <section class="card" id="records">
    <h2 id="rectitle">Records</h2>
    <div id="rectable" class="muted">Tap a day, a bar or a segment above to see the records behind it.</div>
  </section>
</main>

<!-- Claude replaces the placeholder below with the full text of crm.md, writing every "</" as "<\/". -->
<script id="crm-data" type="text/plain">{{CRM_MARKDOWN}}</script>

<script>
(function () {
  "use strict";
  if (window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches) document.documentElement.classList.add("dark");

  // ---------- Definitions (kept in one place so the numbers are auditable) ----------
  var CATEGORIES = [
    { key: "Calls", types: ["Cold call", "Follow-up call"], color: "var(--c-calls)" },
    { key: "Voicemails", types: ["Voicemail"], color: "var(--c-vm)" },
    { key: "Emails", types: ["Email"], color: "var(--c-email)" },
    { key: "Letters", types: ["Letter"], color: "var(--c-letters)" },
    { key: "Visits", types: ["Drop-in visit"], color: "var(--c-visits)" },
    { key: "Meetings", types: ["Meeting"], color: "var(--c-meetings)" },
    { key: "Other", types: null, color: "var(--c-other)" }
  ];
  var STAGES = ["No contact", "Gatekeeper", "Opener", "Discovery", "Pitch", "Ask", "Booked"];
  var RESPONSE_OUTCOMES = ["Not interested", "Call back later", "Send info", "Interested", "Meeting booked",
    "Deal progressed", "Won", "Lost"];
  var OPPORTUNITY_STATUSES = ["Opportunity", "Proposal"];
  var CLIENT_STATUSES = ["Won", "Client"];
  var MIN_PEOPLE_FOR_RATES = 20;   // below this, rates are shown as "not enough data"
  var MAX_UNKNOWN_SHARE = 0.25;    // above this share of unclear outcomes, rates are withheld

  // ---------- Parse crm.md ----------
  var raw = document.getElementById("crm-data").textContent.replace(/<\\\//g, "</");
  if (raw.indexOf("{{CRM_" + "MARKDOWN}}") !== -1) raw = "";

  function cells(line) {
    return line.split(/(?<!\\)\|/).slice(1, -1).map(function (c) { return c.trim().replace(/\\\|/g, "|"); });
  }
  var settings = {}, contacts = [], entries = [];
  var section = "";
  raw.split(/\r?\n/).forEach(function (line) {
    var h = line.match(/^##\s+(.+?)\s*$/);
    if (h) { section = h[1].toLowerCase(); return; }
    if (section === "settings") {
      var s = line.match(/^-\s*([^:]+):\s*(.+)$/);
      if (s) settings[s[1].trim().toLowerCase()] = s[2].trim();
    } else if (section === "contacts" && /^\|/.test(line) && !/^\|\s*-/.test(line)) {
      var c = cells(line);
      if (c.length >= 9 && c[0] !== "Contact") contacts.push({ name: c[0], company: c[1], role: c[2], status: c[5] });
    }
  });
  var logPart = raw.split(/^##\s+Log\s*$/m)[1] || "";
  logPart.split(/\n(?=###\s)/).forEach(function (block) {
    var lines = block.trim().split(/\r?\n/);
    var m = (lines[0] || "").match(/^###\s+(L-\d+)\s+[·\-|]\s+(\d{4}-\d{2}-\d{2})\s+[·\-|]\s+(.+?)\s+[·\-|]\s+(.+)$/);
    if (!m) return;
    var e = { id: m[1], date: m[2], contact: m[3].trim(), company: m[4].trim() };
    lines.slice(1).forEach(function (l) {
      var f = l.match(/^-\s*([\w][\w -]*):\s*(.*)$/);
      if (f) e[f[1].trim()] = f[2].trim();
    });
    e.key = (e.contact + "|" + e.company).toLowerCase();
    e.cat = categoryOf(e.Type);
    entries.push(e);
  });

  function categoryOf(type) {
    for (var i = 0; i < CATEGORIES.length - 1; i++) if (CATEGORIES[i].types.indexOf(type) !== -1) return CATEGORIES[i].key;
    return "Other";
  }
  var statusByKey = {};
  contacts.forEach(function (c) { statusByKey[(c.name + "|" + c.company).toLowerCase()] = c.status; });
  var gatekeepers = {};
  contacts.forEach(function (c) { if (c.status === "Gatekeeper") gatekeepers[(c.name + "|" + c.company).toLowerCase()] = true; });
  entries = entries.filter(function (e) { return !gatekeepers[e.key]; });

  // ---------- Dates ----------
  var weekStartsSunday = /^sun/i.test(settings["week starts"] || "");
  var goalMatch = (settings["weekly goal"] || "").match(/\d+/);
  var goal = goalMatch ? parseInt(goalMatch[0], 10) : null;

  function d(s) { var p = s.split("-"); return new Date(+p[0], +p[1] - 1, +p[2]); }
  function iso(dt) { return dt.getFullYear() + "-" + String(dt.getMonth() + 1).padStart(2, "0") + "-" + String(dt.getDate()).padStart(2, "0"); }
  function addDays(dt, n) { var x = new Date(dt); x.setDate(x.getDate() + n); return x; }
  function weekStart(dt) { var day = dt.getDay(); var back = weekStartsSunday ? day : (day + 6) % 7; return addDays(new Date(dt.getFullYear(), dt.getMonth(), dt.getDate()), -back); }
  var MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  var DAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
  function fmt(dt) { return DAYS[dt.getDay()] + " " + MONTHS[dt.getMonth()] + " " + dt.getDate(); }

  var today = new Date(); today = new Date(today.getFullYear(), today.getMonth(), today.getDate());
  var todayIso = iso(today);
  var thisWeek = weekStart(today);

  function between(from, to) { var a = iso(from), b = iso(to); return entries.filter(function (e) { return e.date >= a && e.date <= b; }); }
  function unique(list) { var s = {}; list.forEach(function (e) { s[e.key] = 1; }); return Object.keys(s).length; }

  // ---------- Header ----------
  document.getElementById("asof").textContent = entries.length
    ? entries.length + " logged touches with " + unique(entries) + " people, " +
      entries.reduce(function (a, e) { return e.date < a ? e.date : a; }, "9999") + " to " +
      entries.reduce(function (a, e) { return e.date > a ? e.date : a; }, "0000") +
      ". As of " + fmt(today) + "."
    : "No log entries found in crm.md yet.";

  // ---------- This week ----------
  var wk = between(thisWeek, addDays(thisWeek, 6));
  var wkUnique = unique(wk);
  var cardsEl = document.getElementById("weekcards");
  function stat(label, value, note) {
    return '<div class="stat"><div class="label">' + label + '</div><div class="value">' + value + "</div>" +
      (note ? '<div class="note">' + note + "</div>" : "") + "</div>";
  }
  var catCounts = {};
  wk.forEach(function (e) { catCounts[e.cat] = (catCounts[e.cat] || 0) + 1; });
  cardsEl.innerHTML = stat("Touches", wk.length, "every call, email, letter, visit") +
    stat("Unique people", wkUnique, "each person counted once") +
    CATEGORIES.filter(function (c) { return catCounts[c.key]; }).map(function (c) { return stat(c.key, catCounts[c.key]); }).join("");
  var goalEl = document.getElementById("goal");
  if (goal) {
    var pct = Math.min(100, Math.round(100 * wkUnique / goal));
    goalEl.innerHTML = '<div class="hint" style="margin-top:14px">Goal: ' + wkUnique + " of " + goal + " unique people (" +
      Math.round(100 * wkUnique / goal) + "%)" + (wkUnique >= goal ? ' <span style="color:var(--good)">reached</span>' : ", " + (goal - wkUnique) + " to go") +
      '</div><div class="goalbar"><div style="width:' + pct + '%"></div></div>';
  } else {
    goalEl.innerHTML = '<div class="hint" style="margin-top:14px">No weekly goal set. Add a line like "- Weekly goal: 100 unique people" under ## Settings in crm.md.</div>';
  }

  // ---------- Daily cards ----------
  var daysEl = document.getElementById("days");
  for (var i = 0; i < 7; i++) {
    (function (dt) {
      var list = between(dt, dt);
      var el = document.createElement("div");
      el.className = "day" + (iso(dt) === todayIso ? " today" : "");
      el.innerHTML = '<div class="d">' + DAYS[dt.getDay()] + " " + dt.getDate() + '</div><div class="g">' + list.length +
        '</div><div class="u">' + unique(list) + " people</div>";
      el.onclick = function () { showRecords(fmt(dt), list); };
      daysEl.appendChild(el);
    })(addDays(thisWeek, i));
  }

  // ---------- SVG helpers ----------
  var NS = "http://www.w3.org/2000/svg";
  function svgEl(tag, attrs, parent) {
    var el = document.createElementNS(NS, tag);
    for (var k in attrs) el.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(el);
    return el;
  }
  function niceMax(v) { if (v <= 5) return 5; var p = Math.pow(10, Math.floor(Math.log10(v))); var n = Math.ceil(v / p); return (n <= 2 ? 2 : n <= 5 ? 5 : 10) * p; }

  // ---------- Weekly unique people ----------
  (function () {
    var weeks = [];
    for (var w = 11; w >= 0; w--) {
      var start = addDays(thisWeek, -7 * w), list = between(start, addDays(start, 6));
      weeks.push({ start: start, list: list, n: unique(list) });
    }
    var W = 760, H = 230, L = 34, B = 26, T = 10;
    var max = niceMax(Math.max(goal || 0, Math.max.apply(null, weeks.map(function (x) { return x.n; })), 1));
    var svg = svgEl("svg", { viewBox: "0 0 " + W + " " + H, role: "img", "aria-label": "Unique people per week" });
    var bw = (W - L) / weeks.length;
    [0, 0.5, 1].forEach(function (f) {
      var y = T + (H - T - B) * (1 - f);
      svgEl("line", { x1: L, x2: W, y1: y, y2: y, stroke: "var(--line)" }, svg);
      svgEl("text", { x: L - 6, y: y + 4, "text-anchor": "end" }, svg).textContent = Math.round(max * f);
    });
    weeks.forEach(function (wkx, idx) {
      var h = (H - T - B) * wkx.n / max, x = L + idx * bw + bw * 0.18, y = H - B - h;
      var r = svgEl("rect", { x: x, y: y, width: bw * 0.64, height: Math.max(h, 0), rx: 3, class: "bar",
        fill: goal && wkx.n >= goal ? "var(--good)" : "var(--accent)" }, svg);
      svgEl("title", {}, r).textContent = "Week of " + fmt(wkx.start) + ": " + wkx.n + " people, " + wkx.list.length + " touches";
      r.onclick = function () { showRecords("Week of " + fmt(wkx.start), wkx.list); };
      if (wkx.n) svgEl("text", { x: x + bw * 0.32, y: y - 4, "text-anchor": "middle" }, svg).textContent = wkx.n;
      svgEl("text", { x: x + bw * 0.32, y: H - 8, "text-anchor": "middle" }, svg).textContent = MONTHS[wkx.start.getMonth()] + " " + wkx.start.getDate();
    });
    if (goal) {
      var gy = T + (H - T - B) * (1 - goal / max);
      svgEl("line", { x1: L, x2: W, y1: gy, y2: gy, stroke: "var(--warn)", "stroke-dasharray": "5 4" }, svg);
      svgEl("text", { x: W - 4, y: gy - 4, "text-anchor": "end" }, svg).textContent = "goal " + goal;
    }
    document.getElementById("weekly").appendChild(svg);
  })();

  // ---------- Monthly stacked bars ----------
  (function () {
    var months = [];
    for (var m = 11; m >= 0; m--) {
      var first = new Date(today.getFullYear(), today.getMonth() - m, 1);
      var last = new Date(first.getFullYear(), first.getMonth() + 1, 0);
      var list = between(first, last), byCat = {};
      list.forEach(function (e) { (byCat[e.cat] = byCat[e.cat] || []).push(e); });
      months.push({ first: first, list: list, byCat: byCat });
    }
    var W = 760, H = 250, L = 34, B = 26, T = 10;
    var max = niceMax(Math.max.apply(null, months.map(function (x) { return x.list.length; }).concat([1])));
    var svg = svgEl("svg", { viewBox: "0 0 " + W + " " + H, role: "img", "aria-label": "Monthly activity by type" });
    var bw = (W - L) / months.length;
    [0, 0.5, 1].forEach(function (f) {
      var y = T + (H - T - B) * (1 - f);
      svgEl("line", { x1: L, x2: W, y1: y, y2: y, stroke: "var(--line)" }, svg);
      svgEl("text", { x: L - 6, y: y + 4, "text-anchor": "end" }, svg).textContent = Math.round(max * f);
    });
    months.forEach(function (mo, idx) {
      var x = L + idx * bw + bw * 0.18, y = H - B, label = MONTHS[mo.first.getMonth()] + " " + mo.first.getFullYear();
      CATEGORIES.forEach(function (c) {
        var list = mo.byCat[c.key]; if (!list) return;
        var h = (H - T - B) * list.length / max; y -= h;
        var r = svgEl("rect", { x: x, y: y, width: bw * 0.64, height: h, fill: c.color, class: "bar" }, svg);
        svgEl("title", {}, r).textContent = label + ", " + c.key + ": " + list.length;
        r.onclick = function () { showRecords(c.key + ", " + label, list); };
      });
      if (mo.list.length) svgEl("text", { x: x + bw * 0.32, y: y - 4, "text-anchor": "middle" }, svg).textContent = mo.list.length;
      svgEl("text", { x: x + bw * 0.32, y: H - 8, "text-anchor": "middle" }, svg).textContent = MONTHS[mo.first.getMonth()];
    });
    document.getElementById("monthly").appendChild(svg);
    document.getElementById("legend").innerHTML = CATEGORIES.map(function (c) {
      return '<span style="--sw:' + c.color + '">' + c.key + "</span>";
    }).join("");
  })();

  // ---------- Results and conversion ----------
  function renderResults() {
    var v = document.getElementById("window").value, from;
    if (v === "month") from = new Date(today.getFullYear(), today.getMonth(), 1);
    else if (v === "90") from = addDays(today, -89);
    else from = new Date(1900, 0, 1);
    var list = between(from, today);
    var people = {};
    list.forEach(function (e) { (people[e.key] = people[e.key] || []).push(e); });
    var keys = Object.keys(people);
    var responded = [], meetings = [], unknown = 0;
    keys.forEach(function (k) {
      var es = people[k];
      var resp = es.some(function (e) {
        return STAGES.indexOf(e.Reached) >= 2 || RESPONSE_OUTCOMES.indexOf(e.Outcome) !== -1;
      });
      if (resp) responded.push(k);
      if (es.some(function (e) { return e.Outcome === "Meeting booked" || e.Type === "Meeting"; })) meetings.push(k);
      if (!resp && es.every(function (e) { return !e.Reached || e.Reached === "Unknown"; })) unknown++;
    });
    var opps = contacts.filter(function (c) { return OPPORTUNITY_STATUSES.indexOf(c.status) !== -1; });
    var clients = contacts.filter(function (c) { return CLIENT_STATUSES.indexOf(c.status) !== -1; });
    var enough = keys.length >= MIN_PEOPLE_FOR_RATES && (keys.length === 0 || unknown / keys.length <= MAX_UNKNOWN_SHARE);
    function rate(n) { return enough ? Math.round(100 * n / keys.length) + "% of people" : "rate needs more data"; }
    document.getElementById("results").innerHTML =
      stat("People contacted", keys.length, list.length + " touches") +
      stat("Responded", responded.length, rate(responded.length)) +
      stat("Meetings", meetings.length, rate(meetings.length)) +
      stat("Opportunities", opps.length, "current, all time") +
      stat("Clients", clients.length, "current, all time");
    var note = "Responded: the person engaged at all (got past the opener, replied, or gave any answer). Meetings: a meeting booked or held. " +
      "Opportunities and clients come from each contact's current Status, so they are not limited to the period.";
    if (!enough) note += ' <span class="warn">Rates appear once at least ' + MIN_PEOPLE_FOR_RATES +
      " people are contacted in the period and no more than " + Math.round(MAX_UNKNOWN_SHARE * 100) + "% have unclear outcomes" +
      (unknown ? " (" + unknown + " unclear now)" : "") + ".</span>";
    document.getElementById("resultsnote").innerHTML = note;
  }
  document.getElementById("window").onchange = renderResults;
  renderResults();

  // ---------- Drill-down ----------
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function showRecords(title, list) {
    document.getElementById("rectitle").textContent = title + ": " + list.length + " touches, " + unique(list) + " people";
    var el = document.getElementById("rectable");
    if (!list.length) { el.innerHTML = '<span class="muted">No records.</span>'; }
    else {
      el.className = "";
      el.innerHTML = "<table><thead><tr><th>Date</th><th>Person</th><th>Company</th><th>Type</th><th>Outcome</th><th>Notes</th></tr></thead><tbody>" +
        list.slice().sort(function (a, b) { return a.date < b.date ? 1 : -1; }).map(function (e) {
          return "<tr><td>" + esc(e.date) + "</td><td>" + esc(e.contact) + "</td><td>" + esc(e.company) + "</td><td>" + esc(e.Type) +
            "</td><td>" + esc(e.Outcome) + "</td><td>" + esc(e.Notes || e.Observations || "") + "</td></tr>";
        }).join("") + "</tbody></table>";
    }
    document.getElementById("records").scrollIntoView({ behavior: "smooth" });
  }
})();
</script>
</body>
</html>
```
