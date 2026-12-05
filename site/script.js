
(function () {
  var S = window.SITE;
  var state = { lang: 'ar', cat: 'all', page: 1 };

  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }

  function loadLang() {
    try { var l = localStorage.getItem('lang'); if (l === 'fr' || l === 'ar') return l; } catch (e) {}
    return 'ar';
  }
  function saveLang(l) { try { localStorage.setItem('lang', l); } catch (e) {} }

  function waLink(title) {
    var msg = state.lang === 'ar'
      ? 'السلام عليكم، أريد الاستفسار عن: ' + title
      : 'Bonjour, je souhaite des informations sur : ' + title;
    return 'https://wa.me/' + S.whatsapp + '?text=' + encodeURIComponent(msg);
  }

  function applyStatic() {
    var l = state.lang;
    document.documentElement.lang = l;
    document.documentElement.dir = l === 'ar' ? 'rtl' : 'ltr';
    $$('[data-ar]').forEach(function (el) { el.textContent = el.getAttribute('data-' + l); });
    document.title = S.title[l];
    $$('.lang button').forEach(function (b) { b.classList.toggle('on', b.dataset.l === l); });
    $$('.wa-link').forEach(function (a) {
      a.href = waLink(l === 'ar' ? 'منتجاتكم' : 'vos produits');
    });
  }

  function buildSelect() {
    var sel = $('#cat');
    var cur = state.cat;
    sel.innerHTML = '';
    var o = document.createElement('option');
    o.value = 'all'; o.textContent = S.ui.all[state.lang]; sel.appendChild(o);
    S.categories.forEach(function (c) {
      var op = document.createElement('option');
      op.value = c.id; op.textContent = c[state.lang]; sel.appendChild(op);
    });
    sel.value = cur;
  }

  function catName(id) {
    for (var i = 0; i < S.categories.length; i++) if (S.categories[i].id === id) return S.categories[i][state.lang];
    return '';
  }

  function render() {
    var l = state.lang;
    var list = S.products.filter(function (p) { return state.cat === 'all' || p.cat === state.cat; });
    var pages = Math.max(1, Math.ceil(list.length / S.pageSize));
    if (state.page > pages) state.page = pages;
    var start = (state.page - 1) * S.pageSize;
    var slice = list.slice(start, start + S.pageSize);

    $('#count').textContent = list.length + ' ' + S.ui.count[l];

    var grid = $('#grid');
    grid.innerHTML = '';
    $('#empty').style.display = list.length ? 'none' : 'block';

    slice.forEach(function (p) {
      var card = document.createElement('article');
      card.className = 'card';
      var title = p.title[l];
      card.innerHTML =
        '<div class="img' + (p.dark ? ' dark' : '') + '"><img loading="lazy" alt="" src="images/' + p.img + '"></div>' +
        '<div class="body">' +
          '<span class="chip"></span><h3></h3><p></p>' +
          '<a class="btn btn-gold" target="_blank" rel="noopener"></a>' +
        '</div>';
      card.querySelector('img').alt = title;
      card.querySelector('.chip').textContent = catName(p.cat);
      card.querySelector('h3').textContent = title;
      card.querySelector('p').textContent = p.desc[l];
      var a = card.querySelector('a');
      a.textContent = S.ui.wa[l];
      a.href = waLink(title);
      grid.appendChild(card);
    });

    renderPager(pages);
  }

  function renderPager(pages) {
    var pg = $('#pager');
    pg.innerHTML = '';
    if (pages <= 1) return;
    var chev = '<svg class="chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg>';
    function mk(html, cls, dis, fn) {
      var b = document.createElement('button');
      b.type = 'button'; b.innerHTML = html; b.className = cls || '';
      b.disabled = !!dis; b.addEventListener('click', fn); pg.appendChild(b); return b;
    }
    function go(n) {
      state.page = n; render();
      $('#products').scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
    mk(chev, 'prev', state.page === 1, function () { go(state.page - 1); }).setAttribute('aria-label', 'prev');
    for (var i = 1; i <= pages; i++) (function (n) {
      mk(String(n), n === state.page ? 'on' : '', false, function () { go(n); });
    })(i);
    mk(chev, 'next', state.page === pages, function () { go(state.page + 1); }).setAttribute('aria-label', 'next');
  }

  function setLang(l) {
    state.lang = l; saveLang(l);
    applyStatic(); buildSelect(); render();
  }

  document.addEventListener('DOMContentLoaded', function () {
    state.lang = loadLang();
    $('#cat').addEventListener('change', function (e) { state.cat = e.target.value; state.page = 1; render(); });
    $$('.lang button').forEach(function (b) { b.addEventListener('click', function () { setLang(b.dataset.l); }); });
    var mob = $('#mob');
    $('#burger').addEventListener('click', function () { mob.classList.toggle('open'); });
    $$('#mob a').forEach(function (a) { a.addEventListener('click', function () { mob.classList.remove('open'); }); });
    setLang(state.lang);
  });
})();
