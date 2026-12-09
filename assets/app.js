(() => {
  const cards = [...document.querySelectorAll('.review-card')];
  const grid = document.getElementById('review-grid');
  const search = document.getElementById('search');
  const sort = document.getElementById('sort');
  const count = document.getElementById('result-count');
  const load = document.getElementById('load-more');
  const empty = document.getElementById('no-results');
  const state = {product:'all',rating:'all',visible:12};
  const normalize = s => s.toLowerCase().trim().replace(/\s+/g,' ');
  function render(){
    const query = normalize(search.value);
    const matches = cards.filter(el => (state.product === 'all' || el.dataset.product === state.product) &&
      (state.rating === 'all' || el.dataset.rating === state.rating) &&
      (!query || normalize(el.dataset.search).includes(query)));
    matches.sort((a,b) => {
      if(sort.value === 'highest') return Number(b.dataset.rating)-Number(a.dataset.rating) || b.dataset.date.localeCompare(a.dataset.date);
      if(sort.value === 'lowest') return Number(a.dataset.rating)-Number(b.dataset.rating) || b.dataset.date.localeCompare(a.dataset.date);
      return sort.value === 'oldest' ? a.dataset.date.localeCompare(b.dataset.date) : b.dataset.date.localeCompare(a.dataset.date);
    });
    matches.forEach(el => grid.appendChild(el));
    const shown = new Set(matches.slice(0,state.visible));
    cards.forEach(el => {el.hidden = !shown.has(el);});
    count.textContent = `Showing ${shown.size} of ${matches.length} review${matches.length === 1 ? '' : 's'}`;
    load.hidden = matches.length <= state.visible;
    empty.hidden = matches.length !== 0;
  }
  function activate(kind,value){
    state[kind] = value;state.visible = 12;
    document.querySelectorAll(`[data-filter-${kind}]`).forEach(btn => {
      const active=btn.dataset[`filter${kind[0].toUpperCase()+kind.slice(1)}`] === value;
      btn.classList.toggle('active',active);btn.setAttribute('aria-pressed',String(active));
    });render();
  }
  document.querySelectorAll('[data-filter-product]').forEach(btn => btn.addEventListener('click',() => activate('product',btn.dataset.filterProduct)));
  document.querySelectorAll('[data-filter-rating]').forEach(btn => btn.addEventListener('click',() => activate('rating',btn.dataset.filterRating)));
  document.querySelectorAll('[data-pick]').forEach(btn => btn.addEventListener('click',() => {activate('product',btn.dataset.pick);document.getElementById('reviews').scrollIntoView({behavior:'smooth'});}));
  search.addEventListener('input',() => {state.visible=12;render();});
  sort.addEventListener('change',render);
  document.getElementById('clear').addEventListener('click',() => {search.value='';sort.value='newest';activate('product','all');activate('rating','all');});
  load.addEventListener('click',() => {state.visible+=12;render();});
  render();
})();

(() => {
  const form = document.getElementById('review-form');
  if (!form) return;
  const status = document.getElementById('form-status');
  form.addEventListener('submit', async event => {
    event.preventDefault();
    if (!form.reportValidity()) return;
    const button = form.querySelector('button[type="submit"]');
    const payload = Object.fromEntries(new FormData(form));
    button.disabled = true;
    status.textContent = 'Sending your review…';
    try {
      const response = await fetch(form.action, {
        method: 'POST', headers: {'Content-Type':'application/json'},
        body: JSON.stringify(payload),
      });
      const data = await response.json();
      if (!response.ok) throw new Error(data.error || 'Unable to send your review.');
      form.reset();
      status.textContent = 'Thank you! Your review was received and is awaiting moderation before publication.';
    } catch (error) {
      status.textContent = error.message || 'Unable to send your review. Please try again.';
    } finally { button.disabled = false; }
  });
})();
