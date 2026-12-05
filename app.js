const all = [...resources, ...extraResources, ...memberArticles];
const categories = ['全部资源', ...new Set(all.map(item => item[0])), ...(memberArticles.length ? [] : ['成员文章'])];
const list = document.querySelector('#categories');
const cards = document.querySelector('#cards');
const search = document.querySelector('#search');
let selected = '全部资源';
function render() {
  list.replaceChildren(...categories.map(category => { const button = document.createElement('button'); button.textContent = category; button.className = category === selected ? 'active' : ''; button.setAttribute('aria-pressed', category === selected); button.onclick = () => { selected = category; render(); }; return button; }));
  const query = search.value.trim().toLowerCase();
  const filtered = all.filter(item => (selected === '全部资源' || item[0] === selected) && item.join(' ').toLowerCase().includes(query));
  cards.replaceChildren(...filtered.map(([category, title, url, description, type]) => { const a = document.createElement('a'); a.className = 'card'; a.href = url; a.target = '_blank'; a.rel = 'noopener noreferrer'; const tag = document.createElement('span'); tag.className = 'tag'; tag.textContent = type; const titleEl = document.createElement('h4'); titleEl.textContent = title; const desc = document.createElement('p'); desc.textContent = description; const meta = document.createElement('div'); meta.className = 'card-meta'; meta.textContent = category + '　·　访问资源 ↗'; a.append(tag, titleEl, desc, meta); return a; }));
  document.querySelector('#current').textContent = selected;
  document.querySelector('#result-count').textContent = `${filtered.length} 个资源`;
  document.querySelector('#count').innerHTML = `<strong>${all.length}</strong><span>个探索入口<br>持续更新中</span>`;
  const empty = document.querySelector('#empty'); empty.hidden = filtered.length !== 0; empty.textContent = selected === '成员文章' && !query ? '成员文章即将加入。期待你的分享。' : '没有找到匹配的资源，试试其他关键词。';
}
search.addEventListener('input', render); render();
