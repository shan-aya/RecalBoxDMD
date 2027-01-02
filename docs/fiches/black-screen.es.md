# 36. 🌑 No se muestra nada: el árbol de decisión

[🇬🇧 English](black-screen.md) · [🇫🇷 Français](black-screen.fr.md) · **🇪🇸 Español**

> Siga estas comprobaciones **en orden**, de la más rápida (30 segundos, sin desmontar nada) a la más rara. En cada paso, si el problema desaparece, deténgase ahí. Los pasos 1 y 2 descartan las «falsas averías»: un DMD que funciona perfectamente pero está configurado, o en pausa, de modo que no muestra nada.

▶️ **Ver el vídeo**: <https://youtu.be/5nCNKx1bQX8?t=18>

## 1 · ¿Está vivo el DMD?

Abra la **página web del DMD** (`http://` seguido de su dirección, vea la guía «La página Wi-Fi del DMD») o abra el toolkit: pestaña **Diagnóstico**, que busca el DMD.

- **La página se abre, o el toolkit detecta el DMD**: el DMD funciona, es un problema de **visualización o de ajustes** → paso 2.
- **Nada responde**: alimentación, montaje o tarjeta microSD → pasos 3 a 5.

> Un DMD **bloqueado** (imagen congelada, página web que ya no responde) es también, la mayoría de las veces, un problema de alimentación: vea el paso 3.

## 2 · Los ajustes que apagan la pantalla sin estropear nada

¿El DMD responde pero la pantalla está negra? Compruebe en este orden:

1. **El modo «pausa / configuración»**: tras guardar desde la página web, la página copia su mensaje en el DMD y lo pone en pausa; puede quedarse congelado en ese mensaje o en negro. Haga clic en **▶ Reanudar DMD** (páginas Ajustes, Playlist, Diagnóstico…). Es la causa más frecuente.
2. **El brillo**: ¿está el control deslizante de la página Ajustes al **0 %**? Y el **programador de brillo** (casilla marcada en Ajustes), ¿tiene un tramo en **«apagado»** (0 %) que cubra la hora actual? Abra **Configurar** y compruebe los tramos (ejemplo: 23:30 → apagado). Vea la guía «La página Ajustes del DMD».
3. **Una actualización Wi-Fi en curso**: durante **unos 2 minutos**, la pantalla está apagada y la página muestra «PANTALLA DEL DMD APAGADA – NO DESENCHUFAR». **No corte la alimentación.** Vea «Actualizar el DMD por Wi-Fi».
4. **Una playlist vacía**: si el DMD no muestra nada en reposo, quizá su playlist activa esté vacía (eliminada o nunca construida). Reconstrúyala (guía «Listas de reproducción») y después elíjala en la página web.
5. **Una suspensión de Recalbox con pantalla negra**: el DMD **se queda entonces en su playlist** (vea «Suspensión de Recalbox»). Si también está negro, vuelva a los puntos 1 a 4.

## 3 · La alimentación (causa n.º 1 de las averías reales)

![El cableado](img/ecran-noir/es/01_cablage.png)

El DMD toma **toda** su corriente del cable USB. Una imagen clara enciende más LED: con un cable fino o un puerto débil, la pantalla **se congela**, se **corrompe**, la **página web deja de responder** o el puerto COM **desaparece** del PC. En un puerto USB de PC es típico: **a brillo máximo** aparecen congelaciones y silencios de red, mientras que el mismo DMD al **35 %** aproximadamente funciona con normalidad.

- Alimentación **5 V, 4 A o más**.
- Cable USB **corto y grueso**.
- Pruebe un **hub alimentado** o un cargador de 5 V.
- **Baje el brillo** en la página web (o en el archivo `config.ini`, línea `brightness=`, valor de 0 a 100).

**Reflashear no cambia nada**: es el presupuesto de potencia del USB.

## 4 · El montaje

![El montaje final](img/ecran-noir/es/02_final.png)

- El **cable plano** entre los dos paneles está bien enchufado.
- La placa DMDos está en el conector de **entrada** (no de salida).
- Cables de alimentación **rojo con rojo, negro con negro**.
- El ESP32 está bien encajado en la placa.

Si la imagen se muestra pero con **colores invertidos** (rojo en lugar de azul…), no es una avería: ajuste el **orden de colores** en la página Ajustes.

## 5 · La tarjeta microSD

`config.ini` debe estar **en la raíz** de una tarjeta **FAT32** de marca. Una tarjeta dudosa causa síntomas extraños: vuelta a la pantalla de configuración Wi-Fi, ajustes no guardados, imagen congelada. **Apague, retire y vuelva a insertar firmemente** la tarjeta; si hace falta, pruebe otra.

Sin imagen en la tarjeta, el DMD muestra su **imagen de reserva** (vea «Imagen de reserva y animación de arranque»). Una **pantalla totalmente negra** no es, pues, una simple falta de imagen: es más bien la alimentación, el montaje o un ajuste de apagado.

> Un `config.ini` dañado se restaura a partir de su copia `config.bak` al arrancar (vea la guía «config.ini»). Si modifica este archivo a mano, reinicie el DMD después.

## 6 · El firmware y el puerto COM

¿No hay puerto COM en el PC? Cambie de cable (de **datos**, no solo de carga) e instale el controlador **CP2102** o **CH340/CH341**. Para (re)flashear: vea la guía «Flashear el firmware».

Para ver lo que hace la placa, lea su **registro serie**: toolkit → **Diagnóstico** → **USB (serie)** (el puerto se abre **sin reiniciar** la placa); o captúrelo en un archivo (guía «Capturar el registro del DMD»).

## 7 · ¿Sigue sin funcionar?

Abra una publicación en #support-en con una **foto** del montaje, las **versiones**, la **placa** (ESP32 o Pi) y el **registro de arranque** (guía «Solicitud de soporte»). Indique qué ha probado ya entre los pasos anteriores.
