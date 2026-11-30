# 🧪 Canal estable o alfa: ¿cuál usar?

[🇬🇧 English](alpha-stable.md) · [🇫🇷 Français](alpha-stable.fr.md) · **🇪🇸 Español**

> El proyecto publica en **dos canales**: **estable** (para todos) y **alfa** (para probadores, con novedades por adelantado y versiones alfa de Recalbox). Los usuarios del canal estable **no** deben instalar el alfa.

## Dos canales

![Dos canales](img/canaux-alpha/es/01_canaux.png)

• **Estable**: versiones probadas, ofrecidas por defecto. Es la buena opción si duda.  
• **Alfa**: novedades por adelantado, para **probadores** que quieran ayudar. El título del DMD muestra `ALPHA` (en rojo) o `STABLE` con el número de versión. Una alfa puede tener errores.  
Los avisos de actualización del toolkit y de la página web siguen **el canal de su DMD**.

## Cambiar de canal

Página web del DMD → **Ajustes** → sección **Canal**: elegir un canal **descarga e instala** el firmware (y, en una Pi, el demonio) de ese canal. El toolkit lee el canal del DMD, le avisa si no coincide y descarga el toolkit correspondiente. **Para volver a estable**, use la misma sección. Mantenga el DMD **alimentado** durante la operación.

## Ser probador en el Discord

En el canal de bienvenida, el botón **Tester** (o el comando `/alpha`) da el rol **Tester**: abre el **foro privado de soporte alfa** y el **plan de pruebas**. Elija pruebas en **#alpha-tests** y comunique el resultado con **`/alphatest`** (progreso: `/alphaprogress`). Indique siempre sus versiones (Recalbox, firmware, toolkit).

## Preguntas frecuentes

**¿Puedo poner la alfa en un DMD que uso a diario?**

Es posible pero no recomendable: una alfa puede tener errores. Si no es probador, quédese en **estable**.

**La actualización Wi-Fi del toolkit (Modo 14) está en gris**

El Modo 14 se desactiva cuando el canal del toolkit y el del DMD **difieren**. Póngalos en el mismo canal (Ajustes del toolkit) o cambie el canal del DMD desde su página web.

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
