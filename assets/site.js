(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var dl = (window.dataLayer = window.dataLayer || []);
  // Send to GA4 when gtag is on the page (production), otherwise just the dataLayer.
  function track(name, params) {
    params = params || {};
    if (typeof window.gtag === "function") window.gtag("event", name, params);
    else dl.push(Object.assign({ event: name }, params));
    // Meta pixel: standard events so Facebook can build audiences and optimize for leads
    if (typeof window.fbq === "function") {
      if (name === "call_click") window.fbq("track", "Contact", { content_name: params.link_location || "" });
      else if (name === "generate_lead") window.fbq("track", "Lead", { content_name: params.need || "" });
    }
  }

  // Mobile menu and dropdowns
  var toggle = $(".menu-toggle"), nav = $("#site-nav");
  if (toggle) toggle.addEventListener("click", function () {
    var open = nav.classList.toggle("open");
    toggle.setAttribute("aria-expanded", open);
  });
  $$(".nav-top").forEach(function (b) {
    b.addEventListener("click", function (e) {
      e.stopPropagation();
      var g = b.parentNode, open = !g.classList.contains("open");
      $$(".nav-group.open").forEach(function (x) { x.classList.remove("open"); $(".nav-top", x).setAttribute("aria-expanded", "false"); });
      if (open) { g.classList.add("open"); b.setAttribute("aria-expanded", "true"); }
    });
  });
  document.addEventListener("click", function (e) {
    if (!e.target.closest(".nav-group")) $$(".nav-group.open").forEach(function (x) { x.classList.remove("open"); });
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") $$(".nav-group.open").forEach(function (x) { x.classList.remove("open"); });
  });

  // Live open / closed badge, in New York time
  var H = window.ANJ_HOURS || {};
  var DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"];
  function nyNow() {
    var p = {};
    new Intl.DateTimeFormat("en-US", { timeZone: "America/New_York", weekday: "short", hour: "numeric", minute: "numeric", hourCycle: "h23" })
      .formatToParts(new Date()).forEach(function (x) { p[x.type] = x.value; });
    var d = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"].indexOf(p.weekday);
    return { d: d, m: (+p.hour % 24) * 60 + (+p.minute) };
  }
  function mins(t) { var a = t.split(":"); return +a[0] * 60 + (+a[1]); }
  function fmt(m) { var h = Math.floor(m / 60) % 24, mm = m % 60; return (h % 12 || 12) + (mm ? ":" + (mm < 10 ? "0" : "") + mm : "") + (h < 12 ? " am" : " pm"); }
  function status() {
    var n = nyNow(), spans = H[n.d] || [];
    for (var i = 0; i < spans.length; i++) {
      var o = mins(spans[i][0]), c = mins(spans[i][1]);
      if (n.m >= o && n.m < c) {
        if (c === 1440 && (H[(n.d + 1) % 7] || []).some(function (s) { return s[0] === "00:00"; })) return [true, "Open now. Call any time tonight"];
        return [true, "Open now until " + fmt(c)];
      }
    }
    for (var k = 0; k < 8; k++) {
      var d = (n.d + k) % 7, ss = H[d] || [];
      for (var j = 0; j < ss.length; j++) {
        var om = mins(ss[j][0]);
        if (k > 0 || om > n.m) return [false, "Closed now. Back " + (k === 0 ? "today" : k === 1 ? "tomorrow" : DAYS[d]) + " at " + fmt(om)];
      }
    }
    return [false, "Closed now"];
  }
  try {
    var s = status();
    $$("[data-status]").forEach(function (el) { el.classList.toggle("closed", !s[0]); $("span", el).textContent = s[1]; });
  } catch (e) {}

  // Click-to-call tracking
  $$("[data-call]").forEach(function (a) {
    a.addEventListener("click", function () { track("call_click", { page_path: location.pathname, link_location: a.closest(".callbar") ? "mobile_bar" : a.closest(".site-header") ? "header" : a.closest(".hero") ? "hero" : a.closest(".aside") ? "sidebar" : a.closest("#callback") ? "callback_section" : a.closest(".site-footer") ? "footer" : "page" }); });
  });

  // "What happened?" picker
  $$("[data-picker]").forEach(function (p) {
    var data = JSON.parse($("[data-sits]", p).textContent), out = $(".picker-out", p);
    $$("[data-sit]", p).forEach(function (b) {
      b.addEventListener("click", function () {
        $$("[data-sit]", p).forEach(function (x) { x.setAttribute("aria-pressed", "false"); });
        b.setAttribute("aria-pressed", "true");
        var s = data[+b.getAttribute("data-sit")];
        out.innerHTML = "<h3>" + s.title + "</h3>" + s.body + '<p class="po-price">' + s.price + "</p>" +
          '<div class="btn-row"><a class="btn btn-gold" href="tel:+17182559998" data-call>Call 718-255-9998</a>' +
          (s.link ? '<a class="btn btn-line" href="' + s.link + '">More about this</a>' : "") + "</div>";
        out.hidden = false;
        var c = $("[data-call]", out);
        c.addEventListener("click", function () { track("call_click", { page_path: location.pathname, link_location: "picker", situation: s.label }); });
        track("picker_select", { situation: s.label });
        var sel = $("#callback select[name=need]");
        if (sel) sel.value = s.label;
      });
    });
  });

  // Callback form
  $$("form[data-form]").forEach(function (f) {
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var msg = $(".form-msg", f), btn = $("button[type=submit]", f);
      var name = f.name.value.trim(), phone = f.phone.value.replace(/\D/g, "");
      msg.hidden = false; msg.classList.remove("err");
      if (!name || phone.length < 10) { msg.classList.add("err"); msg.textContent = "Please add your name and a 10-digit phone number."; return; }
      var body = {}; new FormData(f).forEach(function (v, k) { body[k] = v; });
      btn.disabled = true; msg.textContent = "Sending...";
      fetch(f.getAttribute("data-form"), { method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" }, body: JSON.stringify(body) })
        .then(function (r) { if (!r.ok) throw 0; return r.json(); })
        .then(function () {
          msg.textContent = "Got it, " + name.split(" ")[0] + ". We'll call you shortly. If you're locked out, calling 718-255-9998 is faster.";
          track("generate_lead", { page_path: location.pathname, method: "callback_form", need: body.need || "" });
          f.reset();
        })
        .catch(function () {
          msg.classList.add("err");
          msg.innerHTML = 'That didn\'t send. Please call <a href="tel:+17182559998">718-255-9998</a>.';
        })
        .then(function () { btn.disabled = false; });
    });
  });
})();
