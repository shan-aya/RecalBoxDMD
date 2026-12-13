# 8. 📜 Instalar los scripts de Recalbox (Modo 9)

[🇬🇧 English](recalbox-scripts.md) · [🇫🇷 Français](recalbox-scripts.fr.md) · **🇪🇸 Español**

> Los **scripts de Recalbox** avisan al DMD de lo que ocurre (juego lanzado, navegación, suspensión…). Se instalan con el **Modo 9** del toolkit (o el Modo 1, que también lo hace) y hay que **reinstalarlos tras cada actualización**.

## Para qué sirven

Al lanzar un juego, un script de Recalbox (`marquee[rungame,endgame,…].sh`) envía el evento por **UDP** al DMD, que busca y muestra el logo del juego. Otros scripts gestionan la recuperación del Wi-Fi, la configuración web, el brillo, los hi-scores / info del juego / logros de RetroAchievements y el Desafío RB.

## Instalarlos

![Instalarlos](img/scripts-recalbox/es/01_advanced.png)

**1.** Recalbox **encendida** y visible en la red (recurso compartido accesible desde el PC).  
**2.** Toolkit → pestaña **Avanzado** → **MODO 9 — Instalar scripts de Recalbox** → **Iniciar**.  
El modo copia los scripts en `/recalbox/share/userscripts/` y **elimina las versiones antiguas**.  
**3.** Compruebe que la **IP de Recalbox** está indicada en el DMD (página Wi-Fi) y que la IP del DMD es accesible desde Recalbox.  
A mano: copie los archivos `marquee[...].sh` en esa carpeta.

## Preguntas frecuentes

**Nada funciona tras una actualización**

Puede que los scripts instalados sean demasiado antiguos (algunas actualizaciones cambian el protocolo). Vuelva a lanzar el **Modo 9** (o el Modo 1) y consulte UPGRADING.md si venía de una versión muy antigua.

**Recalbox no controla el DMD**

Compruebe: scripts presentes en `userscripts`, IP de Recalbox indicada en el DMD, IP del DMD **estable** (vea la ficha de Wi-Fi) y accesible. En Recalbox 11, pruebe el **modo nativo** (ficha dedicada).

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
