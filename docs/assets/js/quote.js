(function () {
  "use strict";
  var $ = function (id) { return document.getElementById(id); };
  var P = JSON.parse($("qb-data").textContent);
  var KEY = "webu-quote-draft";
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); };
  var today = function () { var d = new Date(), p = function (n) { return (n < 10 ? "0" : "") + n; }; return d.getFullYear() + "-" + p(d.getMonth() + 1) + "-" + p(d.getDate()); };
  var newRef = function () { return "Q-" + today().replace(/-/g, "") + "-" + Math.random().toString(36).slice(2, 5).toUpperCase(); };
  var FIELDS = ["client", "company", "email", "ref", "date", "valid", "cur", "tax", "title", "summary", "disc", "dep", "time", "terms"];
  var lines = [];

  // presets
  var sel = $("qb-preset"), opts = [];
  P.packages.forEach(function (p) { opts.push({ g: "Packages (starting price)", d: p.name, price: p.price, rec: "one" }); });
  P.addons.forEach(function (a) { opts.push({ g: "Optional services", d: a, price: "", rec: "one" }); });
  P.recurring.forEach(function (r) { opts.push({ g: "Recurring services (monthly)", d: r, price: "", rec: "month" }); });
  var groups = {};
  opts.forEach(function (o, i) {
    if (!groups[o.g]) { groups[o.g] = document.createElement("optgroup"); groups[o.g].label = o.g; sel.appendChild(groups[o.g]); }
    var op = document.createElement("option"); op.value = i; op.textContent = o.d + (o.price ? " · from " + o.price : ""); groups[o.g].appendChild(op);
  });

  var num = function (v) { var n = parseFloat(String(v).replace(/[^\d.\-]/g, "")); return isNaN(n) ? 0 : n; };
  var money = function (n) {
    var c = ($("qb-cur").value || "USD").trim();
    try { return new Intl.NumberFormat("en-US", { style: "currency", currency: c }).format(n); }
    catch (e) { return n.toFixed(2) + " " + c; }
  };

  var drawLines = function () {
    var box = $("qb-lines");
    box.innerHTML = '<div class="qb-line qb-head"><span>Description</span><span>Qty</span><span>Unit price</span><span class="rc">Billing</span><span></span></div>';
    lines.forEach(function (l, i) {
      var row = document.createElement("div"); row.className = "qb-line";
      row.innerHTML = '<input aria-label="Description" value="' + esc(l.d) + '"><input aria-label="Quantity" type="number" min="0" step="1" value="' + esc(l.q) + '"><input aria-label="Unit price" inputmode="decimal" value="' + esc(l.p) + '">' +
        '<select class="rc" aria-label="Billing"><option value="one"' + (l.r === "one" ? " selected" : "") + '>One-time</option><option value="month"' + (l.r === "month" ? " selected" : "") + '>Monthly</option></select><button type="button" aria-label="Remove line">×</button>';
      var f = row.querySelectorAll("input,select");
      f[0].addEventListener("input", function () { l.d = f[0].value; preview(); });
      f[1].addEventListener("input", function () { l.q = f[1].value; preview(); });
      f[2].addEventListener("input", function () { l.p = f[2].value; preview(); });
      f[3].addEventListener("change", function () { l.r = f[3].value; preview(); });
      row.querySelector("button").addEventListener("click", function () { lines.splice(i, 1); drawLines(); preview(); });
      box.appendChild(row);
    });
  };

  var preview = function () {
    var v = {}; FIELDS.forEach(function (k) { v[k] = $("qb-" + k).value; });
    var one = lines.filter(function (l) { return l.r !== "month"; }), mon = lines.filter(function (l) { return l.r === "month"; });
    var sum = function (arr) { return arr.reduce(function (s, l) { return s + num(l.q) * num(l.p); }, 0); };
    var sub = sum(one), disc = sub * num(v.disc) / 100, taxed = (sub - disc) * num(v.tax) / 100, total = sub - disc + taxed, dep = total * num(v.dep) / 100;
    var msub = sum(mon), mtax = msub * num(v.tax) / 100;
    var rows = function (arr) { return arr.map(function (l) { return "<tr><td>" + esc(l.d) + '</td><td class="n">' + esc(l.q) + '</td><td class="n">' + money(num(l.p)) + '</td><td class="n">' + money(num(l.q) * num(l.p)) + "</td></tr>"; }).join(""); };
    var until = "";
    if (v.date) { var d = new Date(v.date + "T12:00:00"); d.setDate(d.getDate() + (parseInt(v.valid, 10) || 30)); until = d.toLocaleDateString("en-US", { year: "numeric", month: "long", day: "numeric" }); }
    var date = v.date ? new Date(v.date + "T12:00:00").toLocaleDateString("en-US", { year: "numeric", month: "long", day: "numeric" }) : "";
    $("qb-doc").innerHTML =
      '<div class="dh"><div><span class="logo">WEB-<span class="u">U</span></span><div class="muted" style="margin-top:6px">Your business. Our digital world.</div></div>' +
      '<div style="text-align:right"><h2>Proposal</h2><div><b>' + esc(v.ref) + '</b></div><div class="muted">' + esc(date) + "</div>" + (until ? '<div class="muted">Valid until ' + esc(until) + "</div>" : "") + "</div></div>" +
      '<h4>Prepared for</h4><div>' + esc(v.client) + (v.company ? "<br>" + esc(v.company) : "") + (v.email ? '<br><span class="muted">' + esc(v.email) + "</span>" : "") + "</div>" +
      (v.title ? "<h4>Project</h4><div><b>" + esc(v.title) + "</b></div>" : "") +
      (v.summary ? '<p style="margin-top:6px;white-space:pre-wrap">' + esc(v.summary) + "</p>" : "") +
      (one.length ? '<h4>Project investment</h4><table><thead><tr><th>Description</th><th class="n">Qty</th><th class="n">Unit</th><th class="n">Amount</th></tr></thead><tbody>' + rows(one) + "</tbody></table>" +
        '<table class="tot" style="margin-top:6px"><tbody><tr><td></td><td class="n" style="width:40%">Subtotal</td><td class="n" style="width:22%">' + money(sub) + "</td></tr>" +
        (disc ? '<tr><td></td><td class="n">Discount (' + num(v.disc) + '%)</td><td class="n">-' + money(disc) + "</td></tr>" : "") +
        (taxed ? '<tr><td></td><td class="n">Tax (' + num(v.tax) + '%)</td><td class="n">' + money(taxed) + "</td></tr>" : "") +
        '<tr class="g"><td></td><td class="n">Total</td><td class="n">' + money(total) + "</td></tr>" +
        (dep ? '<tr><td></td><td class="n muted">Deposit to start (' + num(v.dep) + '%)</td><td class="n muted">' + money(dep) + "</td></tr>" : "") + "</tbody></table>" : "") +
      (mon.length ? '<h4>Recurring services (monthly)</h4><table><thead><tr><th>Service</th><th class="n">Qty</th><th class="n">Unit</th><th class="n">Monthly</th></tr></thead><tbody>' + rows(mon) +
        '</tbody></table><table class="tot"><tbody><tr class="g"><td></td><td class="n">Monthly total' + (mtax ? " incl. tax" : "") + '</td><td class="n" style="width:22%">' + money(msub + mtax) + "</td></tr></tbody></table>" : "") +
      (v.time ? "<h4>Estimated timeline</h4><div>" + esc(v.time) + "</div>" : "") +
      (v.terms ? '<h4>Terms</h4><p class="muted" style="white-space:pre-wrap">' + esc(v.terms) + "</p>" : "") +
      '<div class="sig"><div>For WEB-U</div><div>Client approval, date</div></div>';
  };

  var collect = function () { var v = {}; FIELDS.forEach(function (k) { v[k] = $("qb-" + k).value; }); v.lines = lines; return v; };
  var load = function (v) {
    FIELDS.forEach(function (k) { if (v[k] != null) $("qb-" + k).value = v[k]; });
    lines = (v.lines || []).map(function (l) { return { d: l.d, q: l.q, p: l.p, r: l.r }; });
    drawLines(); preview();
  };
  var fresh = function () {
    load({ client: "", company: "", email: "", ref: newRef(), date: today(), valid: 30, cur: "USD", tax: 0, title: "", summary: "", disc: 0, dep: 50, time: "",
      terms: $("qb-terms").defaultValue, lines: [] });
  };
  var msg = function (id, t) { $(id).textContent = t; setTimeout(function () { $(id).textContent = ""; }, 3000); };

  FIELDS.forEach(function (k) { $("qb-" + k).addEventListener("input", preview); });
  $("qb-addp").addEventListener("click", function () { var o = opts[sel.value]; lines.push({ d: o.d, q: 1, p: o.price, r: o.rec }); drawLines(); preview(); });
  $("qb-add").addEventListener("click", function () { lines.push({ d: "", q: 1, p: "", r: "one" }); drawLines(); preview(); });
  $("qb-print").addEventListener("click", function () { try { window.print(); } catch (e) { msg("qb-smsg", "Printing is not available here. Open the site in a normal browser tab."); } });
  $("qb-save").addEventListener("click", function () { try { localStorage.setItem(KEY, JSON.stringify(collect())); msg("qb-smsg", "Draft saved in this browser."); } catch (e) { msg("qb-smsg", "Could not save in this browser."); } });
  $("qb-new").addEventListener("click", function () { fresh(); msg("qb-smsg", "New proposal started."); });
  $("qb-import").addEventListener("click", function () {
    var raw = $("qb-json").value.trim(); if (!raw) { msg("qb-imsg", "Paste the brief JSON first."); return; }
    try {
      var b = JSON.parse(raw), a = b.answers || {}, c = a.contact || b.lead || {};
      $("qb-client").value = c.name || ""; $("qb-company").value = c.company || ""; $("qb-email").value = c.email || "";
      var cat = a.category || "";
      $("qb-title").value = cat ? cat.replace(/\s*\(.*\)$/, "") + (c.company ? " for " + c.company : "") : "";
      var parts = [];
      if (a.business) parts.push("Business: " + a.business);
      ["requirements", "pages", "ecommerce", "integrations", "design", "timeline"].forEach(function (k) { var x = a[k]; if (x && x.length) parts.push(k.charAt(0).toUpperCase() + k.slice(1) + ": " + (Array.isArray(x) ? x.join(", ") : x)); });
      if (b.reference) parts.push("Brief reference: " + b.reference);
      $("qb-summary").value = parts.join("\n");
      if (a.timeline) $("qb-time").value = a.timeline;
      var pk = P.packages.filter(function (p) { return cat.indexOf(p.name.replace(" package", "")) === 0; })[0];
      if (pk) lines.push({ d: pk.name, q: 1, p: pk.price, r: "one" });
      (a.recurring || []).forEach(function (r) { if (P.recurring.indexOf(r) >= 0) lines.push({ d: r, q: 1, p: "", r: "month" }); });
      drawLines(); preview(); msg("qb-imsg", "Brief imported. Review prices before sending.");
    } catch (e) { msg("qb-imsg", "This is not valid brief JSON."); }
  });

  var saved = null;
  try { saved = JSON.parse(localStorage.getItem(KEY) || "null"); } catch (e) {}
  if (saved) load(saved); else fresh();
})();
