# 41. 🔄 El DMD se reinicia en bucle o solo

[🇬🇧 English](reboot-loop.md) · [🇫🇷 Français](reboot-loop.fr.md) · **🇪🇸 Español**

> Un reinicio tiene una **causa**, y el registro la dice: caída de tensión (brownout), bloqueo del firmware o reinicio de software normal. Capture un registro **desde el arranque** y después lea la causa con la tabla de abajo o con `/diag`.

▶️ **Ver el vídeo**: <https://youtu.be/5nCNKx1bQX8?t=117>

## 1 · Leer la causa

![Las causas de reinicio](img/reboots-boucle/es/01_causes.png)

En el registro, la línea `rst:0x… (CAUSA)` da la razón del último arranque. Las causas que `/diag` reconoce:

- 🔴 **BROWNOUT_RESET** (y **RTCWDT_BROWN_OUT_RESET**): la tensión de alimentación ha caído. Alimentación de 5 V sólida (amperios suficientes), cables cortos y gruesos: vea la guía «No se muestra nada».
- 🔴 **TASK_WDT**, **INT_WDT**, **TG0WDT_SYS_RESET**, **TG1WDT_SYS_RESET**, **RTCWDT_RTC_RESET**, **RTCWDT_SYS_RESET**: el firmware se **bloqueó** (watchdog). Adjunte el registro **completo** a una publicación: contiene un **SHA ELF** que el desarrollador usa para encontrar la línea defectuosa.
- 🔴 **PANIC_RESET**: fallo (panic) y reinicio automático. Misma consigna.
- 🟠 **SW_CPU_RESET ×4 o más** en el mismo registro: algo reinicia el DMD en bucle. Y un **SW_CPU_RESET justo después de un fallo** se clasifica como 🔴.
- 🟢 **POWERON_RESET** (puesta en tensión, normal tras desenchufar), **DEEPSLEEP_RESET**, y un **SW_CPU_RESET** o **SW_RESET aislado** (guardar ajustes, actualización OTA, botón) son **normales**.

## 2 · Capturar el registro desde el arranque

1. Toolkit → pestaña **Diagnóstico** → **Fuente: USB (serie)** → elija el **puerto** → **Conectar** (115200 baudios). La conexión **no** reinicia la placa.
2. Haga clic en **Reiniciar la placa**: la captura muestra el banner de arranque (versión del firmware y causa del reset). Con otro monitor serie, abrir el puerto suele reiniciar el DMD solo.
3. Reproduzca el problema (déjelo funcionar hasta el próximo reinicio) y después **Exportar (.zip)**.
4. En el zip, **`serial_log.txt`** es el registro completo: envíelo con `/diag` (guía «Usar /diag»).

> Para un DMD que **se reinicia en bucle**, deje la captura funcionando el tiempo suficiente para que contenga varios reinicios: `/diag` cuenta las causas.

## 3 · Los otros culpables

- **Memoria baja** (playlist grande, muchos widgets activos): `/diag` avisa «Margen bajo» o «Crítico». Reduzca el número de widgets o de GIF muy pesados, o reinicie el DMD.
- **Botón GPIO 21**: unas acciones configuradas sin botón conectado pueden provocar **pulsaciones fantasma** (guía «Botón físico»).
- **Tarjeta microSD** defectuosa: vuelva a insertarla, pruebe otra (guía «No se muestra nada»).
- **Alimentación USB de un PC**: en algunos puertos, el DMD a **brillo máximo** se congela o pierde su Wi-Fi aunque funcione bien con brillo reducido.

## 4 · ¿Un solo reinicio tras un ajuste?

No es grave: guardar algunos ajustes, una actualización OTA o el botón reinician el DMD a propósito (**SW_CPU_RESET** aislado).
