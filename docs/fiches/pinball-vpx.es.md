# 25. 🎰 Pinball virtual (VPX): el DMD de la mesa en directo

[🇬🇧 English](pinball-vpx.md) · [🇫🇷 Français](pinball-vpx.fr.md) · **🇪🇸 Español**

> Lance una mesa de **Visual Pinball (VPX)** desde Recalbox: el DMD muestra la imagen DMD de la mesa **en directo**. Se comporta como un visor **ZeDMD-WiFi** para el plugin DMDUtil de VPX. Durante la mesa, la playlist y las pantallas de Recalbox quedan suspendidas; al terminar, todo vuelve solo. Válido para el DMD en ESP32 y en Raspberry Pi.

▶️ **Ver el vídeo**: <https://youtu.be/DnQDkZfL2Ms?t=89>

![Una mesa en el DMD](img/pinball-vpx/es/01_table.gif)

## 1 · Cómo funciona

1. Lanza una mesa desde EmulationStation. Visual Pinball envía las imágenes del DMD de la mesa, por la red, a la dirección IP del DMD (es el plugin **DMDUtil**, configurado para un « ZeDMD WiFi »).
2. **Con el primer paquete válido**, el DMD cambia **al instante**: sin reiniciar. La playlist se suspende y la pantalla muestra la mesa.
3. **Al terminar la partida**, la Recalbox avisa al DMD (script `marquee`, evento de fin de juego): sale del modo Pinball **enseguida**. Red de seguridad: si las imágenes se detienen, retoma por sí mismo tras **5 segundos** de silencio.
4. Durante la mesa, las alertas « Recalbox conectada / sin conexión » se apartan para no mostrarse encima de la mesa. Su brillo se restaura al salir.

## 2 · Puesta en marcha

### Lado DMD: la opción « Modo Pinball (VPX) »

![El bloque Arranque y modos](img/pinball-vpx/es/pinball_bloc_demarrage.png)

Página web → **Ajustes** → bloque **Arranque y modos** → casilla **Modo Pinball (VPX)**. Está **marcada por defecto** (firmware 3.58 y posteriores); en un DMD más antiguo o si la ha desmarcado, márquela y pulse **Guardar y reiniciar**. El ajuste solo surte efecto **al reiniciar** el DMD.

![La burbuja de ayuda](img/pinball-vpx/es/pinball_aide.png)

⚠️ **Lea la advertencia de la burbuja**: marcar esta opción **permite que un script de la Recalbox modifique automáticamente** el archivo de configuración de Visual Pinball (`VPinballX-configgen.ini`) al arrancar la Recalbox y después de cada partida. Desmarcada, el script está **inactivo** y no se toca ningún archivo de la Recalbox.

> En esta versión del firmware, el texto de la burbuja todavía dice « desactivado por defecto »: es un error del texto, la casilla está efectivamente marcada por defecto.

### Lado Recalbox: el script `dmd_vpx_config` (Modo 9)

Con los **scripts del Modo 9** instalados, **no hay nada que escribir a mano**: el script `dmd_vpx_config` se encarga. Actúa:

- al **arrancar** EmulationStation y **tras cada fin de partida**;
- nunca mientras una mesa está en marcha: espera a que VPX salga (3 minutos como máximo).

Garantiza en `VPinballX-configgen.ini`:

```
[Plugin.DMDUtil]
Enable = 1
ZeDMDWiFiEnabled = 1
ZeDMDWiFiAddr = <IP del DMD>

[Plugin.AlphaDMD]
Enable = 1
```

