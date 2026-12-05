const container = document.querySelector('#direction-list');
function paragraphs(value, target) {
  if (Array.isArray(value)) {
    const ul = document.createElement('ul');
    value.forEach(entry => { const li = document.createElement('li'); if (typeof entry === 'string') appendText(li, entry); else if (Array.isArray(entry) && entry.every(x => typeof x === 'string')) appendText(li, entry.join(' · ')); else paragraphs(entry, li); ul.append(li); });
    target.append(ul);
  } else if (value && typeof value === 'object') {
    Object.entries(value).forEach(([key, entry]) => { const heading = document.createElement('h5'); heading.textContent = ({basics:'基础',intro:'入门',advanced:'进阶',tools:'工具与数据',datasets:'数据集'})[key] || key; target.append(heading); paragraphs(entry, target); });
  } else if (value) { const p = document.createElement('p'); appendText(p, String(value)); target.append(p); }
}
function appendText(el, value) {
  const clean = value.replace(/\*\*/g, '').replace(/@@L@@(https?:\/\/[^@]+)@@([^@]+)@@\/L@@/g, '$2 ($1)');
  const re = /https?:\/\/[^\s）)]+/g; let last = 0;
  for (const match of clean.matchAll(re)) { el.append(document.createTextNode(clean.slice(last, match.index))); const a = document.createElement('a'); a.href = match[0]; a.target = '_blank'; a.rel = 'noopener noreferrer'; a.textContent = match[0]; el.append(a); last = match.index + match[0].length; }
  el.append(document.createTextNode(clean.slice(last)));
}
directions.forEach(item => {
  const details = document.createElement('details'); details.className = 'direction';
  const summary = document.createElement('summary'); const group = document.createElement('span'); group.className = 'tag'; group.textContent = item.group; const heading = document.createElement('strong'); heading.textContent = item.title; const intro = document.createElement('span'); intro.className = 'direction-intro'; intro.textContent = item.intro; summary.append(group, heading, intro); details.append(summary);
  const body = document.createElement('div'); body.className = 'direction-body';
  Object.entries(item.sections).forEach(([name, value]) => { if (!value || (Array.isArray(value) && !value.length)) return; const section = document.createElement('section'); const h = document.createElement('h4'); h.textContent = name; section.append(h); paragraphs(value, section); body.append(section); });
  const source = document.createElement('a'); source.href = item.url; source.target = '_blank'; source.rel = 'noopener noreferrer'; source.textContent = '阅读原点计划完整方向介绍'; body.append(source); details.append(body); container.append(details);
});
