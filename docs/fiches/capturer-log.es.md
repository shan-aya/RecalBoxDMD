# 43. 🧾 Capturar el registro (log) del DMD

[🇬🇧 English](capturer-log.md) · [🇫🇷 Français](capturer-log.fr.md) · **🇪🇸 Español**

> El **registro serie** cuenta lo que hace el DMD: versión, causa del último reinicio, Wi-Fi, tarjeta SD, memoria. Es la pieza más útil para el soporte. Esta guía explica cómo obtenerlo **limpiamente** y, sobre todo, **qué archivo** enviar.

▶️ **Ver el vídeo**: <https://youtu.be/5nCNKx1bQX8?t=138>

## 1 · Con el toolkit (ESP32 por USB)

![El monitor USB de la pestaña Diagnóstico (dirección oculta)](img/capturer-log/es/diag_usb_connecte.png)

Toolkit → pestaña **Diagnóstico**. El **registro** es el marco de la derecha.

1. Conecte el ESP32 al PC con un cable de **datos** (no «solo carga»).
2. **Fuente**: elija **USB (serie)**. La otra opción, **Wi-Fi (eventos)**, **no** da el registro en bruto: reconstruye eventos (reinicio, desconexiones Wi-Fi, memoria…) a partir de las mediciones del DMD, porque ni el ESP32 ni la Pi exponen su registro por la red.
3. **Puerto**: elija el de la placa (aquí «COM4 — Silicon Labs CP210x»). **Actualizar** vuelve a leer la lista de puertos. **Baudios**: **115200** (valor por defecto).
4. **Conectar**. El mensaje verde dice «Conectado a COM4 (115200 baudios) — **la placa NO se reinicia**»: el registro se muestra a partir de ahora, sin reiniciar nada. El botón pasa a ser **Desconectar**.
5. **Reiniciar la placa**: úselo si quiere ver el **banner de arranque** (versión del firmware, causa del último reinicio). Es el buen momento para capturar un problema que ocurre **al arrancar**.
6. Reproduzca el problema. **Borrar** vacía la visualización si necesita empezar de cero.

### El filtro «Ocultar líneas que contengan»

El campo contiene **`WIFIPS`** por defecto: algunas líneas (hasta varios miles por segundo en algunos DMD) ahogarían el registro, así que no se conservan. El contador de la derecha indica el número de líneas descartadas. Puede cambiar la palabra clave o vaciarla. En la captura de arriba, el filtro se amplió también para ocultar las líneas que contienen direcciones IP, de modo que ninguna aparezca en la imagen.

## 2 · Obtener el archivo que enviar

Es el paso en el que más se falla. Los botones de la parte inferior del toolkit:

- **Ver informe: HTML / TXT**: abre el **informe** de diagnóstico (PC, puertos USB, DMD, mediciones). **No** es el registro en bruto.
- **Copiar (bloc de notas)**: copia este **informe** en el portapapeles.
- **Exportar (.zip)**: escribe una carpeta completa. **Es esta la que hace falta para el soporte.** El zip contiene, entre otros:
  - `report.html` y `report.txt`: el informe;
  - **`serial_log.txt`**: el **registro serie completo**;
  - `wifi_samples.csv`: las mediciones Wi-Fi en tabla;
  - archivos de configuración del DMD y de la red del PC (contraseñas ocultas).

> **Para `/diag` en Discord**, abra el zip y envíe **`serial_log.txt`**: es el que el bot sabe leer (busca en él las líneas de arranque y de fallo). El informe solo no basta.

Si no se pudo leer la versión de Recalbox, el toolkit se lo dice al exportar: encienda la Recalbox y vuelva a exportar, el soporte lo necesita.

## 3 · Enviarlo

- **Análisis inmediato**: en Discord, `/diag` + `serial_log.txt` (guía «Usar /diag»).
- **Petición de ayuda**: en la pestaña Diagnóstico, bloque **Discord**: escriba `/dmdlink` en el servidor de Discord para obtener un **código de emparejamiento**, introdúzcalo y después **Solicitud de soporte**. La ventana muestra **exactamente lo que se envía** (direcciones IP, direcciones MAC y nombre del Wi-Fi retirados), con el zip como adjunto, y **no se envía nada sin su clic en Enviar**. La publicación creada es **pública** (título, descripción, versiones); el informe detallado solo lo puede leer el equipo de soporte (guía «Solicitud de soporte»).

## 4 · En una Raspberry Pi

La Pi no expone un registro serie en bruto por la red. Use la **medición Wi-Fi** de la misma pestaña (**Detectar** y después **Iniciar medición**) y después **Exportar (.zip)**.

## 5 · ¿Ningún puerto serie?

La lista muestra «Ningún puerto serie (conecte el ESP32 por USB)»: cambie de cable (de **datos**), instale el controlador **CP2102** o **CH340/CH341** y cierre cualquier programa que ya ocupe el puerto. El mensaje «falta pyserial» significa que el módulo de lectura serie no está instalado en el Python que usa el toolkit.
