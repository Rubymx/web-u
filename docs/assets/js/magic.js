/* WEB-U short project form: 5 quick questions, one at a time, answer by email. */
(function () {
  "use strict";
  var root = document.getElementById("magic");
  var dataEl = document.getElementById("magic-data");
  if (!root || !dataEl) return;
  var D = JSON.parse(dataEl.textContent);
  var T = D.t;
  var C = window.WEBU_CONFIG || {};
  var KEY = "webu-form-" + D.lang;
  var ORDER = ["name", "google", "social", "need", "email"];

  var S = { step: 0, name: "", google: "", social: "", need: "" };
  try { var saved = JSON.parse(sessionStorage.getItem(KEY) || "null"); if (saved && typeof saved.step === "number") S = Object.assign(S, saved); } catch (e) {}
  var save = function () { try { sessionStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} };

  var el = function (tag, cls, html) { var n = document.createElement(tag); if (cls) n.className = cls; if (html != null) n.innerHTML = html; return n; };
  var esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); };
  var fill = function (s, o) { return String(s).replace(/\{(\w+)\}/g, function (_, k) { return o[k] != null ? o[k] : ""; }); };
  var biz = function () { return S.name.trim(); };

  root.innerHTML = "";
  var card = el("div", "mg-q");
  root.appendChild(card);

  var go = function (n) {
    S.step = n; save(); render();
    var top = root.getBoundingClientRect().top + window.scrollY - 100;
    if (window.scrollY > top) window.scrollTo({ top: top, behavior: "smooth" });
  };

  var render = function () {
    card.innerHTML = "";
    var key = ORDER[S.step], Q = T.steps[key];
    var head = el("div", "mg-head");
    head.innerHTML = '<span class="mg-count">' + esc(T.step) + " " + (S.step + 1) + " " + esc(T.of) + " " + ORDER.length +
      '</span><div class="mg-prog"><i style="width:' + Math.round((S.step + 1) / ORDER.length * 100) + '%"></i></div>';
    card.appendChild(head);
    var pet = el("div", "mg-pet");
    pet.innerHTML = '<img src="' + D.pets[Q.pet] + '" alt="" width="64" height="80"><p>' + esc(Q.say) + "</p>";
    card.appendChild(pet);
    var h = el("h2", "mg-title", esc(Q.q)); h.tabIndex = -1; card.appendChild(h);
    var nav = el("div", "mg-nav");

    if (key === "name") {
      var inp = el("input", "mg-input"); inp.type = "text"; inp.placeholder = Q.ph; inp.value = S.name; inp.maxLength = 60;
      inp.setAttribute("aria-label", Q.q); inp.autocomplete = "organization";
      var nb = el("button", "btn btn-y mg-next", esc(T.next) + ' <span aria-hidden="true">→</span>'); nb.type = "button"; nb.disabled = !biz();
      inp.addEventListener("input", function () { S.name = inp.value; save(); nb.disabled = !biz(); });
      inp.addEventListener("keydown", function (e) { if (e.key === "Enter" && biz()) go(1); });
      nb.addEventListener("click", function () { if (biz()) go(1); });
      card.appendChild(inp); nav.appendChild(nb);
      setTimeout(function () { inp.focus({ preventScroll: true }); }, 50);
    } else if (key === "email") {
      renderEmail();
    } else {
      var g = el("div", "mg-opts"); g.setAttribute("role", "radiogroup"); g.setAttribute("aria-label", Q.q);
      Object.keys(Q.opts).forEach(function (k) {
        var b = el("button", "mg-opt" + (S[key] === k ? " on" : ""), esc(Q.opts[k]));
        b.type = "button"; b.setAttribute("role", "radio"); b.setAttribute("aria-checked", S[key] === k ? "true" : "false");
        b.addEventListener("click", function () {
          S[key] = k; save();
          g.querySelectorAll(".mg-opt").forEach(function (x) { x.classList.remove("on"); x.setAttribute("aria-checked", "false"); });
          b.classList.add("on"); b.setAttribute("aria-checked", "true");
          setTimeout(function () { go(S.step + 1); }, 220);
        });
        g.appendChild(b);
      });
      card.appendChild(g);
    }
    if (S.step > 0) {
      var bb = el("button", "mg-back", '<span aria-hidden="true">←</span> ' + esc(T.back)); bb.type = "button";
      bb.addEventListener("click", function () { go(S.step - 1); });
      nav.insertBefore(bb, nav.firstChild);
    }
    if (nav.childNodes.length) card.appendChild(nav);
    if (S.step > 0 && key !== "email") h.focus({ preventScroll: true });
  };

  // ?for=google comes from a "Order yours" button (blog): tell Ruby what the visitor wants.
  var WANT = { google: { fr: "Fiche Google", en: "Google Business Profile", es: "Perfil de negocio en Google" } };
  var want = (WANT[new URLSearchParams(location.search).get("for")] || {})[D.lang] || "";
  var label = function (key) { var Q = T.steps[key]; return S[key] ? Q.opts[S[key]] : "-"; };
  var summary = function (c) {
    return [fill(T.subject, { name: biz() }) + (want ? " · " + want : ""), "",
      T.steps.name.q + " " + biz(),
      T.steps.google.q + " " + label("google"),
      T.steps.social.q + " " + label("social"),
      T.steps.need.q + " " + label("need"), "",
      T.femail + ": " + c.email + (c.first ? "\n" + T.fname.replace(/\s*\(.*\)/, "") + ": " + c.first : ""), "",
      D.lang.toUpperCase() + " · " + location.href.split("#")[0]].join("\n");
  };

  var renderEmail = function () {
    var form = el("form", "mg-form"); form.noValidate = true;
    form.innerHTML =
      '<label class="full"><span>' + esc(T.femail) + '</span><input name="email" type="email" autocomplete="email" inputmode="email" required></label>' +
      '<label class="full"><span>' + esc(T.fname) + '</span><input name="first" autocomplete="given-name"></label>' +
      '<input type="text" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">' +
      '<label class="chk full"><input type="checkbox" name="consent" required> <span>' + esc(T.consent) + ' <a href="' + D.privacy + '">' + esc(T.privacy) + "</a>.</span></label>" +
      '<div class="full mg-sendrow"><button class="btn btn-y" type="submit">' + esc(T.send) + ' <span aria-hidden="true">→</span></button></div>' +
      '<div class="full" data-out aria-live="polite"></div>';
    card.appendChild(form);
    setTimeout(function () { form.email.focus({ preventScroll: true }); }, 50);
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      form.querySelectorAll(".err").forEach(function (n) { n.remove(); });
      var c = { email: form.email.value.trim(), first: form.first.value.trim() }, bad = null;
      var err = function (f, m) { (f.type === "checkbox" ? f.closest("label") : f.parentNode).appendChild(el("small", "err", esc(m))); if (!bad) bad = f; };
      if (!c.email) err(form.email, T.req); else if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(c.email)) err(form.email, T.bad);
      if (!form.consent.checked) err(form.consent, T.agree);
      if (bad) { bad.focus(); return; }
      if (form.botcheck.value) return;
      var text = summary(c), subject = fill(T.subject, { name: biz() }) + (want ? " · " + want : "");
      var out = form.querySelector("[data-out]"), btn = form.querySelector("[type=submit]");
      var payload = { subject: subject, from_name: biz(), name: c.first, email: c.email, business: biz(),
        google: label("google"), social: label("social"), need: label("need"), message: text, language: D.lang, botcheck: "" };
      if (want) payload.interest = want;
      if (C.formKey) payload.access_key = C.formKey;
      var done = function (ok, configured) {
        btn.disabled = false; btn.innerHTML = esc(T.send) + ' <span aria-hidden="true">→</span>';
        out.innerHTML = "";
        if (ok) {
          out.appendChild(el("p", "note ok", esc(fill(T.ok, { name: biz(), email: c.email }))));
          form.querySelectorAll("input,button").forEach(function (n) { n.disabled = true; });
          try { sessionStorage.removeItem(KEY); } catch (e2) {}
          if (window.gtag) window.gtag("event", "generate_lead", { form: "short", need: S.need });
          return;
        }
        out.appendChild(el("p", "note " + (configured ? "bad" : "info"), esc(configured ? T.fail : T.off)));
        var row = el("div", "cta-row");
        if (C.email) {
          var a = el("a", "btn btn-y btn-sm", esc(T.mail));
          a.href = "mailto:" + C.email + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(text);
          row.appendChild(a);
        }
        var cp = el("button", "btn btn-d btn-sm", esc(T.copy)); cp.type = "button";
        cp.addEventListener("click", function () { var k = function () { cp.textContent = T.copied; }; if (navigator.clipboard) navigator.clipboard.writeText(text).then(k, k); else k(); });
        row.appendChild(cp); out.appendChild(row);
      };
      if (!C.formEndpoint) { done(false, false); return; }
      btn.disabled = true; btn.textContent = T.sending;
      fetch(C.formEndpoint, { method: "POST", headers: { "Content-Type": "application/json", "Accept": "application/json" }, body: JSON.stringify(payload) })
        .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return r.ok && j.success !== false; }); })
        .then(function (ok) { done(ok, true); }, function () { done(false, true); });
    });
  };

  render();
})();
