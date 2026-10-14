"""Met a jour les textes de publication (publication/ : CHANGELOG, UPGRADING, README x3 langues) pour le firmware v3.50.
Usage unique et idempotent (ne fait rien si « v3.50 » est deja dans CHANGELOG.md). Ecrit en UTF-8 sans BOM, fins de ligne LF (comme les fichiers actuels)."""
import sys
from pathlib import Path

PUB = Path(__file__).resolve().parent.parent / "publication"

def rd(n): return (PUB / n).read_text(encoding="utf-8")
def wr(n, t): (PUB / n).write_text(t, encoding="utf-8", newline="\n")
def must_once(t, s, what):
    if t.count(s) != 1: raise SystemExit(f"ERREUR ({what}) : {t.count(s)} occurrence(s) de {s[:70]!r}")
def after_line(t, prefix, new_lines):
    i = t.index(prefix); must_once(t, prefix, "ancre " + prefix[:30])
    j = t.index("\n", i) + 1
    return t[:j] + new_lines + t[j:]
def replace_line(t, prefix, new_text):
    must_once(t, prefix, "ligne " + prefix[:30])
    i = t.index(prefix); j = t.index("\n", i)
    return t[:i] + new_text + t[j:]

if "Firmware v3.50" in rd("CHANGELOG.md"):
    print("deja a jour"); sys.exit(0)

