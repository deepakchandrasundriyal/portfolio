(function () {
  "use strict";
  const EMAIL = "deepaksundriyal2002@gmail.com", WA = "917428266067";
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const fine = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  const hasIO = "IntersectionObserver" in window;
  if (!reduce && hasIO) document.documentElement.classList.add("motion");
  $("#yr").textContent = new Date().getFullYear();

  /* ---------- Mobile menu ---------- */
  const nav = $("#nav"), btn = $("#menuBtn");
  const setMenu = (open) => { nav.classList.toggle("is-open", open); btn.setAttribute("aria-expanded", String(open)); btn.setAttribute("aria-label", open ? "Close menu" : "Open menu"); };
  btn.addEventListener("click", () => setMenu(!nav.classList.contains("is-open")));
  $$("a", nav).forEach((a) => a.addEventListener("click", () => setMenu(false)));
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") setMenu(false); });

  /* ---------- Current section in the nav ---------- */
  const links = $$('.nav a[href^="#"]');
  if (hasIO) {
    const io = new IntersectionObserver((ens) => ens.forEach((en) => {
      if (en.isIntersecting) links.forEach((a) => a.classList.toggle("is-here", a.getAttribute("href") === "#" + en.target.id));
    }), { rootMargin: "-45% 0px -50% 0px" });
    links.forEach((a) => { const s = $(a.getAttribute("href")); if (s) io.observe(s); });
  }

  /* ---------- Scroll-linked: progress bar and experience line (one rAF loop) ---------- */
  const bar = $(".progress"), tl = $("[data-timeline]"), tlItems = tl ? $$(":scope > li", tl) : [];
  let ticking = false;
  const onScroll = () => {
    ticking = false;
    const h = document.documentElement.scrollHeight - innerHeight;
    bar.style.setProperty("--sp", h > 0 ? (scrollY / h).toFixed(4) : 0);
    if (tl) {
      const r = tl.getBoundingClientRect(), mark = innerHeight * 0.6;
      const p = Math.min(1, Math.max(0, (mark - r.top) / r.height));
      tl.style.setProperty("--tp", p.toFixed(4));
      tlItems.forEach((li) => li.classList.toggle("is-past", li.getBoundingClientRect().top + 34 < mark));
    }
  };
  addEventListener("scroll", () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  addEventListener("resize", onScroll);
  onScroll();

  /* ---------- Reveal on scroll: headings, blocks, staggered groups, counters ---------- */
  $$("[data-split]").forEach((h) => {
    const words = h.textContent.trim().split(/\s+/);
    h.setAttribute("aria-label", h.textContent.trim());
    h.innerHTML = words.map((w, i) => `<span class="w" aria-hidden="true"><span style="--i:${i}">${w}</span></span>`).join(" ");
  });
  $$("[data-stagger]").forEach((g) => [...g.children].forEach((c, i) => c.style.setProperty("--i", i % 6)));

  const countUp = (el) => {
    const final = el.textContent, parts = final.split(/(\d[\d,]*)/);
    if (reduce || parts.length < 2) return;
    const nums = parts.map((p, i) => (i % 2 ? parseInt(p.replace(/,/g, ""), 10) : null));
    const fmt = (n) => n.toLocaleString("en-IN");
    const t0 = performance.now(), dur = 1400;
    const step = (t) => {
      const k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 3);
      el.textContent = parts.map((p, i) => (i % 2 ? fmt(Math.round(nums[i] * e)) : p)).join("");
      if (k < 1) requestAnimationFrame(step); else el.textContent = final;
    };
    requestAnimationFrame(step);
  };

  if (hasIO && !reduce) {
    const ro = new IntersectionObserver((ens) => ens.forEach((en) => {
      if (!en.isIntersecting) return;
      const el = en.target;
      el.classList.add("in");
      $$("[data-count]", el).concat(el.matches("[data-count]") ? [el] : []).forEach(countUp);
      ro.unobserve(el);
    }), { threshold: 0.15, rootMargin: "0px 0px -8% 0px" });
    $$("[data-rv], [data-split], [data-stagger] > *").forEach((el) => ro.observe(el));
  }

  /* ---------- Hero: typed "recently shipped", spotlight and photo depth ---------- */
  const rot = $("[data-rot]");
  if (rot && !reduce) {
    const items = JSON.parse(rot.dataset.rot);
    let i = 0, ch = items[0].length, del = true, wait = 1800;
    const tick = () => {
      const word = items[i];
      if (wait > 0) { wait -= 60; return setTimeout(tick, 60); }
      if (del) { ch--; if (ch <= 0) { del = false; i = (i + 1) % items.length; } }
      else { ch++; if (ch >= items[i].length) { del = true; wait = 1800; } }
      rot.textContent = items[i].slice(0, Math.max(0, ch)) || " ";
      setTimeout(tick, del ? 28 : 55);
    };
    setTimeout(tick, 1400);
  }
  const hero = $(".hero"), photo = $(".hero-photo");
  if (hero && fine && !reduce) {
    hero.addEventListener("pointermove", (e) => {
      const r = hero.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
      hero.style.setProperty("--mx", `${(x * 100).toFixed(1)}%`); hero.style.setProperty("--my", `${(y * 100).toFixed(1)}%`);
      hero.classList.add("is-lit");
      photo.style.setProperty("--ry", `${((x - .5) * 10).toFixed(2)}deg`); photo.style.setProperty("--rx", `${((.5 - y) * 6).toFixed(2)}deg`);
      photo.style.setProperty("--fx", `${((.5 - x) * 18).toFixed(1)}px`); photo.style.setProperty("--fy", `${((.5 - y) * 10).toFixed(1)}px`);
    });
    hero.addEventListener("pointerleave", () => { hero.classList.remove("is-lit"); ["--ry", "--rx", "--fx", "--fy"].forEach((v) => photo.style.removeProperty(v)); });
  }

  /* ---------- Website cards: live scroll preview + 3D tilt ---------- */
  const startScroll = (card) => {
    const view = $(".view", card), img = $(".full", card);
    if (!img.complete || !img.naturalHeight) return;
    const dist = img.getBoundingClientRect().height - view.clientHeight;
    if (dist <= 0) return;
    card.style.setProperty("--dist", `${dist}px`);
    card.style.setProperty("--dur", `${Math.max(4, dist / 260).toFixed(1)}s`);
    card.classList.add("is-scrolling");
  };
  const stopScroll = (card) => card.classList.remove("is-scrolling");
  $$("[data-tilt]").forEach((card) => {
    if (reduce) return;
    const phone = $(".phone", card);
    if (fine) {
      card.addEventListener("pointerenter", () => startScroll(card));
      card.addEventListener("pointermove", (e) => {
        const r = card.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
        card.style.setProperty("--ty", `${(x * 8).toFixed(2)}deg`); card.style.setProperty("--tx", `${(-y * 6).toFixed(2)}deg`);
        phone.style.setProperty("--px", `${(x * 14).toFixed(1)}px`); phone.style.setProperty("--py", `${(y * 10).toFixed(1)}px`);
      });
      card.addEventListener("pointerleave", () => {
        stopScroll(card);
        ["--ty", "--tx"].forEach((v) => card.style.removeProperty(v)); ["--px", "--py"].forEach((v) => phone.style.removeProperty(v));
      });
      card.addEventListener("focus", () => startScroll(card));
      card.addEventListener("blur", () => stopScroll(card));
    }
  });
  // Touch screens: play the preview while a card sits in the middle of the screen
  if (!fine && !reduce && hasIO) {
    const po = new IntersectionObserver((ens) => ens.forEach((en) => (en.isIntersecting ? startScroll(en.target) : stopScroll(en.target))), { rootMargin: "-30% 0px -30% 0px" });
    $$("[data-tilt]").forEach((c) => po.observe(c));
  }

  /* ---------- Magnetic buttons (mouse only) ---------- */
  if (fine && !reduce) {
    $$(".btn").forEach((b) => {
      b.addEventListener("pointermove", (e) => {
        const r = b.getBoundingClientRect();
        b.style.setProperty("--bx", `${((e.clientX - r.left - r.width / 2) * 0.25).toFixed(1)}px`);
        b.style.setProperty("--by", `${((e.clientY - r.top - r.height / 2) * 0.35).toFixed(1)}px`);
      });
      b.addEventListener("pointerleave", () => { b.style.removeProperty("--bx"); b.style.removeProperty("--by"); });
    });
  }

  /* ---------- Website filters ---------- */
  const fbtns = $$(".filters button"), groups = $$(".ind");
  fbtns.forEach((b) => b.addEventListener("click", () => {
    const f = b.dataset.f;
    fbtns.forEach((x) => { const on = x === b; x.classList.toggle("is-on", on); x.setAttribute("aria-pressed", String(on)); });
    groups.forEach((g) => {
      const show = f === "all" || g.dataset.group === f;
      g.hidden = !show;
      if (show && !reduce) {
        $$(".site, [data-stagger] > *", g).forEach((c) => c.classList.add("in"));
        g.classList.remove("is-entering"); void g.offsetWidth; g.classList.add("is-entering");
      }
    });
  }));

  /* ---------- Contact form: opens email or WhatsApp with the message filled in ---------- */
  const form = $("#contactForm"), err = $("#formErr"), msgLabel = $("#msgLabel");
  const labels = { job: "Role and company", freelance: "What do you need built?", other: "Your message" };
  const subjects = { job: "Job opportunity", freelance: "Freelance project", other: "Hello" };
  const F = { name: form.elements.namedItem("name"), email: form.elements.namedItem("email"), msg: form.elements.namedItem("msg") };
  const type = () => form.querySelector("[name=type]:checked").value;
  form.addEventListener("change", (e) => { if (e.target.name === "type") msgLabel.textContent = labels[type()]; });
  $$("[data-type]").forEach((a) => a.addEventListener("click", () => {
    const r = form.querySelector(`[name=type][value="${a.dataset.type}"]`); r.checked = true; msgLabel.textContent = labels[a.dataset.type];
  }));
  const read = () => {
    const name = F.name.value.trim(), email = F.email.value.trim(), msg = F.msg.value.trim();
    const bad = [];
    F.name.classList.toggle("bad", !name); if (!name) bad.push("your name");
    const okMail = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
    F.email.classList.toggle("bad", !okMail); if (!okMail) bad.push("a valid email");
    F.msg.classList.toggle("bad", !msg); if (!msg) bad.push("a message");
    err.hidden = !bad.length;
    if (bad.length) { err.textContent = "Please add " + bad.join(", ").replace(/, ([^,]*)$/, " and $1") + "."; form.querySelector(".bad").focus(); return null; }
    return { name, email, msg, t: type() };
  };
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const d = read(); if (!d) return;
    const body = `Hi Deepak,\n\n${d.msg}\n\n${d.name}\n${d.email}`;
    location.href = `mailto:${EMAIL}?subject=${encodeURIComponent(subjects[d.t] + " from " + d.name)}&body=${encodeURIComponent(body)}`;
  });
  $("#waBtn").addEventListener("click", () => {
    const d = read(); if (!d) return;
    const text = `Hi Deepak, I'm ${d.name} (${d.email}). ${subjects[d.t]}:\n${d.msg}`;
    window.open(`https://wa.me/${WA}?text=${encodeURIComponent(text)}`, "_blank", "noopener");
  });
})();
