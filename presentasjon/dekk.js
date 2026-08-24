/* Fosen IKT - presentasjonsmotor. Delt av alle dekk i denne mappa.
   Vanlig script (ikke module), sa det virker nar HTML-fila apnes rett fra disk. */
(function () {
  'use strict';

  var dekk = document.getElementById('dekk');
  if (!dekk) return;

  var bilder = Array.prototype.slice.call(dekk.querySelectorAll('.lysbilde'));
  if (!bilder.length) return;

  var n = 0;
  var tittel = dekk.getAttribute('data-tittel') || document.title || '';

  /* ---------- fotlinje ---------- */

  var fot = document.createElement('div');
  fot.id = 'fot';
  fot.innerHTML =
    '<span class="tit"></span>' +
    '<span class="mid">' +
      '<button type="button" data-gjor="oversikt" title="Oversikt (O)">oversikt</button>' +
      '<button type="button" data-gjor="notater" title="Presentatornotat (N)">notat</button>' +
      '<button type="button" data-gjor="tema" title="Lys/mork (D)">tema</button>' +
      '<button type="button" data-gjor="forrige" title="Forrige (venstre piltast)">&#8592;</button>' +
      '<button type="button" data-gjor="neste" title="Neste (hoyre piltast / mellomrom)">&#8594;</button>' +
      '<span id="teller"></span>' +
    '</span>';
  document.body.appendChild(fot);
  fot.querySelector('.tit').textContent = tittel;

  var stolpe = document.createElement('div');
  stolpe.id = 'stolpe';
  document.body.appendChild(stolpe);

  var teller = document.getElementById('teller');

  /* ---------- hjelp ---------- */

  var hjelp = document.createElement('div');
  hjelp.id = 'hjelp';
  hjelp.innerHTML =
    '<div class="boks"><h3>Tastatur</h3><dl>' +
    '<dt>&#8594; &#8592;</dt><dd>Neste og forrige bilde (ogsa mellomrom, PageUp/PageDown)</dd>' +
    '<dt>O</dt><dd>Oversikt - hopp rett til et bilde</dd>' +
    '<dt>N</dt><dd>Presentatornotat av og pa</dd>' +
    '<dt>D</dt><dd>Lyst eller morkt tema</dd>' +
    '<dt>F</dt><dd>Fullskjerm</dd>' +
    '<dt>Home / End</dt><dd>Forste og siste bilde</dd>' +
    '<dt>Ctrl+P</dt><dd>Skriv ut - ett bilde per side, notater blir med</dd>' +
    '<dt>Esc</dt><dd>Lukk dette</dd>' +
    '</dl></div>';
  document.body.appendChild(hjelp);
  hjelp.addEventListener('click', function () { document.body.classList.remove('hjelp'); });

  /* ---------- oversikt ---------- */

  var oversikt = document.createElement('div');
  oversikt.id = 'oversikt';
  var h = document.createElement('h2');
  h.textContent = 'Oversikt';
  oversikt.appendChild(h);

  var sisteBolk = null, liste = null;
  bilder.forEach(function (b, i) {
    var seksjon = b.getAttribute('data-seksjon') || '';
    if (seksjon !== sisteBolk) {
      sisteBolk = seksjon;
      var hb = document.createElement('div');
      hb.className = 'ov-bolk';
      hb.textContent = seksjon || 'Uten bolk';
      oversikt.appendChild(hb);
      liste = document.createElement('div');
      liste.className = 'ov-liste';
      oversikt.appendChild(liste);
    }
    var merket = b.getAttribute('data-ov');
    if (!merket) {
      var hd = b.querySelector('h1, h2');
      merket = hd ? hd.textContent.trim() : 'Bilde ' + (i + 1);
    }
    var kn = document.createElement('button');
    kn.type = 'button';
    kn.innerHTML = '<span class="n"></span><span class="t"></span>';
    kn.querySelector('.n').textContent = String(i + 1);
    kn.querySelector('.t').textContent = merket;
    kn.addEventListener('click', function () {
      document.body.classList.remove('oversikt');
      gaTil(i);
    });
    liste.appendChild(kn);
  });
  document.body.appendChild(oversikt);
  var ovKnapper = Array.prototype.slice.call(oversikt.querySelectorAll('.ov-liste button'));

  /* ---------- kopier-knapper pa promptene ---------- */

  Array.prototype.forEach.call(dekk.querySelectorAll('pre.prompt'), function (pre) {
    var merke = pre.previousElementSibling;
    if (!merke || !merke.classList.contains('promptmerke')) {
      merke = document.createElement('div');
      merke.className = 'promptmerke';
      merke.innerHTML = '<span>Lim inn i Claude</span>';
      pre.parentNode.insertBefore(merke, pre);
    }
    var kn = document.createElement('button');
    kn.type = 'button';
    kn.className = 'kopier';
    kn.textContent = 'kopier';
    kn.addEventListener('click', function () {
      var tekst = (pre.querySelector('code') || pre).textContent;
      kopier(tekst, function (ok) {
        kn.textContent = ok ? 'kopiert' : 'merk og kopier selv';
        kn.classList.toggle('gjort', ok);
        setTimeout(function () {
          kn.textContent = 'kopier';
          kn.classList.remove('gjort');
        }, 2200);
      });
    });
    merke.appendChild(kn);
  });

  /* Clipboard-API-et krever "secure context" og finnes ikke alltid nar
     fila apnes via file://. Derfor fallback til execCommand, og til slutt
     bare markere teksten sa presentoren kan kopiere manuelt. */
  function kopier(tekst, ferdig) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(tekst).then(function () { ferdig(true); },
        function () { execKopi(tekst, ferdig); });
    } else {
      execKopi(tekst, ferdig);
    }
  }

  function execKopi(tekst, ferdig) {
    var ta = document.createElement('textarea');
    ta.value = tekst;
    ta.setAttribute('readonly', '');
    ta.style.position = 'fixed';
    ta.style.top = '-1000px';
    document.body.appendChild(ta);
    var ok = false;
    try {
      ta.select();
      ok = document.execCommand('copy');
    } catch (e) { ok = false; }
    document.body.removeChild(ta);
    ferdig(ok);
  }

  /* ---------- navigasjon ---------- */

  function gaTil(i) {
    if (i < 0) i = 0;
    if (i > bilder.length - 1) i = bilder.length - 1;
    bilder[n].classList.remove('aktiv');
    n = i;
    var b = bilder[n];
    b.classList.add('aktiv');
    b.scrollTop = 0;

    document.body.classList.toggle('pa-bolk', b.classList.contains('bolk'));
    teller.textContent = (n + 1) + ' / ' + bilder.length;
    stolpe.style.width = ((n + 1) / bilder.length * 100) + '%';
    ovKnapper.forEach(function (k, j) { k.classList.toggle('na', j === n); });

    if (String(n + 1) !== location.hash.slice(1)) {
      try { history.replaceState(null, '', '#' + (n + 1)); }
      catch (e) { location.hash = '#' + (n + 1); }
    }
  }

  function neste() { if (n < bilder.length - 1) gaTil(n + 1); }
  function forrige() { if (n > 0) gaTil(n - 1); }

  fot.addEventListener('click', function (e) {
    var kn = e.target.closest ? e.target.closest('button[data-gjor]') : null;
    if (!kn) return;
    var g = kn.getAttribute('data-gjor');
    if (g === 'neste') neste();
    else if (g === 'forrige') forrige();
    else if (g === 'notater') document.body.classList.toggle('notater');
    else if (g === 'oversikt') document.body.classList.toggle('oversikt');
    else if (g === 'tema') byttTema();
  });

  document.addEventListener('keydown', function (e) {
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    var t = e.target;
    if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA')) return;

    var k = e.key;
    if (k === 'Escape') {
      document.body.classList.remove('oversikt', 'hjelp');
      return;
    }
    if (document.body.classList.contains('hjelp')) {
      document.body.classList.remove('hjelp');
      return;
    }
    if (k === 'ArrowRight' || k === ' ' || k === 'PageDown' || k === 'Enter') { e.preventDefault(); neste(); }
    else if (k === 'ArrowLeft' || k === 'PageUp' || k === 'Backspace') { e.preventDefault(); forrige(); }
    else if (k === 'Home') { e.preventDefault(); gaTil(0); }
    else if (k === 'End') { e.preventDefault(); gaTil(bilder.length - 1); }
    else if (k === 'ArrowDown') { e.preventDefault(); neste(); }
    else if (k === 'ArrowUp') { e.preventDefault(); forrige(); }
    else if (k === 'o' || k === 'O') document.body.classList.toggle('oversikt');
    else if (k === 'n' || k === 'N') document.body.classList.toggle('notater');
    else if (k === 'd' || k === 'D') byttTema();
    else if (k === 'f' || k === 'F') fullskjerm();
    else if (k === '?') document.body.classList.add('hjelp');
  });

  /* sveip pa nettbrett og berooringsskjerm */
  var x0 = null, y0 = null;
  document.addEventListener('touchstart', function (e) {
    if (e.touches.length !== 1) return;
    x0 = e.touches[0].clientX; y0 = e.touches[0].clientY;
  }, { passive: true });
  document.addEventListener('touchend', function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0;
    var dy = e.changedTouches[0].clientY - y0;
    if (Math.abs(dx) > 60 && Math.abs(dx) > Math.abs(dy) * 1.6) {
      if (dx < 0) neste(); else forrige();
    }
    x0 = y0 = null;
  }, { passive: true });

  function fullskjerm() {
    try {
      if (document.fullscreenElement) document.exitFullscreen();
      else document.documentElement.requestFullscreen();
    } catch (e) { /* noen nettlesere nekter - ikke noe a gjore med */ }
  }

  /* ---------- tema ---------- */

  function settTema(t) {
    if (t === 'morkt') document.documentElement.setAttribute('data-tema', 'morkt');
    else document.documentElement.removeAttribute('data-tema');
    try { localStorage.setItem('fosen-dekk-tema', t); } catch (e) { /* privat vindu */ }
  }
  function byttTema() {
    settTema(document.documentElement.getAttribute('data-tema') === 'morkt' ? 'lyst' : 'morkt');
  }
  try {
    var lagret = localStorage.getItem('fosen-dekk-tema');
    if (lagret === 'morkt') settTema('morkt');
  } catch (e) { /* privat vindu - bare kjor lyst */ }

  /* ---------- start ---------- */

  var fra = parseInt(location.hash.slice(1), 10);
  gaTil(isFinite(fra) && fra > 0 ? fra - 1 : 0);

  window.addEventListener('hashchange', function () {
    var i = parseInt(location.hash.slice(1), 10);
    if (isFinite(i) && i > 0 && i - 1 !== n) gaTil(i - 1);
  });
})();
