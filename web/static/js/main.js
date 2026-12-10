(function () {
  "use strict";

  function initMobileNav() {
    const toggle = document.querySelector(".nav-toggle");
    const drawer = document.getElementById("mobile-drawer");
    if (!toggle || !drawer) return;

    function setOpen(isOpen) {
      toggle.setAttribute("aria-expanded", String(isOpen));
      drawer.hidden = !isOpen;
    }

    toggle.addEventListener("click", function () {
      const currentlyOpen = toggle.getAttribute("aria-expanded") === "true";
      setOpen(!currentlyOpen);
    });

    drawer.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () {
        setOpen(false);
      });
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
        setOpen(false);
        toggle.focus();
      }
    });
  }

  function initFaqAccordion() {
    const triggers = document.querySelectorAll("[data-faq-accordion] .faq-trigger");
    if (!triggers.length) return;

    triggers.forEach(function (trigger) {
      trigger.addEventListener("click", function () {
        const panelId = trigger.getAttribute("aria-controls");
        const panel = panelId ? document.getElementById(panelId) : null;
        if (!panel) return;

        const isExpanded = trigger.getAttribute("aria-expanded") === "true";
        trigger.setAttribute("aria-expanded", String(!isExpanded));
        panel.hidden = isExpanded;
      });
    });
  }

  function initScrollSpy() {
    const navLinks = Array.from(document.querySelectorAll(".primary-nav .nav-link"));
    if (!navLinks.length || !("IntersectionObserver" in window)) return;

    const sectionMap = new Map();
    navLinks.forEach(function (link) {
      const href = link.getAttribute("href") || "";
      if (href.startsWith("#")) {
        const target = document.querySelector(href);
        if (target) sectionMap.set(target, link);
      }
    });

    const observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          const activeLink = sectionMap.get(entry.target);
          if (!activeLink) return;

          navLinks.forEach(function (link) {
            link.classList.remove("is-active");
            link.removeAttribute("aria-current");
          });
          activeLink.classList.add("is-active");
          activeLink.setAttribute("aria-current", "page");
        });
      },
      { rootMargin: "-30% 0px -55% 0px", threshold: 0.05 }
    );

    sectionMap.forEach(function (_, section) {
      observer.observe(section);
    });
  }

  function initQuickBriefForm() {
    const form = document.getElementById("quick-brief-form");
    const feedback = document.getElementById("brief-form-feedback");
    if (!form || !feedback) return;

    form.addEventListener("submit", function (event) {
      event.preventDefault();
      const email = (form.elements.email.value || "").trim();
      const subject = (form.elements.subject.value || "").trim();
      const deadline = (form.elements.deadline.value || "").trim();

      if (!email || !email.includes("@") || !subject || !deadline) {
        feedback.textContent = "Please enter a valid email, subject area, and target deadline.";
        feedback.className = "form-feedback is-error";
        return;
      }

      feedback.textContent =
        "Brief details prepared for " +
        subject +
        " (" +
        deadline +
        "). Email support@classassignmenthelp.com or connect backend API in the next stage.";
      feedback.className = "form-feedback is-success";
      form.reset();
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    initMobileNav();
    initFaqAccordion();
    initScrollSpy();
    initQuickBriefForm();
  });
})();
