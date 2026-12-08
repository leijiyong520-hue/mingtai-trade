(() => {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));

  /* header */
  const header = $(".header");
  const onScroll = () => header && header.classList.toggle("scrolled", window.scrollY > 8);
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  /* mobile menu */
  const menu = document.createElement("div");
  menu.className = "mobile-menu";
  menu.id = "mobileMenu";
  menu.setAttribute("aria-hidden", "true");
  menu.innerHTML = `
    <button class="menu-close" type="button" aria-label="Close menu">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M5 5l14 14M19 5L5 19"/></svg>
    </button>
    <a href="products.html">Products <span>14</span></a>
    <a href="capabilities.html">Capabilities <span>04</span></a>
    <a href="trade.html">Trade program <span>03</span></a>
    <a href="applications.html">Applications <span>04</span></a>
    <a href="resources.html">Resources <span>PDF</span></a>
    <a href="company.html">Company <span>ISO</span></a>
    <a class="btn btn--red" href="contact.html">Request a quote <span aria-hidden="true">→</span></a>`;
  document.body.appendChild(menu);

  const setMenu = (open) => {
    menu.classList.toggle("open", open);
    menu.setAttribute("aria-hidden", String(!open));
    document.body.classList.toggle("lock", open);
    $$("[data-menu-open]").forEach((b) => b.setAttribute("aria-expanded", String(open)));
  };
  $$("[data-menu-open]").forEach((b) => b.addEventListener("click", () => setMenu(true)));
  $(".menu-close", menu).addEventListener("click", () => setMenu(false));
  $$("a", menu).forEach((a) => a.addEventListener("click", () => setMenu(false)));
  window.addEventListener("keydown", (e) => { if (e.key === "Escape") setMenu(false); });

  /* reveal */
  const reveals = $$(".reveal");
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.06 });
    reveals.forEach((el) => io.observe(el));
  } else {
    reveals.forEach((el) => el.classList.add("in"));
  }

  /* catalog filters */
  const grid = $("#catalogGrid");
  if (grid) {
    const buttons = $$("[data-cat-filter]");
    const apply = (cat) => {
      buttons.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.catFilter === cat)));
      let n = 0;
      $$(".catalog-card", grid).forEach((card) => {
        const show = cat === "all" || card.dataset.cat === cat;
        card.style.display = show ? "" : "none";
        if (show) n += 1;
      });
      const count = $("#catCount");
      if (count) count.textContent = n + (n === 1 ? " family" : " families");
    };
    buttons.forEach((b) => b.addEventListener("click", () => apply(b.dataset.catFilter)));
    if (location.hash) {
      const h = location.hash.slice(1);
      const target = buttons.find((b) => b.dataset.catFilter === h);
      if (target) apply(h);
    }
  }

  /* RFQ forms (demo) */
  $$("form[data-rfq]").forEach((form) => {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const required = $$("input[required]", form);
      for (const input of required) {
        if (!input.value.trim()) {
          input.focus();
          input.style.borderBottomColor = "#c33b2e";
          return;
        }
        input.style.borderBottomColor = "";
      }
      const email = $('input[type="email"]', form);
      if (email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value)) {
        email.focus();
        email.style.borderBottomColor = "#c33b2e";
        return;
      }
      const success = form.nextElementSibling;
      form.style.display = "none";
      if (success) {
        success.style.display = "block";
        success.scrollIntoView({ behavior: "smooth", block: "center" });
      }
    });
  });
})();
