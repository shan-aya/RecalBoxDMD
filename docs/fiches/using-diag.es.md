# 44. 🩺 Usar /diag: hacer analizar un registro

[🇬🇧 English](using-diag.md) · [🇫🇷 Français](using-diag.fr.md) · **🇪🇸 Español**

> Escriba `/diag` y adjunte su **registro serie**: el bot lo **analiza enseguida** y clasifica lo que encuentra: 🔴 grave, 🟠 a vigilar, 🟢 normal, ℹ️ información. No se **almacena** nada: el archivo se lee en memoria y se olvida, y las direcciones IP y MAC nunca se copian en la respuesta.

▶️ **Ver el vídeo**: <https://youtu.be/5nCNKx1bQX8?t=138>

## 1 · Hacer un análisis

1. Capture el registro (guía «Capturar el registro del DMD»): toolkit → **Diagnóstico** → **USB (serie)** → **Conectar** y después **Reiniciar la placa** si el problema ocurre al arrancar.
2. Reproduzca el problema, luego **Exportar (.zip)** y abra el zip: el archivo que hay que enviar es **`serial_log.txt`** (el **registro completo**). Los botones TXT y Copiar dan el *informe*, no este registro.
3. En Discord: `/diag` + este archivo (**8 MB como máximo**). Por defecto la respuesta **solo la ve usted**; la opción **public** la hace visible para todos, por ejemplo en una publicación de soporte.
4. Después adjunte el mismo archivo a su publicación de soporte.

## 2 · Lo que mira /diag y cómo lo dice

| Lo que busca | Resultado |
|---|---|
| **Versión del firmware** (banner de arranque) | 🟢 si está al día, 🟠 si hay publicada una versión más reciente («actualice primero»). **Sin banner** (captura iniciada después del arranque): le pide que reinicie el DMD durante la captura. |
| **Fallo** (Guru Meditation, abort, Backtrace, watchdog de tarea, memoria corrupta…) | 🔴 con el **SHA ELF** (la huella del firmware que el desarrollador usa para encontrar la línea defectuosa): adjunte el registro **completo**. |
| **Causa de cada reinicio** (`rst:0x… (CAUSA)`) | Vea la guía «El DMD se reinicia en bucle». |
| **Memoria** | 🟢 correcta; 🟠 **Margen bajo** si el mínimo libre baja de 40 KB o el bloque más grande de 20 KB; 🔴 **Crítico** por debajo de 25 KB libres o de un bloque de 12 KB: fallos probables (¿playlist grande, demasiados widgets?). |
| **Wi-Fi**: desconexiones | La razón más frecuente se traduce: contraseña incorrecta o señal débil (15, 202, 204), red no encontrada (201), pérdida de la señal del router (200), router que cierra el enlace (8, normal si el router se reinicia). |
| **Wi-Fi**: señal | 🟠 si la señal baja a **−78 dBm o menos**: acerque el DMD o el router. |
| **Actualización OTA** | 🔴 si el servidor responde algo distinto de HTTP 200: compruebe el acceso a Internet del DMD. |
| **Tarjeta SD** | 🟠 si mensajes indican una tarjeta ausente o ilegible: vuelva a insertarla o reformatéela en FAT32. |
| **Líneas de error del sistema** `E (…)` | 🟠 con el número de líneas y la primera. |

Si nada es anormal: «Nothing abnormal in this log». Si el problema persiste, describa lo que ve y cuándo.

## 3 · El diagnóstico en la pantalla

![El diagnóstico en la pantalla](img/diag-log/es/01_panel.png)

Sin PC: una **pulsación corta del botón BOOT** del ESP32 (o la página web **Diagnóstico**) lanza un diagnóstico que mide la **señal Wi-Fi**, la **pérdida**, la **latencia** y el **jitter** hacia la Recalbox, y lo muestra en 4 páginas de la pantalla. En la Pi: la acción «diagnóstico» del botón GPIO 21, o la página **Diagnóstico**. Vea la guía «La página Diagnóstico».

## 4 · Preguntas frecuentes

### El bot dice «Nothing abnormal» pero tengo un problema

Quizá el registro no contenía el momento del problema. Capture de nuevo **hasta que ocurra** y describa en su publicación lo que ve y cuándo. Compruebe también que envió `serial_log.txt` y no el informe.

### El bot dice «No boot banner»

Su captura empezó después del arranque. Haga clic en **Reiniciar la placa** durante la captura.

### ¿Guarda el bot mi registro?

No: se lee en memoria y se olvida. No publique nunca una contraseña Wi-Fi ni un token; el toolkit oculta las contraseñas en el zip, pero relea antes de enviar.
