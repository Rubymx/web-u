/* WEB-U "magic" project form: one question at a time, the visitor's website builds itself live. */
(function () {
  "use strict";
  var root = document.getElementById("magic");
  var dataEl = document.getElementById("magic-data");
  if (!root || !dataEl) return;
  var D = JSON.parse(dataEl.textContent);
  var T = D.t, F = T.final;
  var C = window.WEBU_CONFIG || {};
  var KEY = "webu-magic-" + D.lang;
  var ORDER = ["name", "type", "goal", "color", "pack", "extras", "when"];

  var S = { step: 0, name: "", type: "", goal: "", color: "yellow", pack: "", extras: [], when: "" };
  try { var saved = JSON.parse(sessionStorage.getItem(KEY) || "null"); if (saved && typeof saved.step === "number") S = Object.assign(S, saved); } catch (e) {}
  var save = function () { try { sessionStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} };

  /* ---------- helpers ---------- */
  var el = function (tag, cls, html) { var n = document.createElement(tag); if (cls) n.className = cls; if (html != null) n.innerHTML = html; return n; };
  var esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); };
  var fill = function (s, o) { return String(s).replace(/\{(\w+)\}/g, function (_, k) { return o[k] != null ? o[k] : ""; }); };
  var bizName = function () { return S.name.trim() || T.steps.name.ph; };
  var slug = function (s) { return (s.normalize ? s.normalize("NFD").replace(/[\u0300-\u036f]/g, "") : s).toLowerCase().replace(/[^a-z0-9]+/g, "").slice(0, 24) || "yourbusiness"; };
  var hex = function () { for (var i = 0; i < D.colors.length; i++) if (D.colors[i][0] === S.color) return D.colors[i][1]; return "#F4CC28"; };
  var ink = function (h) {
    var r = parseInt(h.substr(1, 2), 16), g = parseInt(h.substr(3, 2), 16), b = parseInt(h.substr(5, 2), 16);
    return (0.299 * r + 0.587 * g + 0.114 * b) > 150 ? "#1b1b1b" : "#ffffff";
  };
  var pack = function () { for (var i = 0; i < D.packs.length; i++) if (D.packs[i].k === S.pack) return D.packs[i]; return null; };
  var ICONS = {
    restaurant: '<path d="M7 3v8a3 3 0 0 0 3 3v7M10 3v6M13 3v8a3 3 0 0 1-3 3M18 3c-2 2-2 6 0 8v10"/>',
    shop: '<path d="M5 8h14l-1 12H6L5 8zM9 8V6a3 3 0 0 1 6 0v2"/>',
    pro: '<path d="M4 8h16v11H4zM9 8V5h6v3M4 13h16"/>',
    beauty: '<path d="M12 3l2.2 5.6L20 9l-4.5 3.8L17 19l-5-3.2L7 19l1.5-6.2L4 9l5.8-.4z"/>',
    build: '<path d="M3 21h18M5 21V10l7-6 7 6v11M9 21v-6h6v6"/>',
    realty: '<path d="M3 11l9-8 9 8M5 9v12h14V9M10 21v-5h4v5"/>',
    other: '<circle cx="12" cy="12" r="8"/><path d="M12 8v4l3 2"/>'
  };
  var svg = function (k) { return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + (ICONS[k] || ICONS.other) + "</svg>"; };

  /* ---------- layout ---------- */
  root.innerHTML = "";
  var left = el("div", "mg-q"), right = el("div", "mg-view");
  root.appendChild(left); root.appendChild(right);
  var mock = el("div", "mk"); right.appendChild(mock);

  /* ---------- live mockup ---------- */
  var last = {};
  var renderMock = function () {
    var ty = T.types[S.type] || T.types.other, acc = hex(), fg = ink(acc), p = pack();
    var name = esc(bizName());
    var cta = S.goal ? T.goals[S.goal].b : T.goals.quote.b;
    var nLinks = { landing: 0, starter: 4, business: 5, ecommerce: 4, premium: 5 }[S.pack];
    if (nLinks == null) nLinks = 3;
    var links = T.links.slice(1, 1 + nLinks);
    if (S.pack === "ecommerce" && links.indexOf(T.shop) < 0) links[links.length - 1] = T.shop;
    var shopMode = S.pack === "ecommerce" || S.goal === "buy";
    var cards = ty.cards.map(function (c, i) {
      return '<div class="mk-card"><div class="mk-thumb" style="opacity:' + (1 - i * 0.18) + '">' + svg(S.type || "other") + "</div><b>" + esc(c) + "</b>" +
        (shopMode ? '<span class="mk-price">' + (D.lang === "fr" ? (29 + i * 10) + "\u00a0$" : "$" + (29 + i * 10)) + "</span>" : "<i></i><i></i>") + "</div>";
    }).join("");
    var has = function (x) { return S.extras.indexOf(x) >= 0; };
    var html =
      '<div class="mk-bar"><i></i><i></i><i></i><span class="mk-url">www.' + esc(slug(bizName())) + '.com</span></div>' +
      '<div class="mk-site" style="--acc:' + acc + ';--fg:' + fg + '">' +
      '<div class="mk-nav"><b class="mk-logo" data-k="name"><span class="mk-dot"></span>' + name + "</b>" +
      '<span class="mk-links">' + links.map(function (l) { return "<span>" + esc(l) + "</span>"; }).join("") + "</span>" +
      (has("langs") ? '<span class="mk-lang" data-k="extras">' + esc(T.langs) + "</span>" : "") +
      (shopMode ? '<span class="mk-cart" data-k="pack">' + esc(T.cart) + " (0)</span>" : "") + "</div>" +
      '<div class="mk-hero"><div class="mk-copy"><h4 data-k="type">' + esc(fill(ty.h, { name: bizName() })) + "</h4><p>" + esc(ty.s) + "</p>" +
      '<span class="mk-cta" data-k="goal">' + esc(cta) + "</span>" +
      (has("booking") && S.goal !== "book" ? '<span class="mk-chip" data-k="extras">' + esc(T.booking) + "</span>" : "") + "</div>" +
      '<div class="mk-pic" data-k="color"><div class="mk-sun"></div>' + svg(S.type || "other") + "</div></div>" +
      '<div class="mk-row" data-k="pack">' + cards + "</div>" +
      (has("google") ? '<div class="mk-g" data-k="extras"><b>★★★★★</b> ' + esc(T.google) + "</div>" : "") +
      '<div class="mk-foot"><span>' + name + "</span><span>© " + new Date().getFullYear() + "</span></div></div>";
    mock.innerHTML = html;
    if (S.pack === "landing") { var row = mock.querySelector(".mk-row"); if (row) row.innerHTML = '<div class="mk-band">' + esc(ty.s) + '</div>'; }
    // pop what just changed
    var now = { name: S.name, type: S.type, goal: S.goal, color: S.color, pack: S.pack, extras: S.extras.join() };
    Object.keys(now).forEach(function (k) {
      if (last[k] !== undefined && last[k] !== now[k]) mock.querySelectorAll('[data-k="' + k + '"]').forEach(function (n) { n.classList.add("pop"); });
    });
    last = now;
  };

  /* ---------- companion ---------- */
  var pet = function (key, text) {
    var w = el("div", "mg-pet");
    w.innerHTML = '<img src="' + D.pets[key] + '" alt="" width="64" height="80"><p>' + esc(text) + "</p>";
    return w;
  };

  /* ---------- choice buttons ---------- */
  var choices = function (items, cur, multi, onPick) {
    var g = el("div", "mg-opts" + (multi ? " multi" : ""));
    g.setAttribute("role", multi ? "group" : "radiogroup");
    items.forEach(function (it) {
      var b = el("button", "mg-opt" + (it.cls ? " " + it.cls : ""), it.html);
      b.type = "button";
      var on = multi ? cur.indexOf(it.k) >= 0 : cur === it.k;
      b.setAttribute(multi ? "aria-pressed" : "aria-checked", on ? "true" : "false");
      if (!multi) b.setAttribute("role", "radio");
      if (on) b.classList.add("on");
      b.addEventListener("click", function () { onPick(it.k, b); });
      g.appendChild(b);
    });
    return g;
  };

  /* ---------- steps ---------- */
  var go = function (n) { S.step = n; save(); render(); var top = root.getBoundingClientRect().top + window.scrollY - 90; if (window.scrollY > top) window.scrollTo({ top: top, behavior: "smooth" }); };
  var nextBtn = function (enabled, label) {
    var b = el("button", "btn btn-y mg-next", esc(label || T.next) + ' <span aria-hidden="true">→</span>');
    b.type = "button"; b.disabled = !enabled;
    b.addEventListener("click", function () { go(S.step + 1); });
    return b;
  };

  var render = function () {
    renderMock();
    left.innerHTML = "";
    if (S.step >= ORDER.length) { renderFinal(); return; }
    root.classList.remove("done");
    var key = ORDER[S.step], Q = T.steps[key];
    var head = el("div", "mg-head");
    head.innerHTML = '<span class="mg-count">' + esc(T.step) + " " + (S.step + 1) + " " + esc(T.of) + " " + ORDER.length + '</span><div class="mg-prog"><i style="width:' + Math.round((S.step + 1) / (ORDER.length + 1) * 100) + '%"></i></div>';
    left.appendChild(head);
    left.appendChild(pet(Q.pet, Q.say));
    var h = el("h2", "mg-title", esc(Q.q)); h.tabIndex = -1; left.appendChild(h);
    if (Q.hint) left.appendChild(el("p", "mg-hint", esc(Q.hint)));
    var nav = el("div", "mg-nav");
    var autoNext = function () { setTimeout(function () { go(S.step + 1); }, 260); };

    if (key === "name") {
      var inp = el("input", "mg-input"); inp.type = "text"; inp.placeholder = Q.ph; inp.value = S.name; inp.maxLength = 40;
      inp.setAttribute("aria-label", Q.q); inp.autocomplete = "organization";
      var nb = nextBtn(!!S.name.trim());
      inp.addEventListener("input", function () { S.name = inp.value; save(); renderMock(); nb.disabled = !S.name.trim(); });
      inp.addEventListener("keydown", function (e) { if (e.key === "Enter" && S.name.trim()) go(1); });
      left.appendChild(inp); nav.appendChild(nb);
      setTimeout(function () { inp.focus({ preventScroll: true }); }, 50);
    } else if (key === "type") {
      left.appendChild(choices(Object.keys(T.types).map(function (k) { return { k: k, html: '<span class="mg-ic">' + svg(k) + "</span>" + esc(T.types[k].l) }; }), S.type, false,
        function (k) { S.type = k; save(); render(); autoNext(); }));
    } else if (key === "goal") {
      left.appendChild(choices(Object.keys(T.goals).map(function (k) { return { k: k, html: esc(T.goals[k].l) }; }), S.goal, false,
        function (k) { S.goal = k; save(); render(); autoNext(); }));
    } else if (key === "color") {
      left.appendChild(choices(D.colors.map(function (c) { return { k: c[0], cls: "sw", html: '<span class="mg-sw" style="background:' + c[1] + '"></span>' + esc(T.colors[c[0]]) }; }), S.color, false,
        function (k) { S.color = k; save(); render(); }));
      nav.appendChild(nextBtn(true));
    } else if (key === "pack") {
      left.appendChild(choices(D.packs.map(function (p) { return { k: p.k, html: "<b>" + esc(p.l) + "</b><small>" + esc(p.pl) + "</small>" }; }), S.pack, false,
        function (k) { S.pack = k; save(); render(); autoNext(); }));
    } else if (key === "extras") {
      left.appendChild(choices(Object.keys(T.extras).map(function (k) { return { k: k, html: esc(T.extras[k]) }; }), S.extras, true,
        function (k) { var i = S.extras.indexOf(k); if (i >= 0) S.extras.splice(i, 1); else S.extras.push(k); save(); render(); }));
      nav.appendChild(nextBtn(true, S.extras.length ? T.next : T.skip));
    } else if (key === "when") {
      left.appendChild(choices(Object.keys(T.when).map(function (k) { return { k: k, html: esc(T.when[k]) }; }), S.when, false,
        function (k) { S.when = k; save(); render(); autoNext(); }));
    }
    if (S.step > 0) {
      var bb = el("button", "mg-back", '<span aria-hidden="true">←</span> ' + esc(T.back)); bb.type = "button";
      bb.addEventListener("click", function () { go(S.step - 1); });
      nav.insertBefore(bb, nav.firstChild);
    }
    left.appendChild(nav);
    if (S.step > 0) h.focus({ preventScroll: true });
  };

  /* ---------- summary text ---------- */
  var summary = function (c) {
    var p = pack(), ty = T.types[S.type];
    var lines = [
      fill(F.subject, { name: bizName() }),
      "",
      F.fname + ": " + c.first, F.femail + ": " + c.email, (c.phone ? F.fphone.replace(/\s*\(.*\)/, "") + ": " + c.phone : ""),
      "",
      T.steps.name.q + " " + bizName(),
      T.steps.type.q + " " + (ty ? ty.l : "-"),
      T.steps.goal.q + " " + (S.goal ? T.goals[S.goal].l : "-"),
      T.steps.color.q + " " + T.colors[S.color],
      T.steps.pack.q + " " + (p ? p.l + " (" + p.pl + ")" : "-"),
      T.steps.extras.q + " " + (S.extras.length ? S.extras.map(function (x) { return T.extras[x]; }).join(", ") : "-"),
      T.steps.when.q + " " + (S.when ? T.when[S.when] : "-"),
      (c.msg ? "\n" + F.fmsg.replace(/\s*\(.*\)/, "") + ":\n" + c.msg : ""),
      "", "Langue / Language: " + D.lang + " · " + location.href.split("#")[0]
    ];
    return lines.filter(function (l, i, a) { return !(l === "" && a[i - 1] === ""); }).join("\n").replace(/\n{3,}/g, "\n\n");
  };

  /* ---------- final screen ---------- */
  var renderFinal = function () {
    root.classList.add("done");
    var p = pack();
    var wrap = el("div", "mg-final");
    wrap.appendChild(pet("elephant", F.pet));
    var h = el("h2", "mg-title", esc(fill(F.h, { name: bizName() }))); h.tabIndex = -1; wrap.appendChild(h);
    wrap.appendChild(el("p", "mg-hint", esc(F.lead)));
    if (p) {
      var est = el("div", "mg-est");
      est.innerHTML = "<small>" + esc(F.est) + " · " + esc(p.l) + "</small><b>" + esc(p.p) + "</b>" +
        ((p.k === "landing" || p.k === "starter") ? '<p class="mg-week">' + esc(F.week) + "</p>" : "") +
        (S.extras.length ? "<p>" + esc(F.extras) + "</p>" : "") + '<p class="mg-small">' + esc(F.estnote) + "</p>";
      wrap.appendChild(est);
    }
    var form = el("form", "mg-form"); form.noValidate = true;
    form.innerHTML = "<h3>" + esc(F.form) + "</h3>" +
      '<label><span>' + esc(F.fname) + '</span><input name="first" autocomplete="given-name" required></label>' +
      '<label><span>' + esc(F.femail) + '</span><input name="email" type="email" autocomplete="email" required></label>' +
      '<label><span>' + esc(F.fphone) + '</span><input name="phone" type="tel" autocomplete="tel"></label>' +
      '<label class="full"><span>' + esc(F.fmsg) + '</span><textarea name="msg" rows="3"></textarea></label>' +
      '<input type="text" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">' +
      '<label class="chk full"><input type="checkbox" name="consent" required> <span>' + esc(F.consent) + ' <a href="' + D.privacy + '">' + esc(F.privacy) + "</a>.</span></label>" +
      '<div class="full mg-sendrow"><button class="btn btn-y" type="submit">' + esc(F.send) + ' <span aria-hidden="true">→</span></button>' +
      '<button class="mg-back" type="button" data-edit>' + esc(F.edit) + "</button></div><div class=\"full\" data-out aria-live=\"polite\"></div>";
    wrap.appendChild(form);
    left.appendChild(wrap);
    form.querySelector("[data-edit]").addEventListener("click", function () { go(0); });
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var c = { first: form.first.value.trim(), email: form.email.value.trim(), phone: form.phone.value.trim(), msg: form.msg.value.trim() };
      var bad = null;
      form.querySelectorAll(".err").forEach(function (n) { n.remove(); });
      var err = function (f, m) { var s = el("small", "err", esc(m)); (f.type === "checkbox" ? f.closest("label") : f.parentNode).appendChild(s); if (!bad) bad = f; };
      if (!c.first) err(form.first, F.req);
      if (!c.email) err(form.email, F.req); else if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(c.email)) err(form.email, F.bad);
      if (!form.consent.checked) err(form.consent, F.agree);
      if (bad) { bad.focus(); return; }
      if (form.botcheck.value) return;
      var text = summary(c), subject = fill(F.subject, { name: bizName() });
      var out = form.querySelector("[data-out]"), btn = form.querySelector("[type=submit]");
      var payload = { subject: subject, from_name: c.first + " (" + bizName() + ")", name: c.first, email: c.email, phone: c.phone, business: bizName(),
        type: S.type, goal: S.goal, color: S.color, package: S.pack, extras: S.extras.join(", "), launch: S.when, message: text, language: D.lang, botcheck: "" };
      if (C.formKey) payload.access_key = C.formKey;
      var done = function (ok, configured) {
        btn.disabled = false; btn.innerHTML = esc(F.send) + ' <span aria-hidden="true">→</span>';
        out.innerHTML = "";
        if (ok) {
          out.appendChild(el("p", "note ok", esc(fill(F.ok, { first: c.first, email: c.email }))));
          form.querySelectorAll("input,textarea,button").forEach(function (n) { if (!n.closest("[data-out]")) n.disabled = true; });
          try { sessionStorage.removeItem(KEY); } catch (e2) {}
          if (window.gtag) window.gtag("event", "generate_lead", { form: "magic", package: S.pack });
          return;
        }
        out.appendChild(el("p", "note " + (configured ? "bad" : "info"), esc(configured ? F.fail : F.off)));
        var row = el("div", "cta-row");
        if (C.email) {
          var a = el("a", "btn btn-y btn-sm", esc(F.mail));
          a.href = "mailto:" + C.email + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(text.slice(0, 1800));
          row.appendChild(a);
        }
        var cp = el("button", "btn btn-d btn-sm", esc(F.copy)); cp.type = "button";
        cp.addEventListener("click", function () {
          var ok2 = function () { cp.textContent = F.copied; };
          if (navigator.clipboard) navigator.clipboard.writeText(text).then(ok2, ok2); else ok2();
        });
        row.appendChild(cp); out.appendChild(row);
      };
      if (!C.formEndpoint) { done(false, false); return; }
      btn.disabled = true; btn.textContent = F.sending;
      fetch(C.formEndpoint, { method: "POST", headers: { "Content-Type": "application/json", "Accept": "application/json" }, body: JSON.stringify(payload) })
        .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return r.ok && j.success !== false; }); })
        .then(function (ok) { done(ok, true); }, function () { done(false, true); });
    });
    h.focus({ preventScroll: true });
  };

  render();
})();
