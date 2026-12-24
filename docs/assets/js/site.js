(function () {
  "use strict";
  var C = window.WEBU_CONFIG || {};
  var doc = document.documentElement;
  doc.classList.add("js");
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var I18N = {};
  try { I18N = JSON.parse(($("#i18n") || {}).textContent || "{}"); } catch (e) {}
  var t = function (k) { return I18N[k] || k; };

  /* ---------- config wiring: hide anything not configured ---------- */
  $$("[data-cfg]").forEach(function (el) {
    var key = el.getAttribute("data-cfg");
    var val = key.split(".").reduce(function (o, k) { return o && o[k]; }, C);
    if (!val) { el.setAttribute("data-cfg-empty", ""); return; }
    if (key === "email") { el.href = "mailto:" + val; }
    else if (key === "phone") { el.href = "tel:" + val.replace(/[^+\d]/g, ""); }
    else if (key === "whatsapp") { el.href = "https://wa.me/" + val.replace(/\D/g, ""); }
    else { el.href = val; }
    $$("[data-cfg-text]", el).forEach(function (s) { s.textContent = val; });
  });
  $$("[data-price]").forEach(function (el) {
    var v = C.pricing && C.pricing[el.getAttribute("data-price")];
    if (v) { el.firstChild.textContent = v; }
  });
  $$("[data-hide-if-cfg]").forEach(function (el) {
    var v = el.getAttribute("data-hide-if-cfg").split(".").reduce(function (o, k) { return o && o[k]; }, C);
    if (v) el.setAttribute("data-cfg-empty", "");
  });
  if (C.ga4) {
    var g = document.createElement("script");
    g.async = true; g.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(C.ga4);
    document.head.appendChild(g);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag("js", new Date()); window.gtag("config", C.ga4);
  }
  var track = function (name, params) { if (window.gtag) window.gtag("event", name, params || {}); };

  /* ---------- header ---------- */
  var hdr = $(".hdr");
  var onScroll = function () { if (hdr) hdr.classList.toggle("scrolled", window.scrollY > 8); };
  window.addEventListener("scroll", onScroll, { passive: true }); onScroll();
  var burger = $(".burger");
  if (burger) {
    burger.addEventListener("click", function () {
      var open = document.body.classList.toggle("menu-open");
      burger.setAttribute("aria-expanded", open ? "true" : "false");
    });
    $$(".nav a").forEach(function (a) { a.addEventListener("click", function () { document.body.classList.remove("menu-open"); burger.setAttribute("aria-expanded", "false"); }); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && document.body.classList.contains("menu-open")) { document.body.classList.remove("menu-open"); burger.setAttribute("aria-expanded", "false"); burger.focus(); } });
  }
  document.addEventListener("click", function (e) {
    $$("details.lang[open]").forEach(function (d) { if (!d.contains(e.target)) d.removeAttribute("open"); });
  });

  /* ---------- reveal on scroll ---------- */
  var rv = $$(".rv");
  if ("IntersectionObserver" in window && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    rv.forEach(function (el) { io.observe(el); });
    setTimeout(function () { rv.forEach(function (el) { el.classList.add("in"); }); }, 4000);
  } else { rv.forEach(function (el) { el.classList.add("in"); }); }

  /* ---------- tabs (industries) ---------- */
  $$("[data-tabs]").forEach(function (root) {
    var tabs = $$("[role=tab]", root);
    var select = function (tab, focus) {
      tabs.forEach(function (x) {
        var on = x === tab;
        x.setAttribute("aria-selected", on ? "true" : "false");
        x.tabIndex = on ? 0 : -1;
        var p = document.getElementById(x.getAttribute("aria-controls"));
        if (p) p.hidden = !on;
      });
      if (focus) tab.focus();
    };
    tabs.forEach(function (tab, i) {
      tab.addEventListener("click", function () { select(tab); });
      tab.addEventListener("keydown", function (e) {
        var k = e.key, n = null;
        if (k === "ArrowDown" || k === "ArrowRight") n = tabs[(i + 1) % tabs.length];
        if (k === "ArrowUp" || k === "ArrowLeft") n = tabs[(i - 1 + tabs.length) % tabs.length];
        if (k === "Home") n = tabs[0];
        if (k === "End") n = tabs[tabs.length - 1];
        if (n) { e.preventDefault(); select(n, true); }
      });
    });
  });

  /* ---------- portfolio filters ---------- */
  $$("[data-filters]").forEach(function (bar) {
    var grid = document.getElementById(bar.getAttribute("data-filters"));
    var btns = $$("button", bar);
    var apply = function (cat) {
      btns.forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-cat") === cat ? "true" : "false"); });
      $$(".proj", grid).forEach(function (p) { p.hidden = !(cat === "all" || p.getAttribute("data-cat") === cat); });
      if (history.replaceState) history.replaceState(null, "", cat === "all" ? location.pathname : "#" + cat);
    };
    btns.forEach(function (b) { b.addEventListener("click", function () { apply(b.getAttribute("data-cat")); }); });
    var h = location.hash.slice(1);
    if (h && btns.some(function (b) { return b.getAttribute("data-cat") === h; })) apply(h);
  });

  /* ---------- helpers for forms ---------- */
  var emailOk = function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v); };
  var setErr = function (fld, msg) {
    var box = fld.closest(".fld"); if (!box) return;
    box.classList.toggle("bad", !!msg);
    var m = $(".msg", box);
    if (!m) { m = document.createElement("span"); m.className = "msg"; m.setAttribute("aria-live", "polite"); box.appendChild(m); }
    m.textContent = msg || "";
    fld.setAttribute("aria-invalid", msg ? "true" : "false");
  };
  var validate = function (form) {
    var first = null;
    $$("input,select,textarea", form).forEach(function (f) {
      if (f.closest(".hp") || f.type === "hidden") return;
      var v = (f.value || "").trim(), msg = "";
      if (f.required && f.type === "checkbox" && !f.checked) msg = t("required");
      else if (f.required && !v) msg = t("required");
      else if (f.type === "email" && v && !emailOk(v)) msg = t("badEmail");
      else if (f.type === "url" && v && !/^https?:\/\/\S+\.\S+/.test(v) && !/^\S+\.\S+/.test(v)) msg = t("badUrl");
      if (f.type !== "checkbox") setErr(f, msg);
      else if (msg) { var c = f.closest(".chk"); if (c) c.style.color = "#b3261e"; }
      else { var c2 = f.closest(".chk"); if (c2) c2.style.color = ""; }
      if (msg && !first) first = f;
    });
    if (first) first.focus();
    return !first;
  };
  var send = function (payload) {
    if (!C.formEndpoint) return Promise.resolve({ configured: false });
    if (C.formKey) payload.access_key = C.formKey;
    return fetch(C.formEndpoint, {
      method: "POST",
      headers: { "Content-Type": "application/json", "Accept": "application/json" },
      body: JSON.stringify(payload)
    }).then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return { configured: true, ok: true }; });
  };
  var copyBtn = function (text) {
    var b = document.createElement("button");
    b.type = "button"; b.className = "btn btn-d btn-sm"; b.textContent = t("copy");
    b.addEventListener("click", function () {
      var done = function () { b.textContent = t("copied"); setTimeout(function () { b.textContent = t("copy"); }, 2000); };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, function () { fallbackCopy(text); done(); });
      else { fallbackCopy(text); done(); }
    });
    return b;
  };
  var fallbackCopy = function (text) {
    var ta = document.createElement("textarea"); ta.value = text; ta.setAttribute("readonly", ""); ta.style.position = "absolute"; ta.style.left = "-9999px";
    document.body.appendChild(ta); ta.select(); try { document.execCommand("copy"); } catch (e) {} document.body.removeChild(ta);
  };
  var showOutcome = function (box, res, text, subject) {
    box.innerHTML = "";
    var n = document.createElement("p");
    if (res.configured && res.ok) { n.className = "note ok"; n.textContent = t("sentOk"); box.appendChild(n); return; }
    if (res.configured && !res.ok) { n.className = "note bad"; n.textContent = t("sentFail"); }
    else { n.className = "note info"; n.textContent = C.email ? t("notConnectedEmail") : t("notConnected"); }
    box.appendChild(n);
    var wrap = document.createElement("div"); wrap.className = "result";
    var pre = document.createElement("pre"); pre.textContent = text; wrap.appendChild(pre);
    var row = document.createElement("div"); row.className = "cta-row"; row.style.marginTop = "14px";
    row.appendChild(copyBtn(text));
    if (C.email) {
      var a = document.createElement("a"); a.className = "btn btn-y btn-sm";
      a.href = "mailto:" + C.email + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(text.slice(0, 1800));
      a.textContent = t("emailIt"); row.appendChild(a);
    }
    wrap.appendChild(row); box.appendChild(wrap);
  };

  /* ---------- contact form ---------- */
  $$("form[data-contact]").forEach(function (form) {
    var out = $("[data-out]", form.parentNode) || form;
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if ($(".hp input", form) && $(".hp input", form).value) return; // bot
      if (!validate(form)) return;
      var d = {}; $$("input,select,textarea", form).forEach(function (f) { if (f.name && !f.closest(".hp")) d[f.name] = f.type === "checkbox" ? f.checked : f.value.trim(); });
      var lines = [t("ctTitle"), "", t("fName") + ": " + d.name, t("fEmail") + ": " + d.email];
      if (d.phone) lines.push(t("fPhone") + ": " + d.phone);
      if (d.company) lines.push(t("fCompany") + ": " + d.company);
      if (d.topic) lines.push(t("fTopic") + ": " + d.topic);
      lines.push("", d.message || "");
      var text = lines.join("\n");
      var btn = $("button[type=submit]", form); btn.disabled = true; var old = btn.textContent; btn.textContent = t("sending");
      var payload = { type: "contact", source: location.href, lang: doc.lang, submittedAt: new Date().toISOString(), data: d, brief: text };
      send(payload).then(function (r) { showOutcome(out, r, text, t("ctTitle")); if (r.ok) { form.reset(); track("generate_lead", { form: "contact" }); } })
        .catch(function () { showOutcome(out, { configured: true, ok: false }, text, t("ctTitle")); })
        .then(function () { btn.disabled = false; btn.textContent = old; out.scrollIntoView({ behavior: "smooth", block: "nearest" }); });
    });
    $$("input,textarea,select", form).forEach(function (f) { f.addEventListener("input", function () { if (f.closest(".bad")) setErr(f, ""); }); });
  });

  /* ---------- project estimator ---------- */
  var E = $("#estimator");
  if (E) {
    var data = JSON.parse($("#est-data").textContent);
    var budgets = (C.budgets && C.budgets[doc.lang]) || (C.budgets && C.budgets.en) || data.budgetsFallback;
    var cur = (C.budgets && C.budgets.currency) || "";
    data.steps.forEach(function (st) { if (st.key === "budget") st.options = budgets.map(function (b, i) { return (i < budgets.length - 1 && cur ? b + " " + cur : b); }); });
    var state = { step: 0, answers: {} };
    try { var saved = JSON.parse(sessionStorage.getItem("webu-est-" + doc.lang) || "null"); if (saved && saved.answers) state = saved; } catch (e) {}
    var body = $(".body", E), list = $$("ol li", E), bar = $(".prog i", E);
    var save = function () { try { sessionStorage.setItem("webu-est-" + doc.lang, JSON.stringify(state)); } catch (e) {} };
    var esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); };
    var fieldsHtml = function () {
      var a = state.answers.contact || {};
      return data.contactFields.map(function (f) {
        var id = "est-" + f.name, v = esc(a[f.name] || "");
        var ctl = f.type === "textarea" ? '<textarea id="' + id + '" name="' + f.name + '"' + (f.required ? " required" : "") + ">" + v + "</textarea>"
          : '<input id="' + id + '" name="' + f.name + '" type="' + f.type + '"' + (f.auto ? ' autocomplete="' + f.auto + '"' : "") + (f.required ? " required" : "") + ' value="' + v + '">';
        return '<div class="fld' + (f.full ? " full" : "") + '"><label for="' + id + '">' + esc(f.label) + (f.required ? "" : " <i>(" + esc(t("optional")) + ")</i>") + "</label>" + ctl + "</div>";
      }).join("") + '<label class="chk full"><input type="checkbox" name="consent" required' + (a.consent ? " checked" : "") + "><span>" + esc(t("consent")) + "</span></label>" +
        '<div class="hp" aria-hidden="true"><label>Website<input name="website2" tabindex="-1" autocomplete="off"></label></div>';
    };
    var render = function (focus) {
      var s = data.steps[state.step];
      list.forEach(function (li, i) { li.className = i === state.step ? "on" : (i < state.step ? "done" : ""); if (i === state.step) li.setAttribute("aria-current", "step"); else li.removeAttribute("aria-current"); });
      bar.style.width = ((state.step) / data.steps.length * 100) + "%";
      var inner;
      if (s.kind === "contact") inner = '<div class="fgrid">' + fieldsHtml() + "</div>";
      else {
        var opts = s.options;
        var type = s.multi ? "checkbox" : "radio", sel = state.answers[s.key] || (s.multi ? [] : "");
        inner = '<div class="opts">' + opts.map(function (o, i) {
          var on = s.multi ? sel.indexOf(o) >= 0 : sel === o;
          return '<label class="opt"><input type="' + type + '" name="' + s.key + '" value="' + esc(o) + '"' + (on ? " checked" : "") + "><span>" + esc(o) + "</span></label>";
        }).join("") + "</div>";
      }
      body.innerHTML = '<div class="prog" aria-hidden="true"><i style="width:' + (state.step / data.steps.length * 100) + '%"></i></div>' +
        '<form novalidate><fieldset><legend tabindex="-1">' + esc(s.title) + '</legend><p class="hint">' + esc(s.hint) + "</p>" + inner + '</fieldset><p class="err" role="alert"></p>' +
        '<div class="nav2">' + (state.step > 0 ? '<button type="button" class="btn btn-o" data-back>' + esc(t("back")) + "</button>" : "<span></span>") +
        '<button type="submit" class="btn btn-y">' + esc(state.step === data.steps.length - 1 ? t("getBrief") : t("next")) + ' <span class="ar" aria-hidden="true">→</span></button></div></form><div data-out></div>';
      var form = $("form", body);
      if (focus) { var lg = $("legend", body); if (lg) lg.focus(); }
      var back = $("[data-back]", body);
      if (back) back.addEventListener("click", function () { collect(form, s); state.step--; save(); render(true); });
      form.addEventListener("submit", function (e) {
        e.preventDefault();
        var err = $(".err", body); err.textContent = "";
        if (s.kind === "contact") {
          if ($("input[name=website2]", form).value) return;
          if (!validate(form)) return;
          collect(form, s); save(); finish(form); return;
        }
        collect(form, s);
        var v = state.answers[s.key];
        if (s.required && (!v || (Array.isArray(v) && !v.length))) { err.textContent = t("pickOne"); return; }
        state.step++; save(); render(true);
        E.scrollIntoView({ behavior: "smooth", block: "start" });
      });
    };
    var collect = function (form, s) {
      if (s.kind === "contact") {
        var c = {}; $$("input,textarea", form).forEach(function (f) { if (f.name && f.name !== "website2") c[f.name] = f.type === "checkbox" ? f.checked : f.value.trim(); });
        state.answers.contact = c; return;
      }
      var vals = $$("input:checked", form).map(function (i) { return i.value; });
      state.answers[s.key] = s.multi ? vals : (vals[0] || "");
    };
    var brief = function () {
      var a = state.answers, c = a.contact || {}, L = [];
      L.push(t("briefTitle") + " · " + state.ref);
      data.steps.forEach(function (st, i) {
        if (st.kind === "contact") return;
        var v = a[st.key]; v = Array.isArray(v) ? v.join(", ") : v;
        L.push((i + 1) + ". " + st.short + ": " + (v || "-"));
      });
      L.push("", data.steps[data.steps.length - 1].short + ":");
      data.contactFields.forEach(function (f) { if (c[f.name]) L.push("   " + f.label + ": " + c[f.name]); });
      return L.join("\n");
    };
    var finish = function (form) {
      var d = new Date(), p2 = function (n) { return (n < 10 ? "0" : "") + n; };
      state.ref = "WEBU-" + d.getFullYear() + p2(d.getMonth() + 1) + p2(d.getDate()) + "-" + Math.random().toString(36).slice(2, 6).toUpperCase();
      var text = brief();
      var out = $("[data-out]", body);
      var btn = $("button[type=submit]", form); btn.disabled = true; btn.textContent = t("sending");
      bar.style.width = "100%"; var pb = $(".prog i", body); if (pb) pb.style.width = "100%";
      var c = state.answers.contact || {};
      var payload = { type: "project-brief", reference: state.ref, source: location.href, lang: doc.lang, submittedAt: d.toISOString(),
        _subject: t("briefTitle") + " " + state.ref + " - " + (c.name || ""), _replyto: c.email || "",
        lead: { name: c.name, email: c.email, phone: c.phone || "", company: c.company || "", website: c.website || "", country: c.country || "" },
        answers: state.answers, brief: text };
      send(payload).then(function (r) {
        if (r.ok) {
          track("generate_lead", { form: "questionnaire" }); try { sessionStorage.removeItem("webu-est-" + doc.lang); } catch (e) {}
          form.hidden = true; out.innerHTML = "";
          var box = document.createElement("div"); box.className = "confirm";
          box.innerHTML = '<span class="ck" aria-hidden="true">✓</span><h3></h3><p class="ref"></p><ol></ol>';
          $("h3", box).textContent = t("thanks").replace("{name}", (c.name || "").split(" ")[0]);
          $(".ref", box).textContent = t("yourRef") + " " + state.ref;
          data.next.forEach(function (n) { var li = document.createElement("li"); li.textContent = n; $("ol", box).appendChild(li); });
          out.appendChild(box); return;
        }
        showOutcome(out, r, text, t("briefTitle"));
      }).catch(function () { showOutcome(out, { configured: true, ok: false }, text, t("briefTitle")); })
        .then(function () { btn.disabled = false; btn.textContent = t("getBrief"); out.scrollIntoView({ behavior: "smooth", block: "nearest" }); });
    };
    render(false);
  }

  /* year */
  $$("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
