# 9. 🖥️ Scripts o modo nativo de Recalbox: ¿cuál elegir?

[🇬🇧 English](recalbox-native-mode.md) · [🇫🇷 Français](recalbox-native-mode.fr.md) · **🇪🇸 Español**

> Hay dos formas de unir la Recalbox con el DMD. Con los **scripts**, el DMD conserva sus funciones y la Recalbox le dice lo que ocurre. Con el **modo nativo**, la Recalbox dibuja ella misma la pantalla y el DMD solo muestra. **En caso de duda, quédese con los scripts.**

> El modo nativo es una **opción**, ofrecida para seguir siendo compatible con la forma en que la propia Recalbox gestiona un DMD.

▶️ **Ver el vídeo**: <https://youtu.be/loG5fLdHedw?t=548>

<a name="ch1"></a>

## 1 · Comparar

| | Scripts (Modo 9) | Modo nativo |
|---|---|---|
| Quién dibuja la pantalla | el DMD | la Recalbox (EmulationStation) |
| Recalbox | versiones admitidas por el toolkit | Recalbox 11 |
| Playlist, reloj, widgets | sí | no |
| Hi-scores | los del DMD | los que publica la Recalbox |
| Logros de RetroAchievements | los del DMD | los que gestiona la Recalbox |
| Info del juego del DMD | sí | no |
| Página web, Wi-Fi, actualización | sí | sí |
| Qué instalar en la Recalbox | los scripts | nada, un ajuste |

<a name="ch2"></a>

## 2 · Activar el modo nativo

![La sección Modo Recalbox nativo](img/recalbox-natif/es/natif.png)

1. Dé al DMD una **dirección fija** (ficha Wi-Fi).
2. Página web del DMD → **⚙ Ajustes** → marque **Modo Recalbox nativo** y confirme.
3. Pulse **Guardar y reiniciar**.
4. En la Recalbox 11: **Menú principal** (Start) → **Opciones avanzadas** → **DMD SETTINGS**. Deje **DMD MARQUEE** en ON y escriba la dirección del DMD en **ZEDMD WIFI ADDRESS**.

![El menú DMD SETTINGS de Recalbox 11](img/recalbox-natif/es/rb_options_dmd.png)

Las casillas de Pinball y de alertas RetroAchievements aparecen en gris: conservan su valor.

<a name="ch3"></a>

## 3 · Qué cambia

- Los **hi-scores** y los **logros** siguen mostrándose: la Recalbox los publica y los gestiona.
- El botón físico solo conserva el brillo, la pantalla apagada, la pantalla de información, la URL de configuración, el diagnóstico y el mantenimiento.
- Las órdenes de los scripts se ignoran.

<a name="ch4"></a>

## 4 · Volver a los scripts

1. Página web → **Ajustes** → desmarque **Modo Recalbox nativo**.
2. **Guardar y reiniciar**.

Sus ajustes (reloj, brillo, playlist) se recuperan.

<a name="ch5"></a>

## 5 · 🥧 En una Raspberry Pi

¿Tiene un ESP32? Pase a la siguiente parte.

- El modo nativo también funciona: la misma casilla en **Ajustes**, el mismo menú en la Recalbox.
- La Pi vuelve a mostrar la última imagen recibida al arrancar.

<a name="ch6"></a>

## 6 · ¿No funciona?

### La pantalla se queda vacía

1. ¿La dirección escrita en la Recalbox es la del DMD y no ha cambiado?
2. ¿Se reinició el DMD después de marcar la casilla?

### Actualización imposible (`echec:heure`)

Solo con un firmware 3.84 o anterior: desmarque el modo nativo, reinicie, actualice y vuelva a marcarlo.
