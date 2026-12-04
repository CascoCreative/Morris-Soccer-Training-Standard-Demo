// Morris Soccer Training: shared page script (animations, header, form)
(function () {
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Year in footer
  var y = document.getElementById("year");
  if (y) y.textContent = new Date().getFullYear();

  // Header gets darker after scrolling
  var head = document.querySelector(".site-head");
  function onScroll() { if (head) head.classList.toggle("scrolled", window.scrollY > 10); }
  window.addEventListener("scroll", onScroll, { passive: true }); onScroll();

  // Scroll reveal
  var items = document.querySelectorAll(".rv, .rv-l, .rv-img");
  if (reduce || !("IntersectionObserver" in window)) {
    items.forEach(function (el) { el.classList.add("in"); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.12 });
    items.forEach(function (el) { io.observe(el); });
  }

  // Count-up numbers: <span data-count="29">29</span>
  var counters = document.querySelectorAll("[data-count]");
  function run(el) {
    var end = parseFloat(el.dataset.count), dur = 1400, t0 = null;
    var fmt = function (n) { return Math.round(n).toLocaleString("en-US"); };
    function step(t) {
      if (!t0) t0 = t;
      var p = Math.min((t - t0) / dur, 1), e = 1 - Math.pow(1 - p, 3);
      el.textContent = fmt(end * e);
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  if (!reduce && "IntersectionObserver" in window) {
    var co = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { run(e.target); co.unobserve(e.target); }
      });
    }, { threshold: 0.6 });
    counters.forEach(function (el) { co.observe(el); });
  }

  // Timeline line fills as you scroll
  var tl = document.querySelector(".timeline");
  if (tl) {
    var fill = tl.querySelector(".fill");
    var upd = function () {
      var r = tl.getBoundingClientRect(), vh = window.innerHeight;
      var p = reduce ? 1 : Math.min(Math.max((vh * 0.75 - r.top) / r.height, 0), 1);
      fill.style.setProperty("--p", p);
    };
    window.addEventListener("scroll", upd, { passive: true }); upd();
  }

  // FAQ: smooth open/close
  document.querySelectorAll(".faq details").forEach(function (d) {
    var s = d.querySelector("summary"), a = d.querySelector(".ans");
    s.addEventListener("click", function (ev) {
      if (reduce || !a.animate) return;
      ev.preventDefault();
      if (d.open) {
        var h = a.offsetHeight;
        a.animate([{ height: h + "px", opacity: 1 }, { height: "0px", opacity: 0 }], { duration: 280, easing: "ease-in" })
          .onfinish = function () { d.open = false; };
      } else {
        d.open = true;
        var h2 = a.offsetHeight;
        a.animate([{ height: "0px", opacity: 0 }, { height: h2 + "px", opacity: 1 }], { duration: 380, easing: "cubic-bezier(.2,.8,.2,1)" });
      }
    });
  });

  // Inquiry form (Formspree)
  var form = document.getElementById("inquiry-form");
  if (!form) return;
  // Formspree endpoint. For a new client site, replace this with their own form URL.
  var ENDPOINT = "https://formspree.io/f/mdegqgdo";
  var sent = document.getElementById("sent");
  var btn = document.getElementById("submit-btn");
  var formError = document.getElementById("form-error");
  var FRIENDLY = "We couldn't send your message. Please try again.";
  var fields = ["name", "email", "phone", "playerAge", "message"];
  function el(n) { return form.elements[n]; }
  function setError(n, msg) {
    var p = document.getElementById("err-" + n), input = el(n);
    if (p) p.textContent = msg || "";
    if (input) {
      if (msg) { input.setAttribute("aria-invalid", "true"); input.setAttribute("aria-describedby", "err-" + n); }
      else { input.removeAttribute("aria-invalid"); input.removeAttribute("aria-describedby"); }
    }
  }
  function validate(v) {
    var e = {};
    if (!v.name) e.name = "Please enter your name";
    if (!v.email) e.email = "Please enter your email";
    else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.email)) e.email = "Please enter a valid email";
    if (v.phone && !/^[0-9+().\-\s]{7,30}$/.test(v.phone)) e.phone = "Please enter a valid phone number";
    if (!v.playerAge) e.playerAge = "Please enter the player's age";
    else if (!/^\d{1,2}$/.test(v.playerAge) || Number(v.playerAge) < 3) e.playerAge = "Please enter the player's age as a number";
    if (!v.message) e.message = "Please add a short message";
    return e;
  }
  form.addEventListener("input", function (ev) { if (fields.indexOf(ev.target.name) !== -1) setError(ev.target.name, ""); });
  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    formError.textContent = "";
    var v = {};
    fields.forEach(function (n) { v[n] = el(n).value.trim(); });
    var errs = validate(v);
    fields.forEach(function (n) { setError(n, errs[n]); });
    if (Object.keys(errs).length) { el(fields.filter(function (n) { return errs[n]; })[0]).focus(); return; }
    if (el("_gotcha").value !== "") { showSent(); return; } // bot filled the hidden field
    v._subject = "New inquiry (Standard demo site)";
    btn.disabled = true; btn.firstChild.textContent = "Sending… ";
    fetch(ENDPOINT, {
      method: "POST",
      headers: { "Content-Type": "application/json", "Accept": "application/json" },
      body: JSON.stringify(v)
    }).then(function (res) {
      if (res.ok) { showSent(); form.reset(); } else { formError.textContent = FRIENDLY; }
    }).catch(function () { formError.textContent = FRIENDLY; })
      .then(function () { btn.disabled = false; btn.firstChild.textContent = "Send Inquiry "; });
  });
  function showSent() { form.style.display = "none"; sent.style.display = "flex"; }
  document.getElementById("again-btn").addEventListener("click", function () { sent.style.display = "none"; form.style.display = "grid"; });
})();
