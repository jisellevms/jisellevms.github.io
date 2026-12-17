(function () {
  var body = document.body;
  var lang = body.dataset.lang;

  // Preferência de idioma: só redireciona se a pessoa já escolheu um idioma antes.
  var saved = null;
  try { saved = localStorage.getItem('lang'); } catch (e) {}
  if (saved && saved !== lang && !/[?&]nolang\b/.test(location.search)) {
    location.replace(body.dataset[saved]);
    return;
  }

  document.querySelectorAll('[data-set-lang]').forEach(function (a) {
    a.addEventListener('click', function () {
      try { localStorage.setItem('lang', a.dataset.setLang); } catch (e) {}
    });
  });

  // Sem preferência salva e navegador em outro idioma: sugere a outra versão.
  var banner = document.getElementById('altBanner');
  var browserLang = (navigator.language || '').toLowerCase();
  var browserIsPt = browserLang.indexOf('pt') === 0;
  var wantsOther = (lang === 'pt' && !browserIsPt) || (lang === 'en' && browserIsPt);
  if (banner && !saved && wantsOther && !sessionStorage.getItem('altClosed')) {
    banner.hidden = false;
  }
  var close = document.getElementById('altClose');
  if (close) close.addEventListener('click', function () {
    banner.hidden = true;
    try { sessionStorage.setItem('altClosed', '1'); } catch (e) {}
  });

  // Revelar seções ao rolar (o conteúdo fica visível se JS falhar).
  var sections = document.querySelectorAll('section');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('visible'); io.unobserve(en.target); }
      });
    }, { threshold: 0.1 });
    sections.forEach(function (s) { io.observe(s); });
  } else {
    sections.forEach(function (s) { s.classList.add('visible'); });
  }

  // Botão de CV: abre a impressão (CSS de impressão gera um CV limpo em PDF).
  var cv = document.getElementById('cvBtn');
  if (cv) cv.addEventListener('click', function () {
    sections.forEach(function (s) { s.classList.add('visible'); });
    window.print();
  });
})();
