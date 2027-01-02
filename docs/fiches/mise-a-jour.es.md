# 29. ⬆️ Actualizar el firmware del DMD (sin cable)

[🇬🇧 English](mise-a-jour.md) · [🇫🇷 Français](mise-a-jour.fr.md) · **🇪🇸 Español**

> El cable USB solo sirve para el **primer** flasheo (y como último recurso). Después, el DMD se actualiza **solo por Wi-Fi**: descarga él mismo la nueva versión desde GitHub. Puede iniciarlo desde la **página web del DMD** o desde el **toolkit de PC**. En todos los casos: **no corte nunca la alimentación** durante la operación.

▶️ **Ver el vídeo**: <https://youtu.be/a67crZAiOVI?t=45>

*Capturas hechas con el toolkit **253130 (estable)** y un DMD ESP32 real con el firmware estable 4.45.*

## 1 · Qué hace la actualización

1. El DMD consulta GitHub y encuentra la última versión **de su canal** (estable o alfa).
2. La **descarga** y después comprueba su **tamaño** y su **huella SHA-256**.
3. La instala en un **segundo espacio** de su memoria y reinicia con ella.
4. **Si la nueva versión no arranca, vuelve sola a la anterior.**

Sus ajustes y el contenido de la tarjeta microSD se conservan. La actualización dura unos **2 minutos**: la **pantalla se apaga un rato** y el DMD **se reinicia varias veces**. Es normal.

## 2 · Desde la página web del DMD

Página web del DMD → **Ajustes**. Bajo el título, la línea «**Firmware vX.XX**» indica la versión instalada. Cuando hay una versión más reciente disponible **en su canal**, aparece un bloque «**⬆ Nueva versión disponible**» con **Actualizar ahora (Wi-Fi)**. Durante la actualización, la página muestra «PANTALLA DEL DMD APAGADA – NO DESENCHUFAR», después «Actualizado a vX» y se recarga. Si falla, la página muestra «Error en la actualización» y **el DMD conserva su firmware anterior**. Si el DMD no responde **pasados 6 minutos**, la página le pide que compruebe la alimentación y el Wi-Fi.

El bloque **Canal del firmware**, en la misma página, permite pasar de **stable** a **alpha** y viceversa (el DMD descarga entonces el firmware del otro canal, que puede ser una versión **más antigua**). Todo se detalla en la guía «La página Ajustes del DMD».

![El bloque Canal del firmware](img/reglages-dmd/es/reglages_bloc_canal.png)

## 3 · Desde el toolkit: el Modo 14 (ESP32)

En el toolkit: pestaña **Avanzado** → tarjeta **14 · Firmware del DMD (Wi-Fi)**. La página describe la herramienta y sus pasos:

![El Modo 14 en el toolkit](img/mise-a-jour/es/mise-a-jour_mode14_page.png)

1. El DMD debe estar **encendido** y en la **misma red** que el PC.
2. Haga clic en el botón verde grande: la ventana **busca el DMD** en la red y **compara su versión con la última publicada**.
3. Si existe una nueva versión, **Actualizar ahora** se activa (unos 2 minutos, pantalla apagada un rato).

El Modo 14 es una **acción autónoma**: sin carpeta de ROMs, sin proceso. Solo afecta al **ESP32** (con el destino Raspberry Pi, la tarjeta desaparece de la página de inicio y la ayuda del toolkit la indica como atenuada).

### Lo que puede responder la ventana

Este es el resultado obtenido con un DMD ya actualizado: el botón **Actualizar ahora** queda **atenuado**.

![Resultado del Modo 14: DMD actualizado](img/mise-a-jour/es/mise-a-jour_mode14_resultat.png)