- **La IP del DMD** es la del DMD que realmente responde a esta Recalbox. Si el archivo contiene una **caducada** (DMD antiguo sustituido), se **corrige**.
- Toca **solo estas claves**. Se hace una copia del archivo original **una sola vez**: `VPinballX-configgen.ini.bak-dmd-autoconfig`.
- **Antes de cada lanzamiento de juego**, también pone `pinball.externaldmd=zedmd` en `recalbox.conf` (copia: `recalbox.conf.bak-dmd-externaldmd`). Sin esta línea, Recalbox **borra** el ajuste `Enable` de DMDUtil en cada lanzamiento y VPX no enviaría nada. Nunca sobrescribe otra elección suya (Pixelcade, dmdserver…).
- Registro: `/recalbox/share/system/logs/dmd_vpx_config.log` (una sola línea cuando corrige algo o tiene que esperar).
- Para cortar **definitivamente** la autoconfiguración: cree el archivo `/recalbox/share/userscripts/dmd_helpers/vpx_autoconfig.disabled`.

### Si prefiere ajustarlo todo a mano

Edite `/recalbox/share/system/configs/vpinball/VPinballX-configgen.ini` con las líneas de arriba (`ZeDMDWiFiAddr` = la IP de este DMD, sin comentario al final de la línea).

## 3 · ⚠️ La trampa del archivo .ini

Modifique este `.ini` **solo cuando no haya ninguna mesa en marcha**: VPX lo **reescribe al cerrarse**, desde su memoria; cualquier cambio hecho durante una mesa se pierde. Una actualización de Recalbox también puede reiniciarlo: el script lo vuelve a poner en el siguiente arranque.

Para comprobarlo: `vpinball.log` debe contener `ZeDMD WiFi enabled, connected to <IP>`.

## 4 · Con el modo Recalbox nativo

Si su Recalbox controla ella misma la pantalla (**Modo Recalbox nativo**, guía dedicada), la opción **Modo Pinball (VPX)** del DMD está **en gris**: el DMD anuncia « pinball desactivado » a la Recalbox. En ese caso manda el ajuste de Recalbox: opción **external DMD: zedmd** de Visual Pinball y dirección **ZeDMD WiFi** (`dmd.zedmd.wifi`) = la IP del DMD. El script `dmd_vpx_config` se alinea con esa dirección, así que solo la introduce **en un único sitio**.

## 5 · Según la mesa

- **Visor alfanumérico** (Bally, Williams): plugin **AlphaDMD** (activado por el script).
- **Mesa colorizada Serum**: `[Plugin.Serum]` y `SerumPath = <carpeta de la mesa>/altcolor` en el `.ini` de la mesa (si no, `Serum: No colorization file found`).
- Los DMD grandes (por ejemplo 192×64) se **reducen a 128×32**. Las mesas de 256×64 no se han probado.
- Nada que mostrar para las mesas electromecánicas ni las que usan PinUP Player.

Probado **solo con Recalbox** (DMD 128×32, Big Bang Bar, 6 mesas alfanuméricas de 8, una mesa colorizada, Batman).

## 6 · ¿No funciona?

### El DMD no se enciende durante la mesa
Compruebe por orden:
1. **Modo Pinball (VPX)** marcado y DMD **reiniciado**;
2. los scripts del **Modo 9** están instalados (si no, ajuste el `.ini` a mano);
3. `ZeDMDWiFiAddr` igual a la IP correcta del DMD (dirección fija: véase la guía « Wi-Fi »);
4. la línea `ZeDMD WiFi enabled, connected to…` en `vpinball.log`;
5. el registro `dmd_vpx_config.log`: « IP del DMD desconocida » significa que el DMD aún no se ha manifestado a la Recalbox.

### Mis ajustes del .ini han desaparecido
VPX reescribe el archivo al cerrarse y Recalbox puede reiniciarlo: vuelva a lanzar el **Modo 9** o reinicie EmulationStation (el script `dmd_vpx_config` los vuelve a poner).

### El DMD se queda en la mesa después de la partida
Debe retomar justo al terminar la partida, o 5 segundos después de que se detengan las imágenes. Si no, compruebe que los scripts del Modo 9 están al día (es el script `marquee` el que avisa al DMD).

### Quiero que la Recalbox deje de tocar estos archivos
Desmarque **Modo Pinball (VPX)** (y reinicie el DMD), o cree `vpx_autoconfig.disabled`.

→ Para ir más lejos: guías « Ajustes del DMD », « Modo Recalbox nativo » y « Wi-Fi ».
