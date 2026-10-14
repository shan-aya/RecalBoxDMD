/* cfg.js -- code partage des pages web config (DECISIONS.md 3.20). Charge en <head>, AVANT le script de la page.
   FILE D'ATTENTE DES REQUETES : le serveur du DMD ne traite qu'UNE connexion a la fois. Chrome en ouvre jusqu'a 6 en parallele
   (/lang, /load, listes...) : mesure sur DMD1, 6 requetes simultanees = 13 echecs sur 30, 1 seule = 0 sur 5. On passe donc les
   requetes GET (et les messages POST /dmd-pause) UNE PAR UNE, avec jusqu'a 8 tentatives espacees de 1,2 s pour les GET (erreur reseau) : le DMD a des episodes de 15 a 20 s ou il n'emet plus (DECISIONS.md 3.20).
   Les autres requetes (envois de fichiers, /save, /reboot...) ne sont pas touchees. */
try { sessionStorage.removeItem('cfgR'); } catch (e) {}   // cfg.js bien arrive : on re-arme le rechargement de securite
(function () {
  var of = window.fetch.bind(window), q = [], busy = false;
  /* AVIS DE MISE A JOUR DU FIRMWARE (v347) : affiche en haut de CHAQUE page (accueil comprise), meme si la mise a jour se lance depuis la page Reglages.
     La version installee est lue au passage de la reponse /load (aucune requete de plus vers le DMD) ; la version publiee vient du manifeste GitHub, interroge par le
     NAVIGATEUR (le DMD n'a pas besoin d'Internet) au plus toutes les 6 h (localStorage) ; hors ligne / erreur : silence. */
  var FWK = 'dmd_fw_manifest', FWT = 'dmd_fw_manifest_t';
  function vnum(s) { var m = /^(\d+)\.(\d+)$/.exec(s || ''); return m ? parseInt(m[1], 10) * 100 + parseInt(m[2], 10) : 0; }
  function fwBar(cur, latest) {
    if (location.pathname === '/config/settings') return;
    if (!(vnum(cur) > 0 && vnum(latest) > vnum(cur))) return;
    var show = function () {
      if (document.getElementById('cfgFwBar') || !document.body) return;
      var lg = (localStorage.getItem('dmd_lang') || document.documentElement.lang || 'fr').substring(0, 2);
      var T = { fr: 'Mise à jour du firmware disponible : v{v} (v{c} installée) — ouvrir Réglages', en: 'Firmware update available: v{v} (v{c} installed) — open Settings', es: 'Actualización de firmware disponible: v{v} (v{c} instalada) — abrir Ajustes' };
      var a = document.createElement('a'); a.id = 'cfgFwBar'; a.href = '/config/settings';
      a.textContent = (T[lg] || T.fr).replace('{v}', latest).replace('{c}', cur);
      a.style.cssText = 'display:block;text-align:center;background:#7a4a12;color:#ffcf8a;font:700 13px "Segoe UI",Tahoma,sans-serif;padding:8px 10px;margin:0 0 10px;border-radius:8px;text-decoration:none';
      document.body.insertBefore(a, document.body.firstChild);
    };
    if (document.body) show(); else document.addEventListener('DOMContentLoaded', show);
  }
  function fwCheck(cur) {
    if (!cur) return;
    var now = Date.now(), t = 0, latest = '';
    try { t = parseInt(localStorage.getItem(FWT) || '0', 10) || 0; latest = localStorage.getItem(FWK) || ''; } catch (e) {}
    if (latest && now - t < 6 * 3600 * 1000) { fwBar(cur, latest); return; }
    var c = new AbortController(), to = setTimeout(function () { c.abort(); }, 6000);
    of('https://shan-aya.github.io/RecalBoxDMD/install/manifest.json', { cache: 'no-store', signal: c.signal }).then(function (r) { return r.json(); }).then(function (m) {
      latest = String((m && m.version) || '');
      try { localStorage.setItem(FWK, latest); localStorage.setItem(FWT, String(now)); } catch (e) {}
      fwBar(cur, latest);
    }).catch(function () { if (latest) fwBar(cur, latest); }).then(function () { clearTimeout(to); });
  }
  function abortErr() { try { return new DOMException('Aborted', 'AbortError'); } catch (e) { var x = new Error('Aborted'); x.name = 'AbortError'; return x; } }
  function pump() {
    if (busy) return;
    var j = q.shift(); if (!j) return;
    if (j.o.signal && j.o.signal.aborted) { j.rej(abortErr()); return pump(); }
    busy = true; go(j, 0);
  }
  function fin() { busy = false; pump(); }
  function go(j, n) {
    of(j.u, j.o).then(function (r) {
      if (typeof j.u === 'string' && /^\/load(\?|$)/.test(j.u)) { try { r.clone().json().then(function (d) { fwCheck(String((d && d.fw_version) || '')); }).catch(function () {}); } catch (e) {} }
      j.res(r); fin();
    }, function (e) {
      var ab = (e && e.name === 'AbortError') || (j.o.signal && j.o.signal.aborted);
      if (j.retry && !ab && n < 7) { setTimeout(function () { go(j, n + 1); }, 1200); return; }
      j.rej(e); fin();
    });
  }
  window.fetch = function (u, o) {
    o = o || {};
    var url = typeof u === 'string' ? u : (u && u.url) || '';
    if (/^https?:/i.test(url) && url.indexOf(location.origin) !== 0) return of(u, o);   // hors DMD (meteo, GitHub...) : tel quel
    var m = (o.method || 'GET').toUpperCase();
    var queued = (m === 'GET' || m === 'HEAD') || (m === 'POST' && url.indexOf('/dmd-pause') === 0);
    if (!queued) return of(u, o);
    return new Promise(function (res, rej) {
      var j = { u: u, o: o, res: res, rej: rej, retry: (m === 'GET' || m === 'HEAD') };
      if (o.signal) o.signal.addEventListener('abort', function () { var i = q.indexOf(j); if (i >= 0) { q.splice(i, 1); rej(abortErr()); } });
      q.push(j); pump();
    });
  };
})();
