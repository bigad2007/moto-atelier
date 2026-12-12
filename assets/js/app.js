/* MOTO ATELIER — front-end */
(() => {
  "use strict";

  const I18N = window.MOTO_I18N || {};
  const LANGS = ["ko", "en", "ja", "zh"];
  const LANG_LABEL = { ko: "KO", en: "EN", ja: "JA", zh: "ZH" };
  const GEO_MAP = { KR: "ko", JP: "ja", CN: "zh", TW: "zh", HK: "zh", MO: "zh", SG: "zh" };

  const state = { lang: "ko", brand: "all", era: "all", cc: "all", query: "", sort: "year-desc", compare: [], saved: [], savedOnly: false };
  const COMPARE_MAX = 3;
  const CC_BANDS = { small: [0, 400], mid: [401, 750], litre: [751, 1000], open: [1001, Infinity] };
  let BIKES = [];
  let BRANDS = [];
  let manualLang = false;

  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));
  const escapeHtml = (s = "") =>
    String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  /* ---------- i18n ---------- */
  function t(key, vars) {
    const dict = I18N[state.lang] || I18N.ko || {};
    let s = dict[key];
    if (s == null) s = (I18N.ko || {})[key];
    if (s == null) return key;
    if (vars) Object.keys(vars).forEach((k) => { s = s.replace(new RegExp("\\{" + k + "\\}", "g"), vars[k]); });
    return s;
  }

  function applyStatic() {
    const dict = I18N[state.lang] || {};
    document.documentElement.lang = dict["html.lang"] || state.lang;
    document.title = t("meta.title");
    const desc = $("#metaDesc");
    if (desc) desc.setAttribute("content", t("meta.desc"));
    const ogt = $("#ogTitle"), ogd = $("#ogDesc");
    if (ogt) ogt.setAttribute("content", t("meta.title"));
    if (ogd) ogd.setAttribute("content", t("meta.desc"));

    $$("[data-i18n]").forEach((el) => { el.textContent = t(el.dataset.i18n); });
    $$("[data-i18n-html]").forEach((el) => { el.innerHTML = t(el.dataset.i18nHtml); });
    $$("[data-i18n-aria]").forEach((el) => { el.setAttribute("aria-label", t(el.dataset.i18nAria)); });

    const search = $("#searchInput");
    if (search) { search.placeholder = t("search.placeholder"); search.setAttribute("aria-label", t("search.aria")); }
    const clear = $("#searchClear");
    if (clear) clear.setAttribute("aria-label", t("search.clear"));
    const eraTabs = $("#eraTabs");
    if (eraTabs) eraTabs.setAttribute("aria-label", t("era.aria"));
    const sort = $("#sortSelect");
    if (sort) sort.setAttribute("aria-label", t("sort.aria"));
    const rand = $("#randomBtn");
    if (rand) rand.setAttribute("aria-label", t("random.aria"));
    const navToggle = $("#navToggle");
    if (navToggle) navToggle.setAttribute("aria-label", t("nav.open"));
    const nav = $(".nav");
    if (nav) nav.setAttribute("aria-label", t("nav.aria"));
    $("#langCode").textContent = LANG_LABEL[state.lang] || "EN";
    $$("#langMenu li").forEach((li) => li.setAttribute("aria-selected", String(li.dataset.lang === state.lang)));
    $("#langBtn").setAttribute("aria-label", t("lang.label"));
    const closeBtn = $(".modal-close");
    if (closeBtn) closeBtn.setAttribute("aria-label", t("modal.close"));
    $("#galleryPrev").setAttribute("aria-label", t("modal.prev"));
    $("#galleryNext").setAttribute("aria-label", t("modal.next"));
    const shareBtn = $("#modalShare");
    if (shareBtn) shareBtn.setAttribute("aria-label", t("modal.shareAria"));
  }

  function setLang(lang, { manual = false } = {}) {
    if (!LANGS.includes(lang)) lang = "en";
    if (manual) {
      manualLang = true;
      try { localStorage.setItem("motoAtelier.lang", lang); } catch (e) {}
    }
    if (lang === state.lang) return;
    state.lang = lang;
    applyStatic();
    refreshAll();
  }

  function navLang() {
    const list = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || "ko"];
    for (const raw of list) {
      const l = String(raw).toLowerCase();
      if (l.startsWith("ko")) return "ko";
      if (l.startsWith("ja")) return "ja";
      if (l.startsWith("zh")) return "zh";
      if (l.startsWith("en")) return "en";
    }
    return "en";
  }

  function withTimeout(url, ms) {
    const ctrl = new AbortController();
    const timer = setTimeout(() => ctrl.abort(), ms);
    return fetch(url, { signal: ctrl.signal, cache: "no-store" })
      .then((r) => (r.ok ? r.json() : null))
      .finally(() => clearTimeout(timer));
  }

  async function detectCountry() {
    try {
      const d = await withTimeout("https://ipapi.co/json/", 2600);
      if (d && d.country_code) return String(d.country_code).toUpperCase();
    } catch (e) {}
    try {
      const d = await withTimeout("https://ipwho.is/", 2600);
      if (d && d.success && d.country_code) return String(d.country_code).toUpperCase();
    } catch (e) {}
    return null;
  }

  function savedLang() {
    try { const v = localStorage.getItem("motoAtelier.lang"); return LANGS.includes(v) ? v : null; } catch (e) { return null; }
  }

  /* ---------- formatting ---------- */
  const num = (n) => new Intl.NumberFormat(state.lang === "ko" ? "ko-KR" : state.lang === "ja" ? "ja-JP" : state.lang === "zh" ? "zh-CN" : "en-US").format(n);

  function compactPrice(n, awaitingPrice) {
    if (n == null) return awaitingPrice ? t("card.priceTba") : t("card.discontinued");
    if (state.lang === "ko") {
      if (n >= 100000000) {
        const eok = Math.floor(n / 100000000);
        const man = Math.round((n % 100000000) / 10000);
        return man ? `${eok}억 ${man.toLocaleString("ko-KR")}만 원` : `${eok}억 원`;
      }
      return `${Math.round(n / 10000).toLocaleString("ko-KR")}만 원`;
    }
    return "₩" + num(n);
  }

  function fullPrice(n, awaitingPrice) {
    if (n == null) return awaitingPrice ? t("modal.priceTba") : t("modal.classicPrice");
    if (state.lang === "ko") return `${num(n)}원`;
    return "₩" + num(n);
  }

  function yearLabel(y) {
    if (state.lang === "ko") return `${y}년형`;
    if (state.lang === "ja") return `${y}年式`;
    if (state.lang === "zh") return `${y} 年款`;
    return String(y);
  }

  const content = (b, key) => {
    const i = b.i18n && b.i18n[state.lang];
    if (i && i[key] != null) return i[key];
    return b[key];
  };

  /* ---------- rendering ---------- */
  function renderHero() {
    const curated = BIKES.filter((b) => b.hero);
    const landscape = (b) => (b.imageW || 1) / (b.imageH || 1) >= 1.25;
    let pool = curated.filter(landscape);
    if (pool.length < 3) pool = curated.length ? curated : BIKES.filter((b) => b.year >= 2024 && landscape(b));
    const featured = pool
      .slice()
      .sort((a, b) => (a.heroOrder || 99) - (b.heroOrder || 99) || b.year - a.year || a.id.localeCompare(b.id))
      .slice(0, 5);
    if (!featured.length) return;
    const img = $("#heroImage");
    const cap = $("#heroCaption");
    let i = 0;
    const show = () => {
      const b = featured[i % featured.length];
      img.style.animation = "none";
      void img.offsetWidth;
      img.src = b.image;
      img.alt = `${b.brandName} ${b.model}`;
      img.style.animation = "kenburns 26s cubic-bezier(0.22,0.61,0.36,1) both";
      cap.textContent = `${b.brandName} · ${b.model}`;
      i += 1;
    };
    show();
    if (featured.length > 1) setInterval(show, 9000);
  }

  function renderLatest() {
    const rail = $("#latestRail");
    const items = BIKES.filter((b) => b.year >= 2026)
      .sort((a, b) => b.year - a.year || (b.addedAt || "").localeCompare(a.addedAt || ""))
      .slice(0, 8);
    rail.innerHTML = items
      .map(
        (b) => `
      <article class="spot" role="listitem" tabindex="0" data-id="${b.id}" aria-label="${escapeHtml(b.brandName)} ${escapeHtml(b.model)}">
        <img src="${b.image}" alt="${escapeHtml(b.brandName)} ${escapeHtml(b.model)}" loading="lazy" decoding="async">
        <div class="spot-veil"></div>
        <span class="spot-flag">${b.year}</span>
        <div class="spot-body">
          <p class="spot-brand">${escapeHtml(b.brandName)}</p>
          <h3 class="spot-name">${escapeHtml(b.model)}</h3>
          <p class="spot-meta">${num(b.displacement)} cc · ${escapeHtml(content(b, "power"))}</p>
        </div>
      </article>`
      )
      .join("");
    $$(".spot", rail).forEach((el) => {
      const open = () => openModal(el.dataset.id);
      el.addEventListener("click", open);
      el.addEventListener("keydown", (e) => {
        if (e.key === "Enter" || e.key === " ") { e.preventDefault(); open(); }
      });
    });
  }

  function renderBrands() {
    const grid = $("#brandGrid");
    const counts = BIKES.reduce((acc, b) => ((acc[b.brand] = (acc[b.brand] || 0) + 1), acc), {});
    grid.innerHTML = BRANDS.map(
      (br) => `
      <button class="brand-tile${state.brand === br.slug ? " is-active" : ""}" data-brand="${br.slug}" aria-pressed="${state.brand === br.slug}">
        <span class="brand-name">${escapeHtml(br.name)}</span>
        <span class="brand-count">${t("brands.count", { n: counts[br.slug] || 0 })}</span>
        <span class="arrow" aria-hidden="true">→</span>
      </button>`
    ).join("");
    $$(".brand-tile", grid).forEach((el) =>
      el.addEventListener("click", () => {
        state.brand = state.brand === el.dataset.brand ? "all" : el.dataset.brand;
        renderBrands();
        applyFilters();
        const target = document.getElementById("collection");
        if (target) target.scrollIntoView({ behavior: "smooth", block: "start" });
      })
    );
  }

  function haystack(b) {
    const langs = ["ko", "en", "ja", "zh"];
    const bits = [b.model, b.brandName, b.brandKo, b.keywords, b.year];
    langs.forEach((l) => {
      const i = b.i18n && b.i18n[l];
      if (i) bits.push(i.category, i.summary, (i.highlights || []).join(" "));
    });
    bits.push(b.category, b.engine);
    return bits.filter(Boolean).join(" ").toLowerCase();
  }

  function filtered() {
    const q = state.query.trim().toLowerCase();
    let list = BIKES.filter((b) => {
      if (state.brand !== "all" && b.brand !== state.brand) return false;
      if (state.era !== "all" && b.era !== state.era) return false;
      if (state.cc !== "all") {
        const band = CC_BANDS[state.cc];
        if (!band || b.displacement < band[0] || b.displacement > band[1]) return false;
      }
      if (state.savedOnly && !state.saved.includes(b.id)) return false;
      if (q && !haystack(b).includes(q)) return false;
      return true;
    });
    switch (state.sort) {
      case "added": list.sort((a, b) => (b.addedAt || "").localeCompare(a.addedAt || "") || b.year - a.year); break;
      case "year-asc": list.sort((a, b) => a.year - b.year || a.model.localeCompare(b.model)); break;
      case "price-desc": list.sort((a, b) => (b.price ?? -1) - (a.price ?? -1)); break;
      case "price-asc": list.sort((a, b) => (a.price ?? Number.MAX_SAFE_INTEGER) - (b.price ?? Number.MAX_SAFE_INTEGER)); break;
      case "brand": list.sort((a, b) => a.brandName.localeCompare(b.brandName) || b.year - a.year); break;
      default: list.sort((a, b) => b.year - a.year || a.brandName.localeCompare(b.brandName));
    }
    return list;
  }

  function renderCards() {
    const list = filtered();
    const grid = $("#cardGrid");
    $("#resultCount").textContent = t("collection.count", { n: list.length });
    const empty = $("#emptyState");
    empty.hidden = list.length > 0;
    if (!list.length) {
      empty.textContent = state.savedOnly && !state.saved.length ? t("saved.empty") : t("empty");
      grid.innerHTML = "";
    }
    else {
      grid.innerHTML = list
        .map(
          (b) => `
      <article class="card" tabindex="0" data-id="${b.id}" aria-label="${escapeHtml(b.brandName)} ${escapeHtml(b.model)} — ${escapeHtml(t("card.open"))}">
        <div class="card-media">
          <img src="${b.image}" alt="${escapeHtml(b.brandName)} ${escapeHtml(b.model)}" loading="lazy" decoding="async">
          <span class="card-year">${b.year}</span>
          <button class="card-compare" type="button" data-compare="${b.id}" aria-pressed="false" aria-label="${escapeHtml(t("compare.add"))}">
            <span class="card-compare-mark" aria-hidden="true">+</span><span class="card-compare-label">${escapeHtml(t("compare.add"))}</span>
          </button>
          <button class="card-fav" type="button" data-fav="${b.id}" aria-pressed="false" aria-label="${escapeHtml(t("saved.add"))}">
            <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20.4l-1.4-1.3C5.5 14.5 2 11.4 2 7.8 2 5 4.2 2.8 7 2.8c1.6 0 3.1.7 4 1.9.9-1.2 2.4-1.9 4-1.9 2.8 0 5 2.2 5 5 0 3.6-3.5 6.7-8.6 11.3L12 20.4z"></path></svg>
          </button>
          ${b.gallery && b.gallery.length > 1 ? `<span class="card-shots"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="6" width="14" height="12" rx="1"></rect><path d="M7 3h12a2 2 0 0 1 2 2v10"></path></svg>${b.gallery.length}</span>` : ""}
        </div>
        <div class="card-body">
          <p class="card-brand">${escapeHtml(b.brandName)}</p>
          <h3 class="card-name">${escapeHtml(b.model)}</h3>
          <p class="card-specs"><span>${num(b.displacement)} cc</span><span>${escapeHtml(content(b, "power"))}</span><span>${escapeHtml(content(b, "category"))}</span></p>
          <div class="card-foot">
            <span class="card-price${b.price == null ? (b.priceState === "tba" ? " is-tba" : " is-classic") : ""}">${compactPrice(b.price, b.priceState === "tba")}</span>
            <span class="card-open">${t("card.view")}</span>
          </div>
        </div>
      </article>`
        )
        .join("");
    }

    $$(".card", grid).forEach((el, idx) => {
      const delay = Math.min(idx * 30, 280);
      el.style.transitionDelay = `${delay}ms`;
      setTimeout(() => { el.style.transitionDelay = "0ms"; }, delay + 1000);
      const open = () => openModal(el.dataset.id);
      el.addEventListener("click", open);
      el.addEventListener("keydown", (e) => {
        if (e.key === "Enter" || e.key === " ") { e.preventDefault(); open(); }
      });
      const cmp = el.querySelector(".card-compare");
      if (cmp) {
        cmp.addEventListener("click", (e) => { e.stopPropagation(); toggleCompare(cmp.dataset.compare); });
        cmp.addEventListener("keydown", (e) => e.stopPropagation());
        cmp.addEventListener("pointerdown", (e) => e.stopPropagation());
      }
      const fav = el.querySelector(".card-fav");
      if (fav) {
        fav.addEventListener("click", (e) => { e.stopPropagation(); toggleSaved(fav.dataset.fav); });
        fav.addEventListener("keydown", (e) => e.stopPropagation());
        fav.addEventListener("pointerdown", (e) => e.stopPropagation());
      }
      requestAnimationFrame(() => el.classList.add("is-in"));
    });

    const chip = $("#activeBrandChip");
    const active = BRANDS.find((b) => b.slug === state.brand);
    if (active) {
      chip.hidden = false;
      chip.textContent = active.name;
    } else {
      chip.hidden = true;
    }
    const ccChip = $("#activeCcChip");
    if (ccChip) {
      ccChip.hidden = state.cc === "all";
      if (state.cc !== "all") ccChip.textContent = t("cc." + state.cc);
    }
    $("#activeFilters").hidden = !(active || state.cc !== "all" || state.era !== "all" || state.query || state.savedOnly);
    compareSync();
    savedSync();
  }

  function applyFilters() {
    renderCards();
    $$(".era-tab").forEach((tab) => {
      const on = tab.dataset.era === state.era;
      tab.classList.toggle("is-active", on);
      tab.setAttribute("aria-selected", String(on));
    });
    $$(".cc-tab").forEach((tab) => {
      const on = tab.dataset.cc === state.cc;
      tab.classList.toggle("is-active", on);
      tab.setAttribute("aria-pressed", String(on));
    });
  }

  function refreshAll() {
    if (!BIKES.length) return;
    renderLatest();
    renderBrands();
    applyFilters();
    const open = $("#bikeModal");
    if (open && !open.hidden && currentBike) paintModal(currentBike);
  }

  /* ---------- compare ---------- */
  function savedCompare() {
    try {
      const v = JSON.parse(localStorage.getItem("motoAtelier.compare") || "[]");
      return Array.isArray(v) ? v.filter((id) => BIKES.some((b) => b.id === id)).slice(0, COMPARE_MAX) : [];
    } catch (e) { return []; }
  }

  function toggleCompare(id) {
    if (!BIKES.some((b) => b.id === id)) return;
    const i = state.compare.indexOf(id);
    if (i >= 0) state.compare.splice(i, 1);
    else if (state.compare.length < COMPARE_MAX) state.compare.push(id);
    try { localStorage.setItem("motoAtelier.compare", JSON.stringify(state.compare)); } catch (e) {}
    compareSync();
  }

  function compareSync() {
    $$(".card").forEach((card) => {
      const btn = card.querySelector(".card-compare");
      if (!btn) return;
      const on = state.compare.includes(card.dataset.id);
      btn.classList.toggle("is-on", on);
      btn.setAttribute("aria-pressed", String(on));
      btn.setAttribute("aria-label", on ? t("compare.remove") : t("compare.add"));
      const mark = btn.querySelector(".card-compare-mark");
      const label = btn.querySelector(".card-compare-label");
      if (mark) mark.textContent = on ? "✓" : "+";
      if (label) label.textContent = on ? t("compare.added") : t("compare.add");
    });
    const modalBtn = $("#modalCompare");
    if (modalBtn && currentBike) {
      const on = state.compare.includes(currentBike.id);
      modalBtn.classList.toggle("is-on", on);
      modalBtn.setAttribute("aria-pressed", String(on));
      modalBtn.textContent = on ? t("compare.added") : t("compare.add");
    }
    renderTray();
    const cmpModal = $("#compareModal");
    if (cmpModal && !cmpModal.hidden) paintCompare();
  }

  function renderTray() {
    const tray = $("#compareTray");
    if (!tray) return;
    const bikes = state.compare.map((id) => BIKES.find((b) => b.id === id)).filter(Boolean);
    tray.hidden = bikes.length === 0;
    document.body.classList.toggle("has-compare", bikes.length > 0);
    const count = $("#compareCount");
    if (count) count.textContent = t("compare.tray", { n: bikes.length });
    const open = $("#compareOpen");
    if (open) { open.disabled = bikes.length < 2; open.textContent = t("compare.open"); }
    const clear = $("#compareClear");
    if (clear) clear.textContent = t("compare.clear");
    const slots = $("#compareSlots");
    if (!slots) return;
    slots.innerHTML = bikes
      .map(
        (b) => `
      <button class="compare-slot" type="button" data-remove="${b.id}" aria-label="${escapeHtml(t("compare.remove"))}">
        <img src="${b.image}" alt="" loading="lazy" decoding="async"><span>${escapeHtml(b.model)}</span><i aria-hidden="true">×</i>
      </button>`
      )
      .join("");
    $$("[data-remove]", slots).forEach((el) => el.addEventListener("click", () => toggleCompare(el.dataset.remove)));
  }

  const COMPARE_ROWS = [
    ["spec.displacement", (b) => `${num(b.displacement)} cc`],
    ["spec.power", (b) => content(b, "power")],
    ["spec.torque", (b) => b.torque],
    ["spec.topSpeed", (b) => content(b, "topSpeed") || t("spec.notPublished")],
    ["spec.weight", (b) => `${num(b.weight)} kg`],
    ["spec.year", (b) => yearLabel(b.year)],
    ["spec.category", (b) => content(b, "category")],
    ["modal.priceLabel", (b) => compactPrice(b.price, b.priceState === "tba")],
  ];

  function paintCompare() {
    const table = $("#compareTable");
    if (!table) return;
    const bikes = state.compare.map((id) => BIKES.find((b) => b.id === id)).filter(Boolean);
    if (bikes.length < 2) return;
    const head = `<thead><tr><th class="row-label" scope="col" aria-hidden="true"></th>${bikes
      .map(
        (b) => `<th scope="col"><figure class="compare-bike">
          <img src="${b.image}" alt="${escapeHtml(b.brandName)} ${escapeHtml(b.model)}">
          <figcaption><span class="compare-brand">${escapeHtml(b.brandName)}</span>
          <span class="compare-model">${escapeHtml(b.model)}</span>
          <span class="compare-era">${escapeHtml(t("era." + b.era))} · ${b.year}</span></figcaption>
        </figure></th>`
      )
      .join("")}</tr></thead>`;
    const body = COMPARE_ROWS.map(
      ([key, fn]) => `<tr><th class="row-label" scope="row">${escapeHtml(t(key))}</th>${bikes
        .map((b) => `<td>${escapeHtml(String(fn(b) ?? "—"))}</td>`)
        .join("")}</tr>`
    ).join("");
    table.innerHTML = head + `<tbody>${body}</tbody>`;
  }

  function openCompare() {
    if (state.compare.length < 2) return;
    paintCompare();
    const modal = $("#compareModal");
    if (!modal || modal.hidden === false) return;
    modal.hidden = false;
    document.body.classList.add("no-scroll");
    const close = $(".compare-close", modal);
    if (close) close.focus({ preventScroll: true });
  }

  function closeCompare() {
    const modal = $("#compareModal");
    if (!modal || modal.hidden) return;
    modal.hidden = true;
    const bikeModal = $("#bikeModal");
    if (!bikeModal || bikeModal.hidden) document.body.classList.remove("no-scroll");
  }

  /* ---------- saved ---------- */
  const SAVED_KEY = "motoAtelier.saved";

  function savedList() {
    try {
      const v = JSON.parse(localStorage.getItem(SAVED_KEY) || "[]");
      return Array.isArray(v) ? v.filter((id) => BIKES.some((b) => b.id === id)) : [];
    } catch (e) {
      // A blocked or corrupt storage entry simply means nothing is saved yet.
      return [];
    }
  }

  function toggleSaved(id) {
    if (!BIKES.some((b) => b.id === id)) return;
    const i = state.saved.indexOf(id);
    if (i >= 0) state.saved.splice(i, 1);
    else state.saved.push(id);
    try { localStorage.setItem(SAVED_KEY, JSON.stringify(state.saved)); } catch (e) {}
    if (state.savedOnly) renderCards();
    else savedSync();
  }

  function savedSync() {
    $$(".card").forEach((card) => {
      const btn = card.querySelector(".card-fav");
      if (!btn) return;
      const on = state.saved.includes(card.dataset.id);
      btn.classList.toggle("is-on", on);
      btn.setAttribute("aria-pressed", String(on));
      btn.setAttribute("aria-label", on ? t("saved.remove") : t("saved.add"));
    });
    const modalBtn = $("#modalFav");
    if (modalBtn) {
      const on = Boolean(currentBike) && state.saved.includes(currentBike.id);
      modalBtn.classList.toggle("is-on", on);
      modalBtn.setAttribute("aria-pressed", String(on));
      modalBtn.setAttribute("aria-label", on ? t("saved.remove") : t("saved.add"));
    }
    const toggle = $("#savedToggle");
    if (toggle) {
      toggle.classList.toggle("is-active", state.savedOnly);
      toggle.setAttribute("aria-pressed", String(state.savedOnly));
      toggle.setAttribute("aria-label", t("saved.toggleAria"));
    }
    const count = $("#savedCount");
    if (count) count.textContent = String(state.saved.length);
  }

  /* ---------- modal + gallery ---------- */
  let lastFocus = null;
  let currentBike = null;
  let gIndex = 0;

  function angleLabel(a) { return t("angle." + a); }

  function fitStage() {
    const stage = $("#galleryStage");
    if (!stage) return;
    if (window.innerWidth <= 960) { stage.style.height = ""; return; }
    const slides = stage.querySelectorAll(".gallery-slide img");
    const img = slides[gIndex];
    if (!img) return;
    let tries = 0;
    const apply = () => {
      const w = stage.clientWidth;
      if (!w) {
        if (tries++ < 30) window.requestAnimationFrame(apply);
        return;
      }
      const ratio = img.naturalWidth && img.naturalHeight ? img.naturalWidth / img.naturalHeight : 1.5;
      const maxH = Math.min(window.innerHeight * 0.66, 660);
      stage.style.height = Math.round(Math.max(340, Math.min(maxH, w / ratio))) + "px";
    };
    if (img.complete && img.naturalWidth) apply();
    else img.addEventListener("load", apply, { once: true });
  }

  function paintGallery() {
    const track = $("#galleryTrack");
    track.style.transform = `translate3d(${-gIndex * 100}%,0,0)`;
    $$(".gallery-thumb").forEach((th, i) => {
      const on = i === gIndex;
      th.classList.toggle("is-active", on);
      th.setAttribute("aria-selected", String(on));
    });
    const g = currentBike.gallery || [];
    const cur = g[gIndex] || {};
    $("#galleryAngle").textContent = angleLabel(cur.angle || "front34");
    $("#modalCredit").innerHTML = cur.page
      ? `${t("modal.photo")}: ${escapeHtml(cur.author || "Wikimedia Commons")} · ${escapeHtml(cur.license || "")} · ${t("modal.via")} <a href="${cur.page}" target="_blank" rel="noopener">Wikimedia Commons</a>`
      : "";
    $("#galleryCount").textContent = `${gIndex + 1} / ${g.length}`;
    $("#galleryPrev").disabled = g.length < 2;
    $("#galleryNext").disabled = g.length < 2;
    fitStage();
  }

  function goGallery(delta) {
    const g = currentBike.gallery || [];
    if (!g.length) return;
    gIndex = (gIndex + delta + g.length) % g.length;
    paintGallery();
  }

  function paintModal(b) {
    const g = b.gallery || [{ src: b.image, angle: "front34" }];
    $("#galleryTrack").innerHTML = g
      .map(
        (im, i) => `<div class="gallery-slide" data-i="${i}">
          <img src="${im.src}" alt="${escapeHtml(b.brandName)} ${escapeHtml(b.model)} — ${escapeHtml(angleLabel(im.angle || "front34"))}" ${i === 0 ? "" : 'loading="lazy"'} decoding="async">
        </div>`
      )
      .join("");
    $("#galleryThumbs").innerHTML = g
      .map(
        (im, i) => `<button class="gallery-thumb" role="tab" data-i="${i}" aria-selected="false" aria-label="${escapeHtml(angleLabel(im.angle || "front34"))}">
          <img src="${im.src}" alt="" loading="lazy" decoding="async">
        </button>`
      )
      .join("");
    $$(".gallery-thumb").forEach((th) =>
      th.addEventListener("click", () => { gIndex = Number(th.dataset.i); paintGallery(); })
    );

    $("#modalEra").textContent = t("era." + b.era);
    $("#modalBrand").textContent = b.brandName;
    $("#modalTitle").textContent = b.model;
    $("#modalSummary").textContent = content(b, "summary");

    const rows = [
      ["spec.displacement", `${num(b.displacement)} cc`],
      ["spec.power", content(b, "power")],
      ["spec.torque", b.torque],
      ["spec.topSpeed", content(b, "topSpeed") || t("spec.notPublished")],
      ["spec.weight", `${num(b.weight)} kg`],
      ["spec.engine", content(b, "engine")],
      ["spec.year", yearLabel(b.year)],
      ["spec.category", content(b, "category")],
    ];
    $("#specGrid").innerHTML = rows
      .map(([k, v]) => `<div class="spec"><dt>${t(k)}</dt><dd>${escapeHtml(String(v))}</dd></div>`)
      .join("");

    $("#priceLabel").textContent = t("modal.priceLabel");
    $("#modalPrice").textContent = fullPrice(b.price, b.priceState === "tba");
    $("#modalPriceNote").textContent =
      b.price == null
        ? b.priceState === "tba"
          ? t("modal.priceTbaNote")
          : t("modal.classicNote")
        : t("modal.priceNote");
    $("#modalHighlights").innerHTML = (content(b, "highlights") || []).map((h) => `<li>${escapeHtml(h)}</li>`).join("");

    const also = BIKES.filter((x) => x.brand === b.brand && x.id !== b.id)
      .sort((a, c) => c.year - a.year || a.model.localeCompare(c.model))
      .slice(0, 3);
    const alsoBox = $("#modalAlso");
    alsoBox.hidden = also.length === 0;
    $("#modalAlsoRail").innerHTML = also
      .map(
        (x) => `<button class="also-card" type="button" data-open="${x.id}">
          <span class="also-thumb"><img src="${x.image}" alt="" loading="lazy" decoding="async"></span>
          <span class="also-text"><strong>${escapeHtml(x.model)}</strong><small>${escapeHtml(yearLabel(x.year))} · ${escapeHtml(content(x, "category"))}</small></span>
        </button>`
      )
      .join("");
    $$(".also-card", alsoBox).forEach((el) => el.addEventListener("click", () => openModal(el.dataset.open)));

    const link = $("#modalLink");
    link.href = b.officialUrl;
    link.textContent = `${t("modal.official")} →`;

    paintGallery();
  }

  function openModal(id) {
    const b = BIKES.find((x) => x.id === id);
    if (!b) return;
    lastFocus = document.activeElement;
    currentBike = b;
    gIndex = 0;
    resetShareButton();
    paintModal(b);
    const modal = $("#bikeModal");
    modal.hidden = false;
    document.body.classList.add("no-scroll");
    $("#modalBody").scrollTop = 0;
    $(".modal-close", modal).focus({ preventScroll: true });
    compareSync();
    savedSync();
    try { history.replaceState(null, "", `#bike=${b.id}`); } catch (e) {}
  }

  /* ---------- a machine at random ---------- */
  let lastRandom = "";

  function openRandom() {
    const pool = filtered();
    const list = pool.length ? pool : BIKES;
    if (!list.length) return;
    const choices = list.length > 1 ? list.filter((b) => b.id !== lastRandom) : list;
    const pick = choices[Math.floor(Math.random() * choices.length)];
    if (!pick) return;
    lastRandom = pick.id;
    openModal(pick.id);
  }

  function closeModal() {
    const modal = $("#bikeModal");
    if (!modal || modal.hidden) return;
    modal.hidden = true;
    currentBike = null;
    document.body.classList.remove("no-scroll");
    try { history.replaceState(null, "", location.pathname + location.search); } catch (e) {}
    if (lastFocus && typeof lastFocus.focus === "function") lastFocus.focus({ preventScroll: true });
  }

  /* ---------- share ---------- */
  let shareTimer = 0;

  function resetShareButton() {
    const btn = $("#modalShare");
    if (!btn) return;
    clearTimeout(shareTimer);
    btn.textContent = t("modal.copyLink");
    btn.classList.remove("is-done", "is-url");
  }

  async function copyShareLink() {
    const b = currentBike;
    const btn = $("#modalShare");
    if (!b || !btn) return;
    const url = `${location.origin}${location.pathname}#bike=${b.id}`;
    try {
      await navigator.clipboard.writeText(url);
      btn.textContent = t("modal.linkCopied");
      btn.classList.add("is-done");
    } catch (err) {
      btn.textContent = `${t("modal.linkManual")} — ${url}`;
      btn.classList.remove("is-done");
      btn.classList.add("is-url");
    }
    clearTimeout(shareTimer);
    shareTimer = setTimeout(resetShareButton, 4600);
  }

  function bindGallery() {
    $("#galleryPrev").addEventListener("click", (e) => { e.stopPropagation(); goGallery(-1); });
    $("#galleryNext").addEventListener("click", (e) => { e.stopPropagation(); goGallery(1); });

    const stage = $("#galleryStage");
    let sx = 0, sy = 0, dragging = false;
    stage.addEventListener("pointerdown", (e) => {
      if (e.pointerType === "mouse" && e.button !== 0) return;
      dragging = true; sx = e.clientX; sy = e.clientY;
    });
    stage.addEventListener("pointerup", (e) => {
      if (!dragging) return;
      dragging = false;
      const dx = e.clientX - sx, dy = e.clientY - sy;
      if (Math.abs(dx) > 44 && Math.abs(dx) > Math.abs(dy)) goGallery(dx < 0 ? 1 : -1);
    });
    stage.addEventListener("pointercancel", () => { dragging = false; });
  }

  /* ---------- shell ---------- */
  function bindShell() {
    const header = $("#siteHeader");
    const onScroll = () => header.classList.toggle("is-scrolled", window.scrollY > 40);
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();

    $("#navToggle").addEventListener("click", () => {
      const open = document.body.classList.toggle("nav-open");
      $(".nav").classList.toggle("is-open", open);
      $("#navToggle").setAttribute("aria-expanded", String(open));
    });
    $$(".nav a").forEach((a) =>
      a.addEventListener("click", () => {
        document.body.classList.remove("nav-open");
        $(".nav").classList.remove("is-open");
        $("#navToggle").setAttribute("aria-expanded", "false");
      })
    );

    // language switcher
    const langBtn = $("#langBtn");
    const langMenu = $("#langMenu");
    langBtn.addEventListener("click", () => {
      const open = langMenu.classList.toggle("is-open");
      langBtn.setAttribute("aria-expanded", String(open));
    });
    $$("#langMenu li").forEach((li) =>
      li.addEventListener("click", () => {
        setLang(li.dataset.lang, { manual: true });
        langMenu.classList.remove("is-open");
        langBtn.setAttribute("aria-expanded", "false");
      })
    );
    document.addEventListener("click", (e) => {
      if (!e.target.closest("#lang")) {
        langMenu.classList.remove("is-open");
        langBtn.setAttribute("aria-expanded", "false");
      }
    });

    // search
    const input = $("#searchInput");
    const clear = $("#searchClear");
    let timer;
    input.addEventListener("input", () => {
      clear.hidden = !input.value;
      clearTimeout(timer);
      timer = setTimeout(() => { state.query = input.value; renderCards(); }, 150);
    });
    clear.addEventListener("click", () => {
      input.value = "";
      clear.hidden = true;
      state.query = "";
      renderCards();
      input.focus();
    });

    $$(".era-tab").forEach((tab) =>
      tab.addEventListener("click", () => { state.era = tab.dataset.era; applyFilters(); })
    );
    $$(".cc-tab").forEach((tab) =>
      tab.addEventListener("click", () => { state.cc = tab.dataset.cc; applyFilters(); })
    );
    $("#activeCcChip").addEventListener("click", () => {
      state.cc = "all";
      applyFilters();
    });

    $("#sortSelect").addEventListener("change", (e) => {
      state.sort = e.target.value;
      renderCards();
    });

    $("#activeBrandChip").addEventListener("click", () => {
      state.brand = "all";
      renderBrands();
      applyFilters();
    });
    $("#resetFilters").addEventListener("click", () => {
      state.brand = "all";
      state.era = "all";
      state.cc = "all";
      state.query = "";
      state.savedOnly = false;
      $("#searchInput").value = "";
      $("#searchClear").hidden = true;
      renderBrands();
      applyFilters();
    });

    $$("[data-close]").forEach((el) => el.addEventListener("click", closeModal));

    $("#compareOpen").addEventListener("click", openCompare);
    const savedToggle = $("#savedToggle");
    if (savedToggle) savedToggle.addEventListener("click", () => {
      state.savedOnly = !state.savedOnly;
      applyFilters();
    });
    const randomBtn = $("#randomBtn");
    if (randomBtn) randomBtn.addEventListener("click", openRandom);
    const modalFav = $("#modalFav");
    if (modalFav) modalFav.addEventListener("click", (e) => {
      e.stopPropagation();
      if (currentBike) toggleSaved(currentBike.id);
    });
    $("#compareClear").addEventListener("click", () => {
      state.compare = [];
      try { localStorage.removeItem("motoAtelier.compare"); } catch (e) {}
      compareSync();
    });
    $$("[data-compare-close]").forEach((el) => el.addEventListener("click", closeCompare));
    const modalCompareBtn = $("#modalCompare");
    if (modalCompareBtn) modalCompareBtn.addEventListener("click", () => { if (currentBike) toggleCompare(currentBike.id); });
    const modalShare = $("#modalShare");
    if (modalShare) modalShare.addEventListener("click", copyShareLink);

    document.addEventListener("keydown", (e) => {
      const cmp = $("#compareModal");
      if (e.key === "Escape" && cmp && !cmp.hidden) { closeCompare(); return; }
      const modal = $("#bikeModal");
      const open = modal && !modal.hidden;
      if (e.key === "Escape" && open) closeModal();
      if (!open) return;
      if (e.key === "ArrowRight") goGallery(1);
      if (e.key === "ArrowLeft") goGallery(-1);
    });

    bindGallery();
    let rt;
    window.addEventListener("resize", () => {
      clearTimeout(rt);
      rt = setTimeout(() => { if (currentBike) fitStage(); }, 120);
    });

    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((en) => {
          if (en.isIntersecting) { en.target.classList.add("is-in"); io.unobserve(en.target); }
        });
      },
      { threshold: 0.1 }
    );
    $$(".section-head, .brand-grid, .toolbar, .about-inner").forEach((el) => {
      el.classList.add("reveal");
      io.observe(el);
    });
  }

  /* ---------- boot ---------- */
  async function boot() {
    const saved = savedLang();
    state.lang = saved || navLang();
    applyStatic();
    bindShell();

    try {
      const res = await fetch("data/bikes.json", { cache: "no-cache" });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      BIKES = await res.json();
    } catch (err) {
      console.error("Could not load the collection.", err);
      $("#emptyState").hidden = false;
      $("#emptyState").textContent = t("empty");
      return;
    }

    BRANDS = [...new Map(BIKES.map((b) => [b.brand, { slug: b.brand, name: b.brandName }])).values()].sort((a, b) =>
      a.name.localeCompare(b.name)
    );
    state.compare = savedCompare();
    state.saved = savedList();
    $("#statModels").textContent = BIKES.length;
    $("#statBrands").textContent = BRANDS.length;

    renderHero();
    renderLatest();
    renderBrands();
    renderCards();

    const hash = location.hash.match(/bike=([\w-]+)/);
    if (hash) setTimeout(() => openModal(hash[1]), 250);
    window.addEventListener("hashchange", () => {
      const m = location.hash.match(/bike=([\w-]+)/);
      if (m) openModal(m[1]);
      else closeModal();
    });

    if (!saved) {
      detectCountry()
        .then((cc) => {
          if (manualLang) return;
          const lang = cc && GEO_MAP[cc];
          if (lang && lang !== state.lang) setLang(lang);
        })
        .catch(() => {});
    }
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
