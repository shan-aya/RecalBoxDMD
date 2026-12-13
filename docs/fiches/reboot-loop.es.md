# 36. 🔄 El DMD se reinicia en bucle o solo

[🇬🇧 English](reboot-loop.md) · [🇫🇷 Français](reboot-loop.fr.md) · **🇪🇸 Español**

> Un reinicio tiene una **causa**, y el log la dice: brownout (alimentación), congelación del firmware o reinicio de software normal. Capture un log **desde el arranque** y lea la causa con la tabla de abajo o con `/diag`.

## Leer la causa

![Leer la causa](img/reboots-boucle/es/01_causes.png)

En el log, la línea `rst:0x… (CAUSA)` da el motivo del último arranque:  
🔴 **BROWNOUT**: cayó la tensión → alimentación, vea la ficha « No se muestra nada ».  
🔴 **TASK_WDT / INT_WDT / PANIC**: el firmware se congeló o falló → adjunte el **log completo** a un post (contiene un **SHA ELF** que el desarrollador usa para hallar la línea defectuosa).  
🟠 **SW_CPU_RESET ×4 o más**: algo lo reinicia sin parar.  
🟢 **POWERON_RESET** y un **SW_CPU_RESET aislado** (guardar ajustes, actualización OTA, botón) son **normales**.

## Capturar el log desde el arranque

Toolkit → pestaña **Diagnóstico** → **USB (serie)** → **Conectar** (115200 baudios) y después **Reiniciar la placa**: la captura muestra entonces el banner de arranque (versión del firmware y causa del reset). Con otro monitor serie, abrir el puerto suele reiniciar el DMD solo. Reproduzca el problema, detenga, guarde el `.txt` (botón **TXT** → **Copiar**) y luego `/diag` (ficha « Usar /diag »).

## Los otros culpables

• **Memoria baja** (playlist grande, muchos widgets activos): `/diag` avisa « Margen bajo » o « Crítico ». Reduzca el número de widgets o de GIF muy pesados.  
• **Botón GPIO 21**: acciones asignadas sin botón conectado pueden dar **pulsaciones fantasma** (vea la ficha Botón).  
• **Tarjeta microSD** defectuosa: vuelva a insertarla, pruebe otra.

## Preguntas frecuentes

**Un solo reinicio tras un ajuste, ¿es grave?**

No: guardar algunos ajustes, una actualización OTA o el botón reinician el DMD a propósito.

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
