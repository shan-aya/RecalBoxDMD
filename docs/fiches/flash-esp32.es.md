# 2. ⚡ Flashear el firmware en el ESP32 (instalador web)

[🇬🇧 English](flash-esp32.md) · [🇫🇷 Français](flash-esp32.fr.md) · **🇪🇸 Español**

> Lo más fácil: el **instalador web**, en un minuto, desde Chrome o Edge. Sin Arduino IDE, nada que instalar. Se hace **una sola vez**; las actualizaciones posteriores son OTA (vea « Cómo actualizar el firmware »).

## Opción A — instalador web (recomendada)

![Opción A — instalador web (recomendada)](img/flash-esp32/es/01_installer.png)

**1.** Abra https://shan-aya.github.io/RecalBoxDMD/ con **Chrome o Edge** (no Firefox).  
**2.** Conecte el ESP32 al PC por USB (cable de **datos**, no solo de carga).  
**3.** Pulse el botón azul **« Instalar el firmware para ESP32 »** (el botón Pi es para la Raspberry Pi; la página tiene un selector ES arriba a la derecha): se abre la página del instalador web.  
**4.** Pulse **« ⚡ Instalar RecalBoxDMD »** y elija el puerto COM.  
**5.** Marque **« Erase device »** en una primera instalación, o si el ESP32 viene de otro firmware (p. ej. DMDos).  
**6.** Espere al final (~1 minuto) y desconecte.  
  
Se flashea tal cual el último firmware precompilado del repositorio.

## Otros métodos

• **esptool** (línea de comandos): `esptool.py --chip esp32 --port COM3 write_flash 0x0 RecalBox_DMD.ino.merged.bin` (imagen fusionada, carpeta `binaries/` del repositorio).  
• **Arduino IDE** (compilar usted mismo): placa **ESP32 Dev Module**, flash de **4 MB**, esquema de particiones **Huge APP**. Solo para quien quiera modificar el código.

## ¿Y después?

Monte el ESP32 flasheado en la placa DMDos con la tarjeta SD preparada por el **Modo 1** del toolkit (vea la ficha de la tarjeta SD) y encienda: el primer arranque le guía con el Wi-Fi.  
La línea `Chip is ESP32-D0WD-V3 (revision vX.X)` mostrada al flashear indica la revisión del chip; algunas revisiones son más sensibles a una alimentación justa.

## Preguntas frecuentes

**No aparece ningún puerto COM**

Pruebe otro cable (de **datos**) y luego instale el controlador USB del chip: **CP2102** (Silicon Labs) o **CH340/CH341** según su placa.

**El botón Instalar no hace nada**

Use Chrome o Edge (el navegador debe admitir el puerto serie) y cierre cualquier programa que ya use el puerto COM (monitor serie, toolkit).

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
