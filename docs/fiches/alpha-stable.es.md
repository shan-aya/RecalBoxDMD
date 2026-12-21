# 27. 🧪 Canal estable o alfa: ¿cuál usar?

[🇬🇧 English](alpha-stable.md) · [🇫🇷 Français](alpha-stable.fr.md) · **🇪🇸 Español**

> El proyecto publica en **dos canales**: **estable** (para todos) y **alfa** (para probadores, con novedades por adelantado). Esta guía explica cómo distinguirlos, cómo pasar de uno a otro, qué hace el toolkit cuando los canales no coinciden y cómo ser probador.

## 1 · Dos canales

- **Estable**: versiones probadas, ofrecidas por defecto. Es la buena opción si duda.
- **Alfa**: novedades por adelantado, para **probadores**. Una alfa puede tener errores. **Si no es probador, quédese en la estable.**

El canal afecta a **cuatro elementos**, cada uno con su número: el **firmware del DMD** (o el demonio de la Pi), los **scripts de Recalbox**, el **toolkit de PC** y las **páginas web** del DMD. Los avisos de actualización comparan siempre cada elemento con la última versión **del canal de su DMD**.

### Cómo saber en cuál está

- **Página web del DMD**: el título muestra `STABLE` o `ALPHA` (en rojo) con el número de versión.
- **Toolkit**: en una versión alfa, la ventana se titula `*** ALPHA ***`, la barra de título es roja y el número de compilación lleva la mención «ALPHA». El toolkit alfa solo existe en versión **portable** (sin instalador).

## 2 · Cambiar el canal del DMD

![El bloque «Canal del firmware» de la página Ajustes](img/reglages-dmd/es/reglages_bloc_canal.png)

Página web del DMD → **Ajustes** → bloque **Canal del firmware**. **Canal actual** muestra el canal y la versión (aquí «STABLE (v4.19)»), y el botón de la derecha propone **el otro** canal («Pasar al canal ALPHA…» desde stable, «Pasar al canal STABLE…» desde alpha).

Una ventana de confirmación le avisa: el DMD va a **descargar e instalar** el firmware del canal elegido (y, en una Pi, el demonio) y después **reiniciar** (aproximadamente 1 minuto). Atención: **la versión del canal elegido puede ser más antigua que la instalada** (por ejemplo al volver de la alfa a la estable). Mantenga el DMD **alimentado** durante la operación.

> El detalle de esta página está en la guía «La página Ajustes del DMD».

## 3 · Qué hace el toolkit

El toolkit no abre ninguna ventana al iniciarse. Cuando algo **no coincide**, aparece una insignia **⚠ n** en el banner del destino; un clic abre el detalle. Cada problema va seguido de su línea **→ Solución** y de un botón. Con varios DMD o Recalbox, el aviso nombra el DMD (ESP32 o Pi, IP) y la Recalbox afectados.

Las comprobaciones ligadas a los canales:

- **El DMD anuncia un canal distinto al del toolkit**: una alerta propone descargar el toolkit **del canal del DMD**. El botón abre la página de la última versión de ese canal.
- **El canal del DMD no corresponde a su Recalbox**: la compatibilidad sigue la **versión mayor de Recalbox**: **10 = línea estable**, **11 = línea alfa**. El toolkit se lo indica y propone la solución.
- **Scripts de Recalbox desactualizados**: los scripts recomendados siguen el perfil de la Recalbox (10 → lote estable, 11 → lote alfa), no solo el canal del DMD.
- **Toolkit, firmware, demonio de la Pi o temas de citas más recientes** que los suyos: aviso de actualización, con un enlace **Notas de la versión** que abre la entrada correspondiente del registro de cambios en GitHub (un globo la muestra al pasar el ratón).

Los recursos descargados por el **Modo 1** (instalación) también siguen el **canal del DMD elegido**.

El toolkit alfa añade funciones propias de la alfa (pestaña Personalizar: **Reemplazo de logos** y **Gestión de GIFs de los juegos**; envío de listas de reproducción por Wi-Fi a una Pi). Las funciones que su DMD no sabe hacer aparecen **atenuadas con el motivo** y la mención **[ALPHA]**: haga clic en el botón para saber por qué.

## 4 · Ser probador en Discord

En el canal de bienvenida, el botón **«Unirse / salir de los probadores alfa»** (🧪), o el comando **`/alpha`**, le da el rol **Tester**. El mismo botón lo quita: es un interruptor. Discord no sabe qué canal usa: la inscripción se hace bajo su palabra.

El rol abre el **foro privado de soporte alfa** y el **plan de pruebas**:

- elija una prueba en **#alpha-tests** (una publicación por prueba, con los pasos y el resultado esperado);
- comunique el resultado con **`/alphatest`**;
- siga su progreso con **`/alphaprogress`**.

Indique siempre sus **versiones** (Recalbox, firmware, toolkit). En el toolkit alfa, **Diagnóstico → Discord → Rellenar las pruebas ALFA** rellena el plan desde la herramienta: el resultado se envía con las versiones realmente detectadas, y una prueba solo cuenta como «lista para estable» si se hizo con esas versiones.

## 5 · ¿No funciona?

### ¿Puedo poner la alfa en un DMD de uso diario?

Es posible, pero no se recomienda: una alfa puede tener errores. Si no es probador, quédese en la **estable**.

### El Modo 14 del toolkit está atenuado

Se desactiva cuando el canal del toolkit y el del DMD **difieren**. Use el toolkit del canal de su DMD (la alerta ⚠ se lo propone), o cambie el canal del DMD desde su página web.

### He cambiado de canal y la versión ha bajado

Es normal: la última versión de la estable puede ser más antigua que su alfa. La ventana de confirmación se lo advertía.

### No veo el foro alfa en Discord

Compruebe que tiene el rol **Tester** (el botón es un interruptor: un segundo clic lo quita).
