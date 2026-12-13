# 11. 💡 Brillo, programación y orden de colores

[🇬🇧 English](luminosite.md) · [🇫🇷 Français](luminosite.fr.md) · **🇪🇸 Español**

> Ajuste la intensidad, programe franjas horarias y corrija colores invertidos: todo está en **Ajustes** en la página web.

## El brillo

![El brillo](img/luminosite/es/01_reglages.png)

Página web → **Ajustes** → **Brillo (%)**: la vista previa se aplica en directo en el DMD.  
Desde Recalbox, los scripts manuales **DMD Luminosite +10%** y **-10%** (instalados por el Modo 9) hacen lo mismo.

## El programador

**Ajustes** → marque el **Programador** → **Configurar** → **+ Añadir una franja**.  
Cada franja vale desde su hora hasta la siguiente; **0 %** apaga la pantalla; 24 franjas como máximo. La hora sigue la zona horaria del reloj. Un cambio manual se mantiene hasta la franja siguiente.

## El orden de colores

Si el rojo sale verde o azul, cambie el orden en **Ajustes** (RGB, RBG, GRB, GBR, BRG, BGR). El DMD muestra entonces **R, G, B** en grande durante 30 segundos: conserve el orden en el que R es rojo, G verde y B azul y pulse **Aplicar y reiniciar**.

## Preguntas frecuentes

**La imagen se congela con imágenes claras**

Suele ser la alimentación: baje el brillo, o use una fuente de 5 V más potente y un cable corto.

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
