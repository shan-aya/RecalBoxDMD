# 27. ⬆️ Actualizar el firmware del DMD (sin cable)

[🇬🇧 English](mise-a-jour.md) · [🇫🇷 Français](mise-a-jour.fr.md) · **🇪🇸 Español**

> El cable USB solo sirve para el **primer** flasheo. Después las actualizaciones van por **Wi-Fi**: desde la página web del DMD o desde el toolkit.

## Desde la página web (ESP32)

![Desde la página web (ESP32)](img/mise-a-jour/es/01_fw.png)

Página web del DMD → **Ajustes** → sección **Firmware**: cuando hay una versión publicada, pulse **Actualizar**.  
Cuente unos **2 minutos**: pantalla apagada un momento, varios reinicios. **No corte la alimentación.** Se comprueban el tamaño y la huella SHA-256, y la versión anterior vuelve sola si la nueva no arranca.

## Desde el toolkit o en Raspberry Pi

**ESP32**: toolkit → pestaña **Avanzado** → **Modo 14**. Está desactivado si el canal del toolkit (estable o alfa) difiere del del DMD: use el toolkit del canal del DMD.  
**Raspberry Pi**: página web → **Ajustes** → **Actualizar ahora** (~1 minuto), o **Modo 17** del toolkit.

## Después de actualizar

Sus ajustes y el contenido de la tarjeta microSD se conservan. Si la página web anuncia **nuevos scripts de Recalbox**, vuelva a lanzar el **Modo 9** (o el Modo 1).

## Preguntas frecuentes

**La actualización falla**

Compruebe el Wi-Fi y el acceso a Internet del DMD. En **modo nativo Recalbox** con firmware 3.84 o anterior (`echec:heure`): desmarque el modo nativo, actualice y vuelva a marcarlo. Como último recurso, reflashee por USB.

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
