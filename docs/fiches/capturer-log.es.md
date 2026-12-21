# 43. 🧾 Capturar el registro (log) del DMD

[🇬🇧 English](capturer-log.md) · [🇫🇷 Français](capturer-log.fr.md) · **🇪🇸 Español**

> El **registro serie** cuenta lo que hace el DMD: versión, causa del último reinicio, Wi-Fi, tarjeta SD. Es lo más útil para el soporte.

## Con el toolkit (ESP32 por USB)

**1.** Conecte el ESP32 al PC con un cable de **datos**.  
**2.** Toolkit → **Diagnóstico** → **USB (serie)** → **Conectar** (115200 baudios).  
**3.** Pulse **Reiniciar la placa** para ver el banner de arranque.  
**4.** Reproduzca el problema, luego botón **TXT** → **Copiar** y guárdelo en un archivo `.txt`.

## El paquete completo para el soporte

**Exportar (.zip)** reúne el informe (PC, puertos USB, DMD, mediciones), el registro serie completo y las mediciones. Las contraseñas se ocultan. En una **Raspberry Pi**, use la medición **Wi-Fi** de la misma pestaña y exporte.

## Enviarlo

En Discord: `/diag` + el archivo `.txt` o `.log` para un análisis inmediato y adjúntelo a su post de soporte.

## Preguntas frecuentes

**Ningún puerto serie**

Cambie el cable (de datos), instale el controlador **CP2102** o **CH340/CH341** y cierre cualquier programa que ya use el puerto.

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
