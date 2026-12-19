# 8. 📜 Instalar los scripts de Recalbox (Modo 9)

[🇬🇧 English](recalbox-scripts.md) · [🇫🇷 Français](recalbox-scripts.fr.md) · **🇪🇸 Español**

> Los scripts se ejecutan en la Recalbox y cuentan al DMD lo que ocurre: juego elegido, juego lanzado, reposo… Sin ellos, el DMD solo reproduce su playlist. La instalación guiada ya los coloca; esta ficha sirve para instalarlos por separado o para **actualizarlos**.

▶️ **Ver el vídeo**: <https://youtu.be/vPMAR-cS9hI?t=227>

<a name="ch1"></a>

## 1 · Antes de empezar

- La Recalbox está **encendida**, en la misma red que el PC.
- El DMD está conectado al Wi-Fi (ficha Wi-Fi).

<a name="ch2"></a>

## 2 · Instalar

1. Toolkit → pestaña **Avanzado** → **Instalar scripts de Recalbox** (Modo 9).
2. Compruebe la **dirección o el nombre de la Recalbox**.
3. Pulse **Instalar / Actualizar**.

![El Modo 9 del toolkit: instalación de los scripts de Recalbox](img/scripts-recalbox/es/m9_fenetre.png)

4. **Reinicie la Recalbox**: al terminar la copia, el toolkit se lo propone (**Oui**; el cuadro de Windows puede aparecer en el idioma de su sistema). Los scripts solo se tienen en cuenta al arrancar.

![La pregunta de reinicio de la Recalbox](img/scripts-recalbox/es/m9_reboot.png)

Los scripts se copian en el recurso compartido de la Recalbox, en la carpeta `userscripts`, y se retiran las versiones antiguas. El toolkit también copia los archivos de hi-score que faltan, sin sobrescribir los suyos.

<a name="ch3"></a>

## 3 · Qué se instala

**Automáticos** (no hay que hacer nada):

| Script | Función |
|---|---|
| marquee | logo del juego y del sistema, reposo, apagado |
| dmd_score | hi-score e información del juego |
| dmd_achievement | logros de RetroAchievements |
| dmd_rbwidgets | Desafío en curso, recompensas, salud |
| dmd_vpx_config | ajustes de Visual Pinball útiles para el DMD |

**Manuales** (carpeta `userscripts/manual`): página de configuración, diagnóstico, brillo +10 % y −10 %, reinicio del DMD, recuperación Wi-Fi. Para lanzarlos: **Menú principal** (Start) → **Opciones avanzadas** → **Scripts de usuario**.

![El menú Scripts de usuario](img/scripts-recalbox/es/rb_scripts.png)

<a name="ch4"></a>

## 4 · Cómo se encuentran el DMD y la Recalbox

El DMD contacta con las direcciones escritas en **IP de Recalbox** (página Wi-Fi). Los scripts automáticos recuerdan entonces su dirección: la encuentran de nuevo aunque cambie. Varios DMD pueden seguir la misma Recalbox.

<a name="ch5"></a>

## 5 · Actualizar

Tras una actualización del firmware, la página web del DMD puede avisar de que hay que actualizar los scripts: vuelva a ejecutar el Modo 9 y reinicie la Recalbox.

<a name="ch6"></a>

## 6 · 🥧 En una Raspberry Pi

¿Tiene un ESP32? Pase a la siguiente parte.

- Son los **mismos scripts** y el mismo Modo 9: no hay que instalar nada más.
- Escriba la dirección de la Recalbox en la página **Wi-Fi** de la Pi. Sin ella, la Pi no se anuncia y ningún script la alcanza.

<a name="ch7"></a>

## 7 · ¿No funciona?

### El DMD se queda en su playlist

1. ¿**Reinició la Recalbox** después de la instalación?
2. ¿Es correcta la **IP de Recalbox** (página Wi-Fi)?
3. ¿La página **Diagnóstico** obtiene respuesta de la Recalbox?
4. ¿Está desmarcada la casilla **Modo Recalbox nativo**?

### Un script manual no hace nada

Los scripts manuales encuentran el DMD por sí solos. Si muestran «Aucun DMD trouve» (ningún DMD encontrado), compruebe que el DMD está encendido y en la misma red y reinicie la Recalbox. Si un script sigue sin efecto, vuelva a ejecutar el Modo 9 del toolkit para instalar los scripts actualizados.
