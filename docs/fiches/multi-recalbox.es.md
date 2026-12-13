# 26. 🔁 Varias Recalbox, varios DMD

[🇬🇧 English](multi-recalbox.md) · [🇫🇷 Français](multi-recalbox.fr.md) · **🇪🇸 Español**

> Un solo DMD puede seguir **hasta 4 Recalbox** (cambia solo a la que responde), y varios DMD pueden seguir la **misma** Recalbox (un ESP32 y una Raspberry Pi a la vez, por ejemplo).

## Varias Recalbox, un solo DMD

![Varias Recalbox, un solo DMD](img/multi-recalbox/es/01_multi.png)

Página web del DMD → **Wi-Fi**: liste hasta **4 IP** de Recalbox separadas por comas (o `recalbox_ips=` en `config.ini`) y elija **Objetivo = Automático** o una Recalbox fija (1 a 4).  
El DMD se queda con la que responde; cuando se apaga, **sondea a las demás y cambia solo**, sin reconfiguración ni reinicio. Los paquetes de la otra Recalbox de la lista se ignoran para no mezclar nunca dos consolas. El toolkit (Modos 1 y 9) también acepta varias IP.

## Varios DMD, una misma Recalbox

Cada DMD que se anuncia a una Recalbox es alimentado por ella (marquee, marcadores, logros, widgets): un **ESP32 y una Raspberry Pi** pueden mostrar la misma Recalbox a la vez, incluso con una sola dirección. La elección sigue en la página web de **cada** DMD: con 2 Recalbox y 2 DMD, cada uno sigue la suya. Un DMD que calla desde hace **2 minutos** deja de ser alimentado.  
Requiere los scripts de Recalbox de la versión 10 (**Modo 9**).

## Preguntas frecuentes

**¿Hay que hacer algo cuando una Recalbox se apaga?**

No en modo **Automático**: el DMD cambia solo a otra Recalbox de la lista o vuelve a su playlist.

**¿Hay que instalar los scripts en cada Recalbox?**

Sí: lance el **Modo 9** para cada una (el toolkit acepta varias IP).

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