L = {
 "": dict(
  head_old="## 2026-10-14 — Firmware v3.28: widgets, ambiances, new clocks, several Recalbox, physical button",
  head_new="## 2026-10-15 — Firmware v3.50: widgets, ambiances, new clocks, several Recalbox, Settings page, physical button",
  added_after="- **Physical button** (GPIO 21)",
  added="""- **⚙ Settings page** (right after *Home* in the menu): brightness, silent boot, Pinball mode, RetroAchievements alerts, native Recalbox mode and the firmware version with its *Update now* (OTA) button, moved out of the home page — which is now a **pure menu**.
- **Update banner at the top of every page**: a newer firmware (link to *Settings*) and / or a newer **Recalbox-scripts bundle** (link to the PC Toolkit, which installs them: Mode 9) are announced whichever page you open. Checked by your browser — the DMD needs no Internet access — at most every 6 hours.
- **Quiz**: a long answer now wraps over **2 lines** instead of being cut.
""",
  changed_after="- The *Statistics* widget was removed.",
  changed="""- The web pages share their style, help, translations and a request queue through two cached files (`/cfg.css`, `/cfg.js`): pages are 20–60 % lighter and the browser asks the DMD **one request at a time**.
- A web page requested while a widget or the clock is running **stops it first and frees its memory, then is served** — the web config mode unloads what it can before opening a page.
- Folder and playlist lists load **about 16× faster** (names read straight from the SD directory).
- The *Continue* shortcut of the home page was removed.
""",
  fixed_after="- Sky widgets skipped",
  fixed="""- **« Unable to load the configuration » and saves that never completed**: static memory had grown past a threshold (≈ 90 KB) with the liquid / sand ambiances, after which the web server could no longer send. Widget buffers are now allocated only while a widget runs (static memory 98 → 88 KB) and freed when the web config opens.
- **Wi-Fi freezing under a burst of page loads** (a page was served from inside a running widget with too little free memory).
- The main task stack is now 12 KB (8 KB overflowed during widgets), and idle browser connections are dropped after 0.6 s instead of 5 s.
"""),
 ".fr": dict(
  head_old="## 2026-10-14 — Firmware v3.28 : widgets, ambiances, nouvelles horloges, plusieurs Recalbox, bouton physique",
  head_new="## 2026-10-15 — Firmware v3.50 : widgets, ambiances, nouvelles horloges, plusieurs Recalbox, page Réglages, bouton physique",
  added_after="- **Bouton physique** (GPIO 21)",
  added="""- **Page ⚙ Réglages** (juste après *Accueil* dans le menu) : luminosité, démarrage silencieux, mode Pinball, alertes RetroAchievements, mode Recalbox natif et version du firmware avec son bouton *Mettre à jour* (OTA), sortis de la page d'accueil — qui devient un **menu seul**.
- **Bandeau de mise à jour en haut de chaque page** : un firmware plus récent (lien vers *Réglages*) et / ou un **lot de scripts Recalbox** plus récent (lien vers la boîte à outils PC, qui les installe : Mode 9) sont annoncés quelle que soit la page ouverte. Vérifié par votre navigateur — le DMD n'a besoin d'aucun accès Internet — au plus toutes les 6 heures.
- **Quiz** : une réponse longue passe désormais sur **2 lignes** au lieu d'être coupée.
""",
  changed_after="- Le widget *Statistiques* est retiré.",
  changed="""- Les pages web partagent leur style, l'aide, les traductions et une file d'attente des requêtes via deux fichiers mis en cache (`/cfg.css`, `/cfg.js`) : pages plus légères de 20 à 60 % et le navigateur interroge le DMD **une requête à la fois**.
- Une page web demandée pendant un widget ou l'horloge **les arrête d'abord et libère leur mémoire, puis est servie** — le mode web config décharge ce qu'il peut avant d'ouvrir une page.
- Les listes de dossiers et de playlists se chargent **environ 16 fois plus vite** (noms lus directement dans le répertoire de la SD).
- Le raccourci *Continuer* de la page d'accueil est supprimé.
""",
  fixed_after="- Widgets à ciel sautés",
  fixed="""- **« Impossible de charger la configuration » et enregistrements qui n'aboutissaient pas** : la mémoire statique avait dépassé un seuil (≈ 90 Ko) avec les ambiances liquide / sable, après quoi le serveur web ne pouvait plus émettre. Les tampons des widgets ne sont plus alloués que pendant l'affichage d'un widget (mémoire statique 98 → 88 Ko) et libérés à l'ouverture de la config web.
- **Gel du Wi-Fi lors d'une rafale de chargements de pages** (une page était servie depuis un widget en cours avec trop peu de mémoire libre).
- La pile de la tâche principale passe à 12 Ko (8 Ko débordaient pendant les widgets), et les connexions inactives du navigateur sont abandonnées après 0,6 s au lieu de 5 s.
"""),
 ".es": dict(
  head_old="## 2026-10-14 — Firmware v3.28: widgets, ambientes, nuevos relojes, varias Recalbox, botón físico",
  head_new="## 2026-10-15 — Firmware v3.50: widgets, ambientes, nuevos relojes, varias Recalbox, página Ajustes, botón físico",
  added_after="- **Botón físico** (GPIO 21)",
  added="""- **Página ⚙ Ajustes** (justo después de *Inicio* en el menú): brillo, arranque silencioso, modo Pinball, alertas RetroAchievements, modo Recalbox nativo y versión del firmware con su botón *Actualizar* (OTA), sacados de la página de inicio — que pasa a ser un **menú sin más**.
- **Banner de actualización en la parte superior de cada página**: un firmware más reciente (enlace a *Ajustes*) y / o un **lote de scripts de Recalbox** más reciente (enlace a la caja de herramientas de PC, que los instala: Modo 9) se anuncian en cualquier página que abras. Lo comprueba tu navegador — el DMD no necesita acceso a Internet — como máximo cada 6 horas.
- **Quiz**: una respuesta larga pasa ahora a **2 líneas** en lugar de cortarse.
""",
  changed_after="- Se eliminó el widget *Estadísticas*.",
  changed="""- Las páginas web comparten su estilo, la ayuda, las traducciones y una cola de peticiones mediante dos archivos en caché (`/cfg.css`, `/cfg.js`): páginas entre un 20 y un 60 % más ligeras y el navegador pide al DMD **una petición cada vez**.
- Una página web pedida mientras corre un widget o el reloj **los detiene primero y libera su memoria, y luego se sirve** — el modo web config descarga lo que puede antes de abrir una página.
- Las listas de carpetas y de playlists cargan **unas 16 veces más rápido** (nombres leídos directamente del directorio de la SD).
- Se eliminó el atajo *Continuar* de la página de inicio.
""",
  fixed_after="- Widgets con cielo omitidos",
  fixed="""- **«No se pudo cargar la configuración» y guardados que no terminaban**: la memoria estática había superado un umbral (≈ 90 KB) con los ambientes líquido / arena, tras lo cual el servidor web ya no podía enviar. Los búferes de los widgets solo se reservan mientras corre un widget (memoria estática 98 → 88 KB) y se liberan al abrir la config web.
- **Congelación del Wi-Fi ante una ráfaga de cargas de página** (se servía una página desde dentro de un widget en curso con muy poca memoria libre).
- La pila de la tarea principal pasa a 12 KB (8 KB se desbordaban durante los widgets), y las conexiones inactivas del navegador se descartan a los 0,6 s en lugar de 5 s.
"""),
}
for sfx, d in L.items():
    n = "CHANGELOG" + sfx + ".md"
    t = rd(n)
    t = replace_line(t, d["head_old"], d["head_new"])
    t = after_line(t, d["added_after"], d["added"])
    t = after_line(t, d["changed_after"], d["changed"])
    t = after_line(t, d["fixed_after"], d["fixed"])
    wr(n, t)

