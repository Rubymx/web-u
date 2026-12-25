/* WEB-U detailed questionnaire: one question at a time, sent to clients who want to go ahead. */
(function () {
  "use strict";
  var root = document.getElementById("quest");
  var dataEl = document.getElementById("quest-data");
  if (!root || !dataEl) return;
  var D = JSON.parse(dataEl.textContent);
  var T = D.t, F = T.final, Z = T.zero, ALL = T.steps, STEPS = ALL;
  var C = window.WEBU_CONFIG || {};
  var KEY = "webu-quest-" + D.lang;
  var params = new URLSearchParams(location.search);

  var S = { step: 0, a: {}, f: {} };
  try { var saved = JSON.parse(sessionStorage.getItem(KEY) || "null"); if (saved && typeof saved.step === "number") S = saved; } catch (e) {}
  if (params.get("n") && !S.f.biz) S.f.biz = params.get("n").slice(0, 80);
  if (params.get("e") && !S.f.email) S.f.email = params.get("e").slice(0, 120);
  var save = function () { try { sessionStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} };

  var el = function (tag, cls, html) { var n = document.createElement(tag); if (cls) n.className = cls; if (html != null) n.innerHTML = html; return n; };
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); };
  var fill = function (s, o) { return String(s).replace(/\{(\w+)\}/g, function (_, k) { return o[k] != null ? o[k] : ""; }); };
  var emailOk = function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v); };
  var total = STEPS.length + 1;
  // "Nothing in place" shortcut: skip the questions about what the client already has.
  var setZero = function (on) {
    S.zero = !!on;
    STEPS = S.zero ? ALL.filter(function (st) { return !st.skip0; }) : ALL;
    total = STEPS.length + 1;
  };
  setZero(S.zero);
  var sparkle = function (from) {
    if (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    var r = from.getBoundingClientRect();
    for (var i = 0; i < 16; i++) {
      var p = el("i", "mg-spark"), a = Math.random() * Math.PI * 2, d = 60 + Math.random() * 110;
      p.style.left = (r.left + r.width * (0.2 + Math.random() * 0.6)) + "px"; p.style.top = (r.top + r.height / 2) + "px";
      p.style.setProperty("--dx", Math.cos(a) * d + "px"); p.style.setProperty("--dy", Math.sin(a) * d + "px");
      p.style.animationDelay = (Math.random() * 120) + "ms";
      document.body.appendChild(p);
      setTimeout(function (n) { n.remove(); }.bind(null, p), 1000);
    }
  };

  root.innerHTML = "";
  var card = el("div", "mg-q");
  root.appendChild(card);

  var go = function (n) {
    S.step = n; save(); render();
    var top = root.getBoundingClientRect().top + window.scrollY - 100;
    if (window.scrollY > top) window.scrollTo({ top: top, behavior: "smooth" });
  };
  var header = function (say, pet, q) {
    var head = el("div", "mg-head");
    head.innerHTML = '<span class="mg-count">' + esc(T.step) + " " + (S.step + 1) + " " + esc(T.of) + " " + total +
      '</span><div class="mg-prog"><i style="width:' + Math.round((S.step + 1) / total * 100) + '%"></i></div>';
    card.appendChild(head);
    if (say) { var p = el("div", "mg-pet"); p.innerHTML = '<img src="' + D.pets[pet] + '" alt="" width="64" height="80"><p>' + esc(say) + "</p>"; card.appendChild(p); }
    var h = el("h2", "mg-title", esc(q)); h.tabIndex = -1; card.appendChild(h);
    return h;
  };
  var input = function (name, label, type, ph) {
    var l = el("label", "mg-field");
    l.innerHTML = "<span>" + esc(label) + "</span>";
    var i = el("input"); i.name = name; i.type = type || "text"; if (ph) i.placeholder = ph; i.value = S.f[name] || "";
    if (type === "email") i.autocomplete = "email"; if (type === "tel") i.autocomplete = "tel";
    i.addEventListener("input", function () { S.f[name] = i.value; save(); });
    l.appendChild(i);
    return l;
  };
  var backBtn = function (nav) {
    if (S.step === 0) return;
    var bb = el("button", "mg-back", '<span aria-hidden="true">←</span> ' + esc(T.back)); bb.type = "button";
    bb.addEventListener("click", function () { go(S.step - 1); });
    nav.insertBefore(bb, nav.firstChild);
  };
  var nextBtn = function (nav, onClick) {
    var b = el("button", "btn btn-y mg-next", esc(T.next) + ' <span aria-hidden="true">→</span>'); b.type = "button";
    b.addEventListener("click", onClick || function () { go(S.step + 1); });
    nav.appendChild(b);
    return b;
  };

  var render = function () {
    card.innerHTML = "";
    if (S.step >= STEPS.length) { renderFinal(); return; }
    var st = STEPS[S.step];
    if (Z && S.step === 0) {
      if (!S.zero) {
        var zb = el("button", "mg-zero", '<span class="mg-zero-w" aria-hidden="true">✦</span><span><b>' + esc(Z.btn) + "</b><small>" + esc(Z.small) + "</small></span>");
        zb.type = "button";
        zb.addEventListener("click", function () { sparkle(zb); setZero(true); save(); render(); });
        card.appendChild(zb);
      } else {
        var zo = el("div", "mg-zero-on", "<p>✦ " + esc(Z.on) + "</p>");
        var ub = el("button", "mg-back", esc(Z.undo)); ub.type = "button";
        ub.addEventListener("click", function () { setZero(false); save(); render(); });
        zo.appendChild(ub); card.appendChild(zo);
      }
    }
    var h = header(st.say, st.pet, st.q);
    var nav = el("div", "mg-nav");
    var extra = el("div", "mg-extra");

    if (st.fields) {
      var box = el("div", "mg-fields");
      st.fields.forEach(function (f) { box.appendChild(input(f[0], f[1] + " (" + T.optional + ")", f[2])); });
      card.appendChild(box);
      nextBtn(nav);
    } else if (st.multi) {
      var mg = el("div", "mg-opts mg-multi"); mg.setAttribute("role", "group"); mg.setAttribute("aria-label", st.q);
      if (!Array.isArray(S.a[st.key])) S.a[st.key] = [];
      var sel = S.a[st.key];
      if (st.hint) card.appendChild(el("p", "mg-hint", esc(st.hint)));
      st.opts.forEach(function (o) {
        var ic = st.icons && D.icons && D.icons[st.icons[o[0]]] ? '<span class="mg-ic">' + D.icons[st.icons[o[0]]] + "</span>" : "";
        var b = el("button", "mg-opt" + (sel.indexOf(o[0]) >= 0 ? " on" : ""), '<i class="mg-box" aria-hidden="true"></i>' + ic + "<span>" + esc(o[1]) + "</span>");
        b.type = "button"; b.setAttribute("aria-pressed", sel.indexOf(o[0]) >= 0 ? "true" : "false"); b.dataset.k = o[0];
        b.addEventListener("click", function () {
          var i = sel.indexOf(o[0]);
          if (i >= 0) sel.splice(i, 1);
          else {
            if (o[0] === st.exclusive) sel.length = 0;
            else { var j = sel.indexOf(st.exclusive); if (j >= 0) sel.splice(j, 1); }
            sel.push(o[0]);
          }
          save();
          mg.querySelectorAll(".mg-opt").forEach(function (x) { var on = sel.indexOf(x.dataset.k) >= 0; x.classList.toggle("on", on); x.setAttribute("aria-pressed", on ? "true" : "false"); });
        });
        mg.appendChild(b);
      });
      card.appendChild(mg);
      nextBtn(nav);
    } else {
      var g = el("div", "mg-opts"); g.setAttribute("role", "radiogroup"); g.setAttribute("aria-label", st.q);
      var showExtra = function (o) {
        extra.innerHTML = "";
        var field = o && o[2], note = o && st.notes && st.notes[o[0]];
        if (note) extra.appendChild(el("p", "mg-note", esc(note)));
        if (field) {
          var l = input(field, T.fieldlabels[field] + " (" + T.optional + ")", field.indexOf("url") >= 0 ? "url" : "text", T.ph[field]);
          extra.appendChild(l);
          setTimeout(function () { l.querySelector("input").focus({ preventScroll: true }); }, 30);
        }
        nav.querySelectorAll(".mg-next").forEach(function (n) { n.remove(); });
        if (field || note) nextBtn(nav);
      };
      st.opts.forEach(function (o) {
        var on = S.a[st.key] === o[0];
        var b = el("button", "mg-opt" + (on ? " on" : ""), esc(o[1]));
        b.type = "button"; b.setAttribute("role", "radio"); b.setAttribute("aria-checked", on ? "true" : "false");
        b.addEventListener("click", function () {
          S.a[st.key] = o[0]; save();
          g.querySelectorAll(".mg-opt").forEach(function (x) { x.classList.remove("on"); x.setAttribute("aria-checked", "false"); });
          b.classList.add("on"); b.setAttribute("aria-checked", "true");
          if (o[2] || (st.notes && st.notes[o[0]])) showExtra(o);
          else { extra.innerHTML = ""; setTimeout(function () { go(S.step + 1); }, 220); }
        });
        g.appendChild(b);
      });
      card.appendChild(g);
      card.appendChild(extra);
      var cur = st.opts.filter(function (o) { return o[0] === S.a[st.key]; })[0];
      if (cur && (cur[2] || (st.notes && st.notes[cur[0]]))) showExtra(cur);
      else if (cur) nextBtn(nav);
    }
    backBtn(nav);
    card.appendChild(nav);
    if (S.step > 0) h.focus({ preventScroll: true });
  };

  var summary = function () {
    var lines = [subj(), ""];
    if (S.zero) lines.push(Z.tag, "");
    STEPS.forEach(function (st) {
      if (st.fields) { st.fields.forEach(function (f) { lines.push(f[1] + ": " + (S.f[f[0]] || "-")); }); return; }
      if (st.multi) {
        var picked = st.opts.filter(function (x) { return (S.a[st.key] || []).indexOf(x[0]) >= 0; }).map(function (x) { return x[1]; });
        lines.push(st.q + " " + (picked.length ? picked.join(", ") : "-")); return;
      }
      var o = st.opts.filter(function (x) { return x[0] === S.a[st.key]; })[0];
      lines.push(st.q + " " + (o ? o[1] : "-") + (o && o[2] && S.f[o[2]] ? " (" + S.f[o[2]] + ")" : ""));
    });
    lines.push("", F.biz + ": " + (S.f.biz || "-"), F.email + ": " + (S.f.email || "-"));
    if (S.f.files) lines.push(F.files + ": " + S.f.files);
    if (S.f.msg) lines.push("", F.msg, S.f.msg);
    lines.push("", D.lang.toUpperCase() + " · " + location.href.split("?")[0]);
    return lines.join("\n");
  };

  var subj = function () { return fill(F.subject, { name: S.f.biz || "" }) + (S.zero ? " · " + Z.tag : ""); };

  var renderFinal = function () {
    header(F.say, "door", F.q);
    var form = el("form", "mg-form"); form.noValidate = true;
    var add = function (n) { form.appendChild(n); return n; };
    var biz = add(input("biz", F.biz, "text")); biz.classList.add("full");
    var em = add(input("email", F.email, "email")); em.classList.add("full");
    var fl = add(input("files", F.files + " (" + T.optional + ")", "url")); fl.classList.add("full");
    var ml = el("label", "mg-field full"); ml.innerHTML = "<span>" + esc(F.msg + " (" + T.optional + ")") + "</span>";
    var ta = el("textarea"); ta.name = "msg"; ta.rows = 3; ta.value = S.f.msg || ""; ta.addEventListener("input", function () { S.f.msg = ta.value; save(); });
    ml.appendChild(ta); add(ml);
    form.insertAdjacentHTML("beforeend",
      '<input type="text" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">' +
      '<label class="chk full"><input type="checkbox" name="consent" required> <span>' + esc(F.consent) + ' <a href="' + D.privacy + '">' + esc(F.privacy) + "</a>.</span></label>" +
      '<div class="full mg-sendrow"><button class="btn btn-y" type="submit">' + esc(F.send) + ' <span aria-hidden="true">→</span></button></div>' +
      '<div class="full" data-out aria-live="polite"></div>');
    card.appendChild(form);
    var nav = el("div", "mg-nav"); backBtn(nav); card.appendChild(nav);

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      form.querySelectorAll(".err").forEach(function (n) { n.remove(); });
      var bad = null;
      var err = function (f, m) { (f.type === "checkbox" ? f.closest("label") : f.parentNode).appendChild(el("small", "err", esc(m))); if (!bad) bad = f; };
      if (!(S.f.biz || "").trim()) err(form.biz, F.req);
      var mail = (S.f.email || "").trim();
      if (!mail) err(form.email, F.req); else if (!emailOk(mail)) err(form.email, F.bad);
      if (!form.consent.checked) err(form.consent, F.agree);
      if (bad) { bad.focus(); return; }
      if (form.botcheck.value) return;
      var text = summary(), subject = subj();
      var out = form.querySelector("[data-out]"), btn = form.querySelector("[type=submit]");
      var payload = { subject: subject, from_name: S.f.biz, email: mail, business: S.f.biz, message: text, language: D.lang, botcheck: "" };
      if (S.zero) payload.start = Z.tag;
      var live = STEPS.map(function (st) { return st.key; });
      Object.keys(S.a).filter(function (k) { return live.indexOf(k) >= 0; }).forEach(function (k) { payload[k] = Array.isArray(S.a[k]) ? S.a[k].join(", ") : S.a[k]; });
      ["domain_name", "facebook_url", "gbp_url", "biz_phone", "biz_email", "files"].forEach(function (k) { if (S.f[k]) payload[k] = S.f[k]; });
      if (C.formKey) payload.access_key = C.formKey;
      var done = function (ok, configured) {
        btn.disabled = false; btn.innerHTML = esc(F.send) + ' <span aria-hidden="true">→</span>';
        out.innerHTML = "";
        if (ok) {
          out.appendChild(el("p", "note ok", esc(fill(F.ok, { name: S.f.biz, email: mail }))));
          form.querySelectorAll("input,textarea,button").forEach(function (n) { n.disabled = true; });
          try { sessionStorage.removeItem(KEY); } catch (e2) {}
          return;
        }
        out.appendChild(el("p", "note " + (configured ? "bad" : "info"), esc(configured ? F.fail : F.off)));
        var row = el("div", "cta-row");
        if (C.email) {
          var a = el("a", "btn btn-y btn-sm", esc(F.mail));
          a.href = "mailto:" + C.email + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(text);
          row.appendChild(a);
        }
        var cp = el("button", "btn btn-d btn-sm", esc(F.copy)); cp.type = "button";
        cp.addEventListener("click", function () { var k = function () { cp.textContent = F.copied; }; if (navigator.clipboard) navigator.clipboard.writeText(text).then(k, k); else k(); });
        row.appendChild(cp); out.appendChild(row);
      };
      if (!C.formEndpoint) { done(false, false); return; }
      btn.disabled = true; btn.textContent = F.sending;
      fetch(C.formEndpoint, { method: "POST", headers: { "Content-Type": "application/json", "Accept": "application/json" }, body: JSON.stringify(payload) })
        .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return r.ok && j.success !== false; }); })
        .then(function (ok) { done(ok, true); }, function () { done(false, true); });
    });
  };

  render();
})();