| Mensaje | Qué significa | Qué hacer |
|---|---|---|
| «Buscando el DMD en la red y la última versión publicada…» | Comprobación en curso. | Esperar. |
| «DMD no encontrado en la red.» | El toolkit no encuentra el DMD. | Comprobar que está encendido y en la misma red y volver a lanzar. Si hace falta, escribir su dirección en **Configuración → Dirección del DMD (IP o nombre)**. |
| «DMD … encontrado (firmware …), pero no se alcanza la última versión publicada (¿PC sin conexión?)» | El PC no accede a GitHub. | Comprobar la conexión a Internet **del PC**. |
| «No hay ninguna versión más reciente publicada (última: …): nada que hacer.» | El DMD está actualizado. | Nada. |
| «La versión … está publicada. La actualización dura unos 2 minutos…» | Hay una actualización disponible. | **Actualizar ahora**. |
| «El canal de este DMD (estable / alfa) difiere del de esta caja de herramientas: la actualización por Wi-Fi está desactivada.» | Un toolkit **estable** frente a un DMD **alfa** (o al revés). | Usar el toolkit **del canal del DMD**, o cambiar de canal desde la página Ajustes del DMD. |
| «Esta versión no puede actualizarse por Wi-Fi (su memoria no tiene espacio de actualización)» | Firmware **2.43 o anterior**. | **Una sola** reinstalación por USB con el **Web Installer** (botón **Abrir el Web Installer**); después, sin más cables. |
| «El DMD … no aceptó la petición» | No responde, o su firmware es demasiado antiguo. | Comprobar su alimentación y su Wi-Fi y volver a lanzar. |

### Durante la actualización

La ventana muestra «Actualización en curso…» con el tiempo transcurrido y una alerta **«PANTALLA DEL DMD APAGADA — NO DESENCHUFAR»**. Al final anuncia «Actualización terminada: el DMD ahora tiene el firmware …». Si deja de recibir respuesta **pasados 6 minutos**, le pide que compruebe la alimentación y el Wi-Fi. En caso de fallo: «El DMD conserva su firmware anterior».

## 4 · Raspberry Pi

El Modo 14 está **atenuado** con el destino Raspberry Pi. Para una Pi:

- **Página web** → **Ajustes**: la versión anterior de esta guía indicaba el mismo bloque «Nueva versión disponible» que para el ESP32 (aproximadamente 1 minuto); **no lo he vuelto a comprobar en una Pi**.
- **Modo 17 del toolkit** («Instalar en la Pi»): instala o actualiza el software del DMD en una Pi **ya arrancada**, por SSH, y copia el contenido de la tarjeta del DMD. La configuración de la Pi nunca se sobrescribe.

## 5 · Después de la actualización

- Sus ajustes y la tarjeta microSD se conservan.
- Si la página web o el toolkit anuncian **nuevos scripts de Recalbox**, vuelva a lanzar el **Modo 9** de la pestaña Avanzado (o el Modo 1) y después **reinicie la Recalbox**: los scripts solo se tienen en cuenta al arrancar.
- Una **insignia ⚠** junto al indicador de destino del toolkit señala un firmware, unos scripts o un toolkit desactualizados; un clic da el detalle y la solución.

## 6 · ¿No funciona?

### La actualización falla

Compruebe el **Wi-Fi del DMD** y su **acceso a Internet** (es él quien descarga). El DMD **conserva su firmware anterior**: no hay nada que reparar. Reintente; como último recurso, reflashee por **USB** con el Web Installer.

### El Modo 14 está atenuado, o habla de canal

Su toolkit y su DMD no están en el mismo canal (estable/alfa), o el destino es Raspberry Pi. Use el toolkit del canal del DMD (guía «Canal estable o alfa»).

### El DMD no responde tras la actualización

Espere **6 minutos** sin desenchufar nada: se reinicia varias veces. Pasado ese tiempo, compruebe la alimentación y el Wi-Fi.

### En modo Recalbox nativo, la actualización falla (firmware 3.84 o anterior)

Desmarque el modo nativo en la página Ajustes, actualice y vuelva a marcarlo. Como último recurso, reflashee por USB.

→ Para ir más lejos: guías «Página Ajustes», «Canal estable o alfa», «La pestaña Avanzado», «Enviar todo por Wi-Fi».