UP = {
 "": ("## Moving to firmware v3.28 (widgets)", "## Moving to firmware v3.50 (widgets)", "6. Optional **physical button**",
      "7. **Where did my settings go?** Brightness, silent boot, Pinball mode, RetroAchievements alerts, native mode and the firmware update button are now on the **⚙ Settings** page (second entry of the menu); the Home page only lists the pages. A banner at the top of every page tells you when a newer firmware or a newer Recalbox-scripts bundle is available (for the scripts: download the PC Toolkit and run Mode 9).\n"),
 ".fr": ("## Passer au firmware v3.28 (widgets)", "## Passer au firmware v3.50 (widgets)", "6. **Bouton physique** (facultatif)",
      "7. **Où sont passés mes réglages ?** Luminosité, démarrage silencieux, mode Pinball, alertes RetroAchievements, mode natif et bouton de mise à jour du firmware sont maintenant sur la page **⚙ Réglages** (deuxième entrée du menu) ; la page d'accueil ne fait que lister les pages. Un bandeau en haut de chaque page vous prévient quand un firmware ou un lot de scripts Recalbox plus récent est disponible (pour les scripts : téléchargez la boîte à outils PC et lancez le Mode 9).\n"),
 ".es": ("## Pasar al firmware v3.28 (widgets)", "## Pasar al firmware v3.50 (widgets)", "6. **Botón físico** (opcional)",
      "7. **¿Dónde están mis ajustes?** Brillo, arranque silencioso, modo Pinball, alertas RetroAchievements, modo nativo y botón de actualización del firmware están ahora en la página **⚙ Ajustes** (segunda entrada del menú); la página de inicio solo lista las páginas. Un banner en la parte superior de cada página te avisa cuando hay un firmware o un lote de scripts de Recalbox más reciente (para los scripts: descarga la caja de herramientas de PC y ejecuta el Modo 9).\n"),
}
for sfx, (old, new, anchor, step) in UP.items():
    n = "UPGRADING" + sfx + ".md"
    t = rd(n)
    t = replace_line(t, old, new)
    t = after_line(t, anchor, step)
    wr(n, t)

RD = {
 "": ("split into 4 fast-loading pages", "split into fast-loading pages", "**🏠 Home page**",
      "**🏠 Home page** — the main menu: one button per page, **⚙ Settings** first. Nothing to set here.\n\n**⚙ Settings** — panel brightness with a **live preview pushed straight to the physical panel** as you drag the slider, silent vs. normal boot, the **Pinball (VPX) mode** switch, RetroAchievements alerts, the **native Recalbox mode**, and the **firmware version** with its *Update now* button. Its Save button confirms on line 2 of the DMD. Whatever page you are on, a **banner at the top** announces a newer firmware or a newer Recalbox-scripts bundle (for the scripts: run the PC Toolkit, Mode 9); the check is made by your browser, the DMD needs no Internet access."),
 ".fr": ("réparti en 4 pages à chargement rapide", "réparti en pages à chargement rapide", "**🏠 Page d'accueil**",
      "**🏠 Page d'accueil** — le menu principal : un bouton par page, **⚙ Réglages** en premier. Rien à régler ici.\n\n**⚙ Réglages** — luminosité du panneau avec un **aperçu en direct poussé sur le panneau physique** pendant que vous bougez le curseur, démarrage silencieux ou normal, l'interrupteur **Mode Pinball (VPX)**, les alertes RetroAchievements, le **mode Recalbox natif**, et la **version du firmware** avec son bouton *Mettre à jour*. Son bouton Enregistrer confirme sur la ligne 2 du DMD. Quelle que soit la page ouverte, un **bandeau en haut** annonce un firmware ou un lot de scripts Recalbox plus récent (pour les scripts : lancez la boîte à outils PC, Mode 9) ; la vérification est faite par votre navigateur, le DMD n'a besoin d'aucun accès Internet."),
 ".es": ("dividido en 4 páginas de carga rápida", "dividido en páginas de carga rápida", "**🏠 Página de inicio**",
      "**🏠 Página de inicio** — el menú principal: un botón por página, **⚙ Ajustes** primero. Nada que configurar aquí.\n\n**⚙ Ajustes** — brillo del panel con una **vista previa en vivo enviada directamente al panel físico** mientras mueves el control deslizante, arranque silencioso o normal, el interruptor **Modo Pinball (VPX)**, las alertas RetroAchievements, el **modo Recalbox nativo** y la **versión del firmware** con su botón *Actualizar*. Su botón Guardar confirma en la línea 2 del DMD. En cualquier página, un **banner en la parte superior** anuncia un firmware o un lote de scripts de Recalbox más reciente (para los scripts: ejecuta la caja de herramientas de PC, Modo 9); la comprobación la hace tu navegador, el DMD no necesita acceso a Internet."),
}
for sfx, (old, new, prefix, para) in RD.items():
    n = "README" + sfx + ".md"
    t = rd(n)
    must_once(t, old, "README " + sfx)
    t = t.replace(old, new)
    t = replace_line(t, prefix, para)
    wr(n, t)
print("publication/ mise a jour pour le firmware v3.50 (9 fichiers)")
