/* cfg.js -- code partage des pages web config (DECISIONS.md 3.20). Charge en <head>, AVANT le script de la page.
   FILE D'ATTENTE DES REQUETES : le serveur du DMD ne traite qu'UNE connexion a la fois. Chrome en ouvre jusqu'a 6 en parallele
   (/lang, /load, listes...) : mesure sur DMD1, 6 requetes simultanees = 13 echecs sur 30, 1 seule = 0 sur 5. On passe donc les
   requetes GET (et les messages POST /dmd-pause) UNE PAR UNE, avec jusqu'a 8 tentatives espacees de 1,2 s pour les GET (erreur reseau) : le DMD a des episodes de 15 a 20 s ou il n'emet plus (DECISIONS.md 3.20).
   Les autres requetes (envois de fichiers, /save, /reboot...) ne sont pas touchees. */
try { sessionStorage.removeItem('cfgR'); } catch (e) {}   // cfg.js bien arrive : on re-arme le rechargement de securite
(function () {
  var of = window.fetch.bind(window), q = [], busy = false;
  function abortErr() { try { return new DOMException('Aborted', 'AbortError'); } catch (e) { var x = new Error('Aborted'); x.name = 'AbortError'; return x; } }
  function pump() {
    if (busy) return;
    var j = q.shift(); if (!j) return;
    if (j.o.signal && j.o.signal.aborted) { j.rej(abortErr()); return pump(); }
    busy = true; go(j, 0);
  }
  function fin() { busy = false; pump(); }
  function go(j, n) {
    of(j.u, j.o).then(function (r) { j.res(r); fin(); }, function (e) {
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
