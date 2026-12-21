# 44. 🩺 Usar /diag: hacer analizar un log

[🇬🇧 English](using-diag.md) · [🇫🇷 Français](using-diag.fr.md) · **🇪🇸 Español**

> Escriba `/diag` y adjunte su log serie: el bot **lo analiza al instante** y clasifica lo que encuentra (🔴 grave, 🟠 a vigilar, 🟢 normal). No se **guarda** nada: el archivo se lee en memoria y se olvida, y nunca se copian direcciones IP/MAC.

## Hacer un análisis

**1.** Capture un log: toolkit → pestaña **Diagnóstico** → **USB (serie)** → **Conectar** y después **Reiniciar la placa** para ver la versión y la causa del último reset (o un monitor serie a **115200 baudios**).  
**2.** Reproduzca el problema, luego botón **TXT** → **Copiar** y guárdelo como `.txt` (8 MB máximo).  
**3.** En Discord: `/diag` + el archivo. Después adjunte el mismo archivo a su post de soporte.

## Qué mira /diag

• **Versión del firmware** comparada con la última publicada.  
• **Fallos** (Guru Meditation, watchdog…) con el SHA ELF.  
• **Causa de cada reinicio** (brownout, watchdog, software…).  
• **Memoria**: mínimo libre y bloque mayor (umbrales orientativos).  
• **Wi-Fi**: motivos de desconexión (contraseña errónea, red no encontrada, señal perdida) y señal débil (≤ −78 dBm).  
• **Actualización OTA**: respuesta HTTP del servidor.  
• **Tarjeta SD**: mensajes de ausencia o ilegibilidad.

## El diagnóstico en el panel

![El diagnóstico en el panel](img/diag-log/es/01_panel.png)

Sin PC: una **pulsación corta del botón BOOT** del ESP32 (o la página web **Diagnóstico**) lanza un diagnóstico que mide la **señal Wi-Fi**, la **pérdida**, la **latencia** y el **jitter** hacia Recalbox, y lo muestra en 4 páginas del panel. En la Pi: la acción « diagnóstico » del botón GPIO 21 o la página **Diagnóstico**.

## Preguntas frecuentes

**El bot dice « Nothing abnormal » pero tengo un problema**

Puede que el log no contuviera el momento del problema. Capture de nuevo **hasta que ocurra** y describa lo que ve y cuándo en su post.

**¿El bot guarda mi log?**

No: se lee en memoria y se olvida. Aun así, no publique nunca contraseñas Wi-Fi ni tokens.

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
