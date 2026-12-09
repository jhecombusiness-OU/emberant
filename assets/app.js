(() => {
  const STORAGE_KEY = 'emberante_user_submissions_v1';
  const listEl = document.getElementById('review-grid');
  const searchEl = document.getElementById('search');
  const productSelect = document.getElementById('product-filter');
  const sortSelect = document.getElementById('sort');
  const countEl = document.getElementById('result-count');
  const loadBtn = document.getElementById('load-more');
  const emptyEl = document.getElementById('no-results');
  const form = document.getElementById('review-form');

  const PRODUCT_NAMES = {
    hoodie: 'Cozy Heated Hoodie',
    wrap: 'Cozy Heated Wrap',
    robe: 'Cozy Heated Robe',
    projector: 'Christmas Sky Projector',
    other: 'General / Other Order'
  };

  const state = {
    quickFilter: 'all',
    product: 'all',
    visible: 20
  };

  const normalize = (s) => String(s || '').toLowerCase().trim().replace(/\s+/g, ' ');

  function escapeHtml(str) {
    return String(str || '')
      .replaceAll('&', '&amp;')
      .replaceAll('<', '&lt;')
      .replaceAll('>', '&gt;')
      .replaceAll('"', '&quot;')
      .replaceAll("'", '&#39;');
  }

  function loadStoredSubmissions() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      const parsed = raw ? JSON.parse(raw) : [];
      return Array.isArray(parsed) ? parsed : [];
    } catch {
      return [];
    }
  }

  function saveStoredSubmissions(items) {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(items));
    } catch {
      // Ignore storage restrictions
    }
  }

  function buildCardElement(item) {
    const rating = Math.max(1, Math.min(5, Number(item.rating) || 4));
    const productKey = item.product || 'other';
    const productName = PRODUCT_NAMES[productKey] || item.productName || 'General Order';
    const orderId = (item.orderId || '').trim();
    const verified = orderId.length >= 4;
    const badgeHtml = verified
      ? `<span class="badge verified">Verified Order #${escapeHtml(orderId)}</span>`
      : `<span class="badge">Unverified</span>`;
    const locHtml = item.location
      ? `<span class="review-location">· ${escapeHtml(item.location)}</span>`
      : '';

    const article = document.createElement('article');
    article.className = 'review-card';
    article.dataset.product = productKey;
    article.dataset.rating = String(rating);
    article.dataset.verified = verified ? '1' : '0';
    article.dataset.date = item.date;
    article.dataset.userSubmitted = '1';
    article.dataset.search = normalize(
      `${item.title} ${item.body} ${productName} ${item.name} ${item.location || ''} ${orderId}`
    );

    article.innerHTML = `
      <div class="review-top">
        <div class="review-author-line">
          <span class="review-author">${escapeHtml(item.name)}</span>
          ${locHtml}
          ${badgeHtml}
        </div>
        <time datetime="${escapeHtml(item.date)}">${escapeHtml(item.humanDate || item.date)}</time>
      </div>
      <div class="review-meta-line">
        <span class="stars" aria-label="${rating} out of 5 stars">${'★'.repeat(rating)}<span class="empty">${'★'.repeat(5 - rating)}</span></span>
        <span>${rating}.0 / 5</span>
        <span class="product-tag">Item: ${escapeHtml(productName)}</span>
      </div>
      <h3>${escapeHtml(item.title)}</h3>
      <p class="review-copy">${escapeHtml(item.body)}</p>
    `;
    return article;
  }

  const stored = loadStoredSubmissions();
  for (let i = stored.length - 1; i >= 0; i--) {
    listEl.prepend(buildCardElement(stored[i]));
  }

  function getAllCards() {
    return [...listEl.querySelectorAll('.review-card')];
  }

  function updateSummaryStats() {
    const cards = getAllCards();
    const total = cards.length;
    if (!total) return;

    let sum = 0;
    let verifiedCount = 0;
    const counts = { 5: 0, 4: 0, 3: 0, 2: 0, 1: 0 };

    cards.forEach((el) => {
      const r = Number(el.dataset.rating) || 5;
      sum += r;
      counts[r] = (counts[r] || 0) + 1;
      if (el.dataset.verified === '1') verifiedCount++;
    });

    const avg = (sum / total).toFixed(1);
    const verifiedPct = Math.round((verifiedCount / total) * 100);
    const trustScore = Math.min(99, Math.round((Number(avg) / 5) * 70 + (verifiedPct / 100) * 30));

    document.getElementById('avg-score').textContent = avg;
    document.getElementById('total-reviews-label').textContent = `Based on ${total} logged entries`;
    document.getElementById('verified-rate').textContent = `${verifiedPct}%`;
    document.getElementById('trust-score-text').textContent = `${trustScore} / 100`;
    document.getElementById('trust-score-bar').style.width = `${trustScore}%`;

    [5, 4, 3, 2, 1].forEach((star) => {
      const pct = Math.round((counts[star] / total) * 100);
      const bar = document.getElementById(`bar-${star}`);
      const countLabel = document.getElementById(`count-${star}`);
      if (bar) bar.style.width = `${pct}%`;
      if (countLabel) countLabel.textContent = `${pct}% (${counts[star]})`;
    });
  }

  function render() {
    const cards = getAllCards();
    const query = normalize(searchEl.value);

    const matches = cards.filter((el) => {
      const rating = Number(el.dataset.rating);
      const isVerified = el.dataset.verified === '1';

      if (state.quickFilter === 'verified' && !isVerified) return false;
      if (state.quickFilter === 'low' && rating > 3) return false;
      if (state.quickFilter === '5' && rating !== 5) return false;
      if (state.product !== 'all' && el.dataset.product !== state.product) return false;
      if (query && !normalize(el.dataset.search).includes(query)) return false;
      return true;
    });

    matches.sort((a, b) => {
      if (sortSelect.value === 'highest') {
        return Number(b.dataset.rating) - Number(a.dataset.rating) || b.dataset.date.localeCompare(a.dataset.date);
      }
      if (sortSelect.value === 'lowest') {
        return Number(a.dataset.rating) - Number(b.dataset.rating) || b.dataset.date.localeCompare(a.dataset.date);
      }
      if (sortSelect.value === 'oldest') {
        return a.dataset.date.localeCompare(b.dataset.date);
      }
      return b.dataset.date.localeCompare(a.dataset.date);
    });

    matches.forEach((el) => listEl.appendChild(el));

    const shown = new Set(matches.slice(0, state.visible));
    cards.forEach((el) => {
      el.hidden = !shown.has(el);
    });

    countEl.textContent = `Showing ${shown.size} of ${matches.length} logged review${matches.length === 1 ? '' : 's'}`;
    loadBtn.hidden = matches.length <= state.visible;
    emptyEl.hidden = matches.length !== 0;
  }

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const rating = Number(document.getElementById('rev-rating').value);
    const orderId = document.getElementById('rev-order').value.trim();
    const name = document.getElementById('rev-name').value.trim();
    const location = document.getElementById('rev-location').value.trim();
    const product = document.getElementById('rev-product').value;
    const title = document.getElementById('rev-title').value.trim();
    const body = document.getElementById('rev-body').value.trim();

    if (!name || !title || !body) return;

    const now = new Date();
    const isoDate = now.toISOString().slice(0, 10);
    const humanDate = now.toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
      year: 'numeric'
    });

    const entry = {
      rating,
      orderId,
      name,
      location,
      product,
      title,
      body,
      date: isoDate,
      humanDate
    };

    const current = loadStoredSubmissions();
    current.unshift(entry);
    saveStoredSubmissions(current);

    listEl.prepend(buildCardElement(entry));
    form.reset();
    document.getElementById('rev-rating').value = '4';
    state.visible = Math.max(state.visible, 20);
    updateSummaryStats();
    render();
  });

  document.querySelectorAll('[data-quick-filter]').forEach((btn) => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('[data-quick-filter]').forEach((b) => {
        b.classList.remove('active');
        b.setAttribute('aria-pressed', 'false');
      });
      btn.classList.add('active');
      btn.setAttribute('aria-pressed', 'true');
      state.quickFilter = btn.dataset.quickFilter;
      state.visible = 20;
      render();
    });
  });

  productSelect.addEventListener('change', () => {
    state.product = productSelect.value;
    state.visible = 20;
    render();
  });

  searchEl.addEventListener('input', () => {
    state.visible = 20;
    render();
  });

  sortSelect.addEventListener('change', render);

  loadBtn.addEventListener('click', () => {
    state.visible += 20;
    render();
  });

  document.getElementById('clear-filters').addEventListener('click', () => {
    searchEl.value = '';
    productSelect.value = 'all';
    sortSelect.value = 'newest';
    state.product = 'all';
    state.quickFilter = 'all';
    state.visible = 20;
    document.querySelectorAll('[data-quick-filter]').forEach((b) => {
      const isAll = b.dataset.quickFilter === 'all';
      b.classList.toggle('active', isAll);
      b.setAttribute('aria-pressed', String(isAll));
    });
    render();
  });

  updateSummaryStats();
  render();
})();
