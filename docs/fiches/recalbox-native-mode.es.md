# 9. 🎮 ¿Scripts o modo nativo de Recalbox 11: cuál elegir?

[🇬🇧 English](recalbox-native-mode.md) · [🇫🇷 Français](recalbox-native-mode.fr.md) · **🇪🇸 Español**

> Dos formas de unir Recalbox y el DMD. Con los **scripts** (Modo 9), nuestros scripts controlan la pantalla: logos, hi-scores, logros. Con el **modo nativo** (Recalbox 11), es **EmulationStation** quien controla el panel, que el DMD presenta como un **ZeDMD-WiFi**.

## Comparar

![Comparar](img/recalbox-natif/es/01_natif.png)

**Scripts (Modo 9)**: funciona con las versiones de Recalbox que admite el toolkit; el DMD reproduce logos, widgets y pantallas en juego (hi-score, info del juego, logros, Desafío RB).  
**Modo nativo**: solo **Recalbox 11**; EmulationStation envía las imágenes directamente al DMD. Si Recalbox se apaga o deja de responder, el DMD **vuelve solo a su lista**.  
  
Si duda: quédese con los **scripts**, es el camino más completo.

## Activar el modo nativo

**1.** Página web del DMD → **Ajustes** → marque **modo Recalbox nativo** → **Guardar y reiniciar**.  
**2.** En Recalbox 11, en el menú DMD de EmulationStation, active la pantalla DMD e indique la **IP del DMD** como dirección Wi-Fi (el DMD habla ZeDMD-WiFi, UDP puerto 3333). Dé al DMD una **IP fija** (ficha de Wi-Fi).  
**3.** Sus ajustes (reloj, brillo, lista) se conservan si vuelve al modo scripts: desmarque y reinicie.

## Preguntas frecuentes

**La actualización del firmware falla en modo nativo (`echec:heure`)**

Afecta a firmwares **3.84 y anteriores**: la hora no se sincroniza en este modo. Desmarque el modo nativo, **Guardar y reiniciar**, lance la actualización y vuelva a marcarlo. Desde la 3.85 no hay que hacer nada.

**¿Y con Recalbox 10?**

El modo nativo requiere una Recalbox cuyo EmulationStation sepa controlar un DMD (Recalbox 11). En Recalbox 10, use los **scripts** (Modo 9).

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
