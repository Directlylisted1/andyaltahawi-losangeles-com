/* Andy Altahawi — Los Angeles · motion & interaction */
(function () {
  "use strict";

  /* Scroll progress bar */
  var bar = document.querySelector(".scroll-progress");
  if (bar) {
    var onScroll = function () {
      var h = document.documentElement;
      var max = h.scrollHeight - h.clientHeight;
      bar.style.width = (max > 0 ? (h.scrollTop / max) * 100 : 0) + "%";
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* Reveal on scroll */
  var reduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var targets = document.querySelectorAll(".reveal, .reveal-stagger");
  if (!reduced && "IntersectionObserver" in window) {
    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (e) {
          if (e.isIntersecting) {
            e.target.classList.add("in");
            io.unobserve(e.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -40px 0px" }
    );
    targets.forEach(function (el) { io.observe(el); });
  } else {
    targets.forEach(function (el) { el.classList.add("in"); });
  }

  /* Mobile nav toggle */
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", nav.classList.contains("open") ? "true" : "false");
    });
  }

  /* Contact form — static site: compose the inquiry as an email draft */
  var form = document.getElementById("contact-form");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (form.querySelector('[name="aa_website"]').value) return; /* honeypot */
      var v = function (n) { return (form.querySelector('[name="' + n + '"]') || {}).value || ""; };
      var subject = "Los Angeles site inquiry — " + (v("aa_first") + " " + v("aa_last")).trim();
      var body =
        "Name: " + v("aa_first") + " " + v("aa_last") +
        "\nCompany: " + v("aa_company") +
        "\nEmail: " + v("aa_email") +
        "\nPhone: " + v("aa_phone") +
        "\n\nMessage:\n" + v("aa_message") +
        "\n\n— Sent from https://andyaltahawi-losangeles.com/contact/";
      window.location.href =
        "mailto:info@directlylisted.com?subject=" + encodeURIComponent(subject) +
        "&body=" + encodeURIComponent(body);
      var note = document.getElementById("form-note");
      if (note) note.style.display = "block";
    });
  }
})();
