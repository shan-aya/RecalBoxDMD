# 🏆 Las pantallas en juego: hi-score, info del juego, logros, Desafío RB

[🇬🇧 English](in-game-screens.md) · [🇫🇷 Français](in-game-screens.fr.md) · **🇪🇸 Español**

> Mientras corre un juego, el DMD alterna el marquee con hasta **cuatro pantallas**: **Hi-Score**, **Info del juego**, **RetroAchievements** y **Desafío RB**. No bloquean y vuelven solas al marquee. Sin configuración en el DMD: instale los scripts (Modo 9).

## 🏆 Hi-Score (MAME / FBNeo)

![🏆 Hi-Score (MAME / FBNeo)](img/ecrans-en-jeu/es/01_hiscore.png)

El DMD lee **el propio archivo de puntuaciones del emulador** (`.hi`) mediante un manifiesto comunitario convertido de **hi2txt-xml** (4 087 juegos). Sin lectura de memoria ni receta por juego.  
**Si un juego no está cubierto, o falta su archivo, no se muestra nada: nunca una puntuación errónea.**

## ℹ️ Info del juego

![ℹ️ Info del juego](img/ecrans-en-jeu/es/02_infos.png)

Descripción, género, desarrollador y año, tomados de su **`gamelist.xml`** (es decir, del scrapeo).

## 🎖️ RetroAchievements

![🎖️ RetroAchievements](img/ecrans-en-jeu/es/03_achievement.png)

Aparece en cuanto se **desbloquea un logro**. La opción **alertas de RetroAchievements** se ajusta en la página web del DMD → **Ajustes**.

## 📅 Desafío RB

![📅 Desafío RB](img/ecrans-en-jeu/es/04_challenge.png)

La **clasificación oficial del Desafío mensual de Recalbox**, leída del recurso compartido de su Recalbox. El widget de Recalbox **desafío** también muestra el top 3, su puesto y sus GG (vea la ficha Widgets).

## Preguntas frecuentes

**No tengo pantalla de hi-score en mi juego**

Puede que el juego no esté cubierto por el manifiesto, o que su archivo `.hi` aún no exista (solo se escribe tras una partida). Compruebe también que los scripts del **Modo 9** están instalados y al día.

**¿Funciona en reposo o en demo?**

No: estas pantallas solo aparecen mientras corre un juego de verdad, nunca en reposo ni en playlist.

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
