/* 原点知识库前端脚本：窄屏目录开关、站内搜索、本页目录高亮、资源筛选。 */
(function () {
  'use strict';

  var root = document.body.dataset.root; // 当前页面到站点根目录的相对前缀
  var link = function (path) { return root + path.slice(1); };

  function esc(text) {
    return String(text).replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  }

  // ---------- 窄屏目录 ----------

  var menuBtn = document.querySelector('.menu-btn');
  var backdrop = document.getElementById('backdrop');
  var sidebar = document.getElementById('sidebar');

  function setNav(open) {
    document.body.classList.toggle('nav-open', open);
    menuBtn.setAttribute('aria-expanded', String(open));
    menuBtn.setAttribute('aria-label', open ? '关闭目录' : '打开目录');
  }

  menuBtn.addEventListener('click', function () {
    setNav(!document.body.classList.contains('nav-open'));
  });
  backdrop.addEventListener('click', function () { setNav(false); });
  document.getElementById('sidebar').addEventListener('click', function (event) {
    if (event.target.closest('a') && window.innerWidth <= 860) setNav(false);
  });

  // 宽屏下让当前项出现在侧栏的中间位置
  var current = sidebar.querySelector('.nav-link.active');
  if (current && window.innerWidth > 860) {
    sidebar.scrollTop = Math.max(0, current.offsetTop - sidebar.clientHeight / 2);
  }

  // ---------- 站内搜索 ----------

  var input = document.getElementById('search-input');
  var panel = document.getElementById('search-results');
  // 索引按需加载：首次悬停、聚焦或按快捷键时才下载，不拖慢首屏
  var index = window.SEARCH_INDEX || null;
  var indexSrc = (document.currentScript && document.currentScript.dataset.index) || '';
  var indexState = index ? 'ready' : 'idle';

  function loadIndex() {
    if (indexState !== 'idle') return;
    if (!indexSrc) { index = []; indexState = 'ready'; return; }
    indexState = 'loading';
    var s = document.createElement('script');
    s.src = indexSrc;
    s.async = true;
    s.onload = function () {
      index = window.SEARCH_INDEX || [];
      indexState = 'ready';
      if (document.activeElement === input) render();
    };
    s.onerror = function () {
      indexState = 'error';
      if (document.activeElement === input) render();
    };
    document.head.appendChild(s);
  }
  var results = [];
  var active = -1;

  function snippet(text, terms) {
    var lower = text.toLowerCase();
    var pos = -1;
    terms.forEach(function (t) {
      var i = lower.indexOf(t);
      if (i >= 0 && (pos < 0 || i < pos)) pos = i;
    });
    var start = Math.max(0, pos - 24);
    return (start > 0 ? '…' : '') + text.slice(start, start + 90) + (start + 90 < text.length ? '…' : '');
  }

  function highlight(text, terms) {
    var out = esc(text);
    terms.forEach(function (t) {
      out = out.replace(new RegExp(esc(t).replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'gi'), function (m) {
        return '<mark>' + m + '</mark>';
      });
    });
    return out;
  }

  function search(query) {
    var terms = query.toLowerCase().split(/\s+/).filter(Boolean);
    var every = function (text) {
      return terms.every(function (t) { return text.indexOf(t) > -1; });
    };
    var found = [];
    (index || []).forEach(function (item) {
      var hit = null;
      var score = every(item.t.toLowerCase()) ? 20 : 0;
      item.s.forEach(function (sec) {
        if (every((sec[1] + ' ' + sec[2]).toLowerCase())) {
          if (!hit || sec[0]) hit = sec;
          score += 1;
        }
      });
      if (hit || score >= 20) found.push({ item: item, sec: hit || item.s[0], score: score });
    });
    return found.sort(function (a, b) { return b.score - a.score; }).slice(0, 12);
  }

  function render() {
    var query = input.value.trim();
    var terms = query.toLowerCase().split(/\s+/).filter(Boolean);
    active = -1;
    if (!query) {
      panel.hidden = true;
      panel.innerHTML = '';
      return;
    }
    if (indexState !== 'ready') {
      loadIndex();
      panel.innerHTML = '<p class="search-empty">' +
        (indexState === 'error' ? '搜索索引加载失败，请刷新页面重试。' : '正在加载搜索索引…') + '</p>';
      panel.hidden = false;
      return;
    }
    results = search(query);
    panel.innerHTML = results.length ? results.map(function (r) {
      var hash = r.item.q ? '#q=' + encodeURIComponent(r.item.q) : r.sec[0] ? '#' + r.sec[0] : '';
      var where = r.sec[0] && r.sec[1] ? r.item.g + ' · ' + r.sec[1] : r.item.g;
      return '<a class="search-item" href="' + link(r.item.p) + hash + '"><strong>' + highlight(r.item.t, terms) +
        '</strong><small>' + esc(where) + '</small><span>' + highlight(snippet(r.sec[2] || '', terms), terms) + '</span></a>';
    }).join('') : '<p class="search-empty">没有找到相关内容。</p>';
    panel.hidden = false;
  }

  function markActive() {
    var items = panel.querySelectorAll('.search-item');
    Array.prototype.forEach.call(items, function (el, i) { el.classList.toggle('active', i === active); });
    if (items[active]) items[active].scrollIntoView({ block: 'nearest' });
  }

  input.addEventListener('input', render);
  input.addEventListener('focus', function () { loadIndex(); render(); });
  ['pointerenter', 'touchstart'].forEach(function (type) {
    document.getElementById('search').addEventListener(type, loadIndex, { once: true, passive: true });
  });
  input.addEventListener('keydown', function (event) {
    if (event.key === 'ArrowDown' || event.key === 'ArrowUp') {
      event.preventDefault();
      var items = panel.querySelectorAll('.search-item');
      if (!items.length) return;
      active = (active + (event.key === 'ArrowDown' ? 1 : -1) + items.length) % items.length;
      markActive();
    } else if (event.key === 'Enter') {
      var current = panel.querySelectorAll('.search-item')[active];
      if (current) window.location.href = current.href;
    } else if (event.key === 'Escape') {
      input.value = '';
      render();
      input.blur();
    }
  });
  document.addEventListener('click', function (event) {
    if (!event.target.closest('#search')) panel.hidden = true;
  });
  document.addEventListener('keydown', function (event) {
    var typing = /^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName);
    if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === 'k') {
      event.preventDefault();
      input.focus();
      input.select();
    } else if (event.key === '/' && !typing) {
      event.preventDefault();
      input.focus();
    } else if (event.key === 'Escape') {
      setNav(false);
    }
  });

  // ---------- 本页目录高亮 ----------

  var tocLinks = Array.prototype.slice.call(document.querySelectorAll('.toc li a'));
  if (tocLinks.length && 'IntersectionObserver' in window) {
    var visible = {};
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) { visible[entry.target.id] = entry.isIntersecting; });
      var current = null;
      tocLinks.forEach(function (a) {
        var id = decodeURIComponent(a.hash.slice(1));
        if (visible[id]) current = a;
      });
      tocLinks.forEach(function (a) { a.classList.toggle('active', a === current); });
    }, { rootMargin: '-72px 0px -65% 0px' });
    tocLinks.forEach(function (a) {
      var heading = document.getElementById(decodeURIComponent(a.hash.slice(1)));
      if (heading) observer.observe(heading);
    });
  }

  // ---------- 资源目录筛选 ----------

  var table = document.getElementById('resource-table');
  if (table) {
    var rows = Array.prototype.slice.call(table.tBodies[0].rows);
    var textInput = document.getElementById('filter-text');
    var typeSelect = document.getElementById('filter-type');
    var chips = Array.prototype.slice.call(document.querySelectorAll('#filter-cats .chip'));
    var countEl = document.getElementById('filter-count');
    var state = { cat: '', type: '', q: '' };

    function apply(updateHash) {
      var query = state.q.trim().toLowerCase();
      var shown = 0;
      rows.forEach(function (row) {
        var ok = (!state.cat || row.dataset.cat === state.cat) &&
          (!state.type || row.dataset.type === state.type) &&
          (!query || row.dataset.text.indexOf(query) > -1);
        row.hidden = !ok;
        if (ok) shown++;
      });
      countEl.hidden = !state.cat && !state.type && !query;
      countEl.textContent = '显示 ' + shown + ' 条';
      document.getElementById('filter-empty').hidden = shown > 0;
      chips.forEach(function (chip) { chip.classList.toggle('active', chip.dataset.cat === state.cat); });
      textInput.value = state.q;
      typeSelect.value = state.type;
      if (updateHash) {
        var parts = [];
        if (state.cat) parts.push('cat=' + encodeURIComponent(state.cat));
        if (state.type) parts.push('type=' + encodeURIComponent(state.type));
        if (state.q.trim()) parts.push('q=' + encodeURIComponent(state.q.trim()));
        history.replaceState(null, '', parts.length ? '#' + parts.join('&') : location.pathname);
      }
    }

    function readHash() {
      state = { cat: '', type: '', q: '' };
      decodeURIComponent(location.hash.slice(1)).split('&').forEach(function (part) {
        var pair = part.split('=');
        if (pair[0] === 'cat') state.cat = pair[1] || '';
        if (pair[0] === 'type') state.type = pair[1] || '';
        if (pair[0] === 'q') state.q = pair[1] || '';
      });
    }

    chips.forEach(function (chip) {
      chip.addEventListener('click', function () { state.cat = chip.dataset.cat; apply(true); });
    });
    typeSelect.addEventListener('change', function () { state.type = typeSelect.value; apply(true); });
    textInput.addEventListener('input', function () { state.q = textInput.value; apply(false); });
    window.addEventListener('hashchange', function () { readHash(); apply(false); });
    readHash();
    apply(false);
  }
})();
