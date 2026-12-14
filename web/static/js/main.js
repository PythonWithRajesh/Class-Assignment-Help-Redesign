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

  function initServiceFilter() {
    const filterGroup = document.querySelector("[data-service-filter]");
    const cards = document.querySelectorAll("[data-service-grid] .service-card");
    if (!filterGroup || !cards.length) return;

    const buttons = filterGroup.querySelectorAll("[data-filter-value]");
    buttons.forEach(function (button) {
      button.addEventListener("click", function () {
        const selected = button.getAttribute("data-filter-value");
        buttons.forEach(function (btn) {
          const active = btn === button;
          btn.classList.toggle("is-active", active);
          btn.setAttribute("aria-pressed", String(active));
        });

        cards.forEach(function (card) {
          const category = card.getAttribute("data-service-category");
          card.hidden = selected !== "all" && category !== selected;
        });
      });
    });
  }

  function initServicePrefill() {
    const links = document.querySelectorAll("[data-prefill-service]");
    const serviceSelect = document.getElementById("brief-service");
    const subjectInput = document.getElementById("brief-subject");
    if (!links.length) return;

    links.forEach(function (link) {
      link.addEventListener("click", function () {
        const serviceCode = link.getAttribute("data-prefill-service");
        const serviceTitle = link.getAttribute("data-prefill-title");
        if (serviceSelect && serviceCode) {
          serviceSelect.value = serviceCode;
        }
        if (subjectInput && !subjectInput.value.trim() && serviceTitle) {
          subjectInput.placeholder = "Topic for " + serviceTitle;
        }
      });
    });
  }

  function initPricingEstimator() {
    const root = document.querySelector("[data-pricing-estimator]");
    if (!root) return;

    const serviceSelect = root.querySelector("[data-est-service]");
    const levelSelect = root.querySelector("[data-est-level]");
    const turnaroundSelect = root.querySelector("[data-est-turnaround]");
    const pagesInput = root.querySelector("[data-est-pages]");
    const pagesLabel = root.querySelector("[data-est-pages-label]");
    const totalEl = root.querySelector("[data-est-total]");
    const applyBtn = root.querySelector("[data-est-apply]");

    function recalculate() {
      const rate = Number(serviceSelect.selectedOptions[0]?.dataset.rate || 14);
      const levelMult = Number(levelSelect.selectedOptions[0]?.dataset.multiplier || 1);
      const turnMult = Number(turnaroundSelect.selectedOptions[0]?.dataset.multiplier || 1);
      const pages = Math.max(1, Number(pagesInput.value || 1));

      const estimated = Math.round(rate * levelMult * turnMult * pages);
      const approxWords = pages * 275;
      pagesLabel.textContent =
        pages + (pages === 1 ? " page" : " pages") + " (~" + approxWords.toLocaleString() + " words)";
      totalEl.textContent = "$" + estimated.toLocaleString();
    }

    [serviceSelect, levelSelect, turnaroundSelect, pagesInput].forEach(function (control) {
      if (control) {
        control.addEventListener("input", recalculate);
        control.addEventListener("change", recalculate);
      }
    });

    if (applyBtn) {
      applyBtn.addEventListener("click", function () {
        const briefService = document.getElementById("brief-service");
        const briefLevel = document.getElementById("brief-level");
        const briefDeadline = document.getElementById("brief-deadline");
        const briefPages = document.getElementById("brief-pages");
        const briefNotes = document.getElementById("brief-notes");
        const contactSection = document.getElementById("contact");

        if (briefService) briefService.value = serviceSelect.value;
        if (briefLevel) briefLevel.value = levelSelect.value;
        if (briefDeadline) briefDeadline.value = turnaroundSelect.value;
        if (briefPages) briefPages.value = pagesInput.value;
        if (
          briefNotes &&
          (!briefNotes.value.trim() || briefNotes.value.startsWith("Estimated scope from calculator:"))
        ) {
          briefNotes.value =
            "Estimated scope from calculator: " + totalEl.textContent + " (" + pagesLabel.textContent + ").";
        }
        if (contactSection) {
          contactSection.scrollIntoView({ behavior: "smooth" });
          const emailField = document.getElementById("brief-email");
          if (emailField) emailField.focus({ preventScroll: true });
        }
      });
    }

    recalculate();
  }

  function initFaqControls() {
    const triggers = document.querySelectorAll("[data-faq-accordion] .faq-trigger");
    const items = document.querySelectorAll("[data-faq-accordion] .faq-item");
    const filterButtons = document.querySelectorAll("[data-faq-filter] [data-faq-category]");
    const toggleAllBtn = document.querySelector("[data-faq-toggle-all]");
    if (!triggers.length) return;

    function setPanel(trigger, expand) {
      const panelId = trigger.getAttribute("aria-controls");
      const panel = panelId ? document.getElementById(panelId) : null;
      if (!panel) return;
      trigger.setAttribute("aria-expanded", String(expand));
      panel.hidden = !expand;
    }

    triggers.forEach(function (trigger) {
      trigger.addEventListener("click", function () {
        const isExpanded = trigger.getAttribute("aria-expanded") === "true";
        setPanel(trigger, !isExpanded);
      });
    });

    filterButtons.forEach(function (button) {
      button.addEventListener("click", function () {
        const category = button.getAttribute("data-faq-category");
        filterButtons.forEach(function (btn) {
          const active = btn === button;
          btn.classList.toggle("is-active", active);
          btn.setAttribute("aria-pressed", String(active));
        });

        items.forEach(function (item) {
          const itemCat = item.getAttribute("data-faq-item-category");
          item.hidden = category !== "all" && itemCat !== category;
        });
      });
    });

    if (toggleAllBtn) {
      toggleAllBtn.addEventListener("click", function () {
        const mode = toggleAllBtn.getAttribute("data-faq-toggle-all");
        const shouldExpand = mode === "expand";
        items.forEach(function (item) {
          if (item.hidden) return;
          const trigger = item.querySelector(".faq-trigger");
          if (trigger) setPanel(trigger, shouldExpand);
        });
        toggleAllBtn.setAttribute("data-faq-toggle-all", shouldExpand ? "collapse" : "expand");
        toggleAllBtn.textContent = shouldExpand ? "Collapse All" : "Expand All";
      });
    }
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

  function initBriefSubmission() {
    const form = document.getElementById("quick-brief-form");
    const feedback = document.getElementById("brief-form-feedback");
    const submitBtn = document.getElementById("brief-submit-btn");
    if (!form || !feedback || !submitBtn) return;

    form.addEventListener("submit", async function (event) {
      event.preventDefault();

      const email = (form.elements.email.value || "").trim();
      const subject = (form.elements.subject.value || "").trim();
      const deadline = (form.elements.deadline.value || "").trim();

      if (!email || !email.includes("@") || !subject || !deadline) {
        feedback.textContent = "Please enter a valid email, subject area, and target deadline.";
        feedback.className = "form-feedback is-error";
        return;
      }

      const csrfToken = form.querySelector("input[name='csrfmiddlewaretoken']")?.value || "";
      const payload = {
        email: email,
        subject: subject,
        academic_level: form.elements.academic_level.value,
        service_type: form.elements.service_type.value,
        deadline: deadline,
        estimated_pages: Number(form.elements.estimated_pages.value || 4),
        notes: (form.elements.notes.value || "").trim(),
      };

      submitBtn.disabled = true;
      submitBtn.textContent = "Submitting Brief...";
      feedback.textContent = "";
      feedback.className = "form-feedback";

      try {
        const response = await fetch(form.getAttribute("action"), {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
            Accept: "application/json",
            "X-Requested-With": "XMLHttpRequest",
            "X-CSRFToken": csrfToken,
          },
          body: JSON.stringify(payload),
        });
        const data = await response.json();

        if (!response.ok || !data.ok) {
          const firstError = data.errors
            ? Object.values(data.errors).flat()[0]
            : data.message || "Unable to submit brief. Please review your details.";
          feedback.textContent = firstError;
          feedback.className = "form-feedback is-error";
          return;
        }

        feedback.textContent = data.message;
        feedback.className = "form-feedback is-success";
        form.reset();
      } catch (_err) {
        feedback.textContent =
          "Network error submitting brief. You can also email support@classassignmenthelp.com.";
        feedback.className = "form-feedback is-error";
      } finally {
        submitBtn.disabled = false;
        submitBtn.textContent = "Request Custom Quote";
      }
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    initMobileNav();
    initServiceFilter();
    initServicePrefill();
    initPricingEstimator();
    initFaqControls();
    initScrollSpy();
    initBriefSubmission();
  });
})();
