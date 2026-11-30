# 🔘 El botón físico (GPIO 21) y sus gestos

[🇬🇧 English](physical-button.md) · [🇫🇷 Français](physical-button.fr.md) · **🇪🇸 Español**

> Un simple botón entre **GPIO 21 y GND** (resistencia pull-up interna, nada más que añadir) permite controlar el DMD: siguiente GIF, pausa, reloj al instante, brillo… Cada **gesto** recibe la acción que elija.

## El cableado

![El cableado](img/bouton/es/01_wiring.png)

Un pulsador **normalmente abierto** entre el pin **GPIO 21** y **GND**. Mismo cableado en **ESP32** y en **Raspberry Pi**. El pull-up es interno: no añada resistencia ni tensión.

## Los gestos y las acciones

Página web del DMD → **Botón** (`/config/button`): una acción por gesto.  
• **Corto** · **Doble** · **Largo** (~1,5 s) · **Muy largo** (~5 s).  
• Acciones: siguiente GIF, pausa/reanudar, reloj al instante, brillo, pantalla apagada, pantalla de información, URL de configuración, **diagnóstico Wi-Fi**, reiniciar…  
Las acciones de **mantenimiento** (reiniciar…) solo se ofrecen en el gesto muy largo.

## ¿Y el botón BOOT del ESP32?

Es otro botón, ya presente en la placa: una **pulsación corta** lanza el **diagnóstico Wi-Fi / Recalbox** (vea la ficha Wi-Fi). La Pi no lo tiene: use la acción « diagnóstico » del botón GPIO 21.

## Preguntas frecuentes

**El DMD reacciona solo / se reinicia sin motivo**

Si hay acciones asignadas al botón **sin que haya ningún botón conectado**, el pin flotante puede producir **pulsaciones fantasma**. Deje de usar el botón (acciones en « ninguna ») o conecte uno de verdad, y compruebe la versión del firmware.

**¿Qué botón elegir?**

Sirve cualquier pulsador simple normalmente abierto (cables en GPIO 21 y GND).

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
