/* MOTO ATELIER — front-end */
(() => {
  "use strict";

  const state = { brand: "all", era: "all", query: "", sort: "year-desc" };
  let BIKES = [];
  let BRANDS = [];

  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));

  const ERA_LABEL = { classic: "클래식 · 레전드", modern: "모던", latest: "최신" };

  /* ---------- helpers ---------- */
  const won = (n) => new Intl.NumberFormat("ko-KR").format(n) + "원";

  function compactPrice(n) {
    if (n == null) return null;
    if (n >= 100000000) {
      const eok = Math.floor(n / 100000000);
      const man = Math.round((n % 100000000) / 10000);
      return man ? `${eok}억 ${man.toLocaleString("ko-KR")}만 원` : `${eok}억 원`;
    }
    const man = Math.round(n / 10000);
    return `${man.toLocaleString("ko-KR")}만 원`;
  }

  const escapeHtml = (s = "") =>
    s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  function specRows(b) {
    return [
      ["배기량", `${b.displacement.toLocaleString("ko-KR")} cc`],
      ["최고출력", b.power],
      ["최대토크", b.torque],
      ["최고속도", b.topSpeed],
      ["공차중량", `${b.weight} kg`],
      ["엔진 형식", b.engine],
      ["연식", `${b.year}년형`],
      ["카테고리", b.category],
    ];
  }

  /* ---------- rendering ---------- */
  function renderHero() {
    const curated = BIKES.filter((b) => b.hero);
    const featured = (curated.length ? curated : BIKES.filter((b) => b.year >= 2026 && b.imageW / b.imageH >= 1.15))
      .sort((a, b) => b.year - a.year || (b.addedAt || "").localeCompare(a.addedAt || "") || a.id.localeCompare(b.id))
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
      cap.textContent = `${b.model} · ${b.brandName}`;
      i += 1;
    };
    show();
    setInterval(show, 8000);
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
        <img src="${b.image}" alt="${escapeHtml(b.brandName)} ${escapeHtml(b.model)}" loading="lazy">
        <div class="spot-veil"></div>
        <span class="spot-flag">New ${b.year}</span>
        <div class="spot-body">
          <p class="spot-brand">${escapeHtml(b.brandName)}</p>
          <h3 class="spot-name">${escapeHtml(b.model)}</h3>
          <p class="spot-meta">${b.displacement.toLocaleString("ko-KR")} cc · ${escapeHtml(b.power)}</p>
        </div>
      </article>`
      )
      .join("");
    $$(".spot", rail).forEach((el) => {
      const open = () => openModal(el.dataset.id);
      el.addEventListener("click", open);
      el.addEventListener("keydown", (e) => {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          open();
        }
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
        <span class="brand-count">${counts[br.slug] || 0} Machines</span>
        <span class="arrow" aria-hidden="true">→</span>
      </button>`
    ).join("");
    $$(".brand-tile", grid).forEach((el) =>
      el.addEventListener("click", () => {
        state.brand = state.brand === el.dataset.brand ? "all" : el.dataset.brand;
        renderBrands();
        applyFilters();
        document.getElementById("collection").scrollIntoView({ behavior: "smooth", block: "start" });
      })
    );
  }

  function filtered() {
    const q = state.query.trim().toLowerCase();
    let list = BIKES.filter((b) => {
      if (state.brand !== "all" && b.brand !== state.brand) return false;
      if (state.era !== "all" && b.era !== state.era) return false;
      if (q) {
        const hay = `${b.brandName} ${b.brandKo || ""} ${b.model} ${b.category} ${b.year} ${b.engine} ${b.keywords || ""}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });
    const byPriceDesc = (a, b) => (b.price ?? -1) - (a.price ?? -1);
    switch (state.sort) {
      case "year-asc":
        list.sort((a, b) => a.year - b.year || a.model.localeCompare(b.model));
        break;
      case "price-desc":
        list.sort(byPriceDesc);
        break;
      case "price-asc":
        list.sort((a, b) => (a.price ?? Number.MAX_SAFE_INTEGER) - (b.price ?? Number.MAX_SAFE_INTEGER));
        break;
      case "brand":
        list.sort((a, b) => a.brandName.localeCompare(b.brandName) || b.year - a.year);
        break;
      default:
        list.sort((a, b) => b.year - a.year || a.brandName.localeCompare(b.brandName));
    }
    return list;
  }

  function renderCards() {
    const list = filtered();
    const grid = $("#cardGrid");
    const count = $("#resultCount");
    count.textContent = `${list.length}대의 머신`;
    $("#emptyState").hidden = list.length > 0;

    grid.innerHTML = list
      .map(
        (b) => `
      <article class="card" tabindex="0" data-id="${b.id}" aria-label="${escapeHtml(b.brandName)} ${escapeHtml(b.model)} 상세 보기">
        <div class="card-media">
          <img src="${b.image}" alt="${escapeHtml(b.brandName)} ${escapeHtml(b.model)}" loading="lazy">
          <span class="card-year">${b.year}</span>
        </div>
        <div class="card-body">
          <p class="card-brand">${escapeHtml(b.brandName)}</p>
          <h3 class="card-name">${escapeHtml(b.model)}</h3>
          <p class="card-specs"><span>${b.displacement.toLocaleString("ko-KR")} cc</span><span>${escapeHtml(b.power)}</span></p>
          <div class="card-foot">
            <span class="card-price${b.price == null ? " is-classic" : ""}">${
          b.price == null ? "Classic · 단종" : compactPrice(b.price)
        }</span>
            <span class="card-open">View</span>
          </div>
        </div>
      </article>`
      )
      .join("");

    $$(".card", grid).forEach((el, idx) => {
      const delay = Math.min(idx * 35, 320);
      el.style.transitionDelay = `${delay}ms`;
      setTimeout(() => { el.style.transitionDelay = "0ms"; }, delay + 1100);
      const open = () => openModal(el.dataset.id);
      el.addEventListener("click", open);
      el.addEventListener("keydown", (e) => {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          open();
        }
      });
      requestAnimationFrame(() => el.classList.add("is-in"));
    });

    const chip = $("#activeBrandChip");
    const active = BRANDS.find((b) => b.slug === state.brand);
    if (active) {
      chip.hidden = false;
      chip.textContent = active.name;
      $("#activeFilters").hidden = false;
    } else {
      chip.hidden = true;
      $("#activeFilters").hidden = !(state.era !== "all" || state.query);
    }
  }

  function applyFilters() {
    renderCards();
    $$(".era-tab").forEach((t) => {
      const on = t.dataset.era === state.era;
      t.classList.toggle("is-active", on);
      t.setAttribute("aria-selected", String(on));
    });
    const active = BRANDS.find((b) => b.slug === state.brand);
    if (active) {
      const chip = $("#activeBrandChip");
      chip.hidden = false;
      chip.textContent = active.name;
      $("#activeFilters").hidden = false;
    }
    if (state.brand !== "all" || state.era !== "all" || state.query) $("#activeFilters").hidden = false;
    else $("#activeFilters").hidden = true;
  }

  /* ---------- modal ---------- */
  let lastFocus = null;
  function openModal(id) {
    const b = BIKES.find((x) => x.id === id);
    if (!b) return;
    lastFocus = document.activeElement;
    $("#modalImage").src = b.image;
    $("#modalImage").alt = `${b.brandName} ${b.model}`;
    $("#modalEra").textContent = ERA_LABEL[b.era] || b.era;
    $("#modalBrand").textContent = b.brandName;
    $("#modalTitle").textContent = b.model;
    $("#modalSummary").textContent = b.summary;

    $("#specGrid").innerHTML = specRows(b)
      .map(
        ([k, v]) => `<div class="spec"><dt>${k}</dt><dd>${escapeHtml(String(v))}</dd></div>`
      )
      .join("");

    $("#modalPrice").textContent = b.price == null ? "클래식 · 단종 모델" : won(b.price);
    $("#modalPriceNote").textContent =
      b.price == null
        ? "현재는 공식 판매되지 않으며, 컬렉터 마켓에서 거래됩니다."
        : "부가세 포함 · 국내 공식 권장소비자가격 기준";

    $("#modalHighlights").innerHTML = b.highlights.map((h) => `<li>${escapeHtml(h)}</li>`).join("");

    const link = $("#modalLink");
    link.href = b.officialUrl;
    link.textContent = `${b.officialLabel} →`;

    const c = b.imageCredit || {};
    $("#modalCredit").innerHTML = c.page
      ? `Photo: ${escapeHtml(c.author || "Wikimedia Commons")} · ${escapeHtml(c.license || "")} · via <a href="${c.page}" target="_blank" rel="noopener">Wikimedia Commons</a><br>${escapeHtml(b.imageCaption || "")}`
      : "";

    const modal = $("#bikeModal");
    modal.hidden = false;
    document.body.classList.add("no-scroll");
    $(".modal-body", modal).scrollTop = 0;
    $(".modal-close", modal).focus();
    history.replaceState(null, "", `#bike=${b.id}`);
  }

  function closeModal() {
    const modal = $("#bikeModal");
    if (modal.hidden) return;
    modal.hidden = true;
    document.body.classList.remove("no-scroll");
    history.replaceState(null, "", location.pathname + location.search);
    if (lastFocus && typeof lastFocus.focus === "function") lastFocus.focus();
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
      })
    );

    // search
    const input = $("#searchInput");
    const clear = $("#searchClear");
    let timer;
    input.addEventListener("input", () => {
      clear.hidden = !input.value;
      clearTimeout(timer);
      timer = setTimeout(() => {
        state.query = input.value;
        renderCards();
      }, 160);
    });
    clear.addEventListener("click", () => {
      input.value = "";
      clear.hidden = true;
      state.query = "";
      renderCards();
      input.focus();
    });

    // era tabs
    $$(".era-tab").forEach((t) =>
      t.addEventListener("click", () => {
        state.era = t.dataset.era;
        applyFilters();
      })
    );

    // sort
    $("#sortSelect").addEventListener("change", (e) => {
      state.sort = e.target.value;
      renderCards();
    });

    // reset
    $("#activeBrandChip").addEventListener("click", () => {
      state.brand = "all";
      renderBrands();
      applyFilters();
    });
    $("#resetFilters").addEventListener("click", () => {
      state.brand = "all";
      state.era = "all";
      state.query = "";
      $("#searchInput").value = "";
      $("#searchClear").hidden = true;
      renderBrands();
      applyFilters();
    });

    // modal close
    $$("[data-close]").forEach((el) => el.addEventListener("click", closeModal));
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") closeModal();
    });

    // reveal
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((en) => {
          if (en.isIntersecting) {
            en.target.classList.add("is-in");
            io.unobserve(en.target);
          }
        });
      },
      { threshold: 0.12 }
    );
    $$(".section-head, .brand-grid, .toolbar, .about-inner").forEach((el) => {
      el.classList.add("reveal");
      io.observe(el);
    });
  }

  /* ---------- boot ---------- */
  async function boot() {
    bindShell();
    try {
      const res = await fetch("data/bikes.json", { cache: "no-cache" });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      BIKES = await res.json();
    } catch (err) {
      console.error("데이터를 불러오지 못했습니다.", err);
      $("#emptyState").hidden = false;
      $("#emptyState").textContent = "컬렉션 데이터를 불러오지 못했습니다. 잠시 후 새로고침해 주세요.";
      return;
    }

    BRANDS = [...new Map(BIKES.map((b) => [b.brand, { slug: b.brand, name: b.brandName }])).values()].sort(
      (a, b) => a.name.localeCompare(b.name)
    );

    $("#statModels").textContent = BIKES.length;
    $("#statBrands").textContent = BRANDS.length;

    renderHero();
    renderLatest();
    renderBrands();
    renderCards();

    const hash = location.hash.match(/bike=([\w-]+)/);
    if (hash) setTimeout(() => openModal(hash[1]), 300);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
