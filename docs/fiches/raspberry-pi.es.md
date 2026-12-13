# 3. 🥧 El DMD en Raspberry Pi — instalación con el toolkit

[🇬🇧 English](raspberry-pi.md) · [🇫🇷 Français](raspberry-pi.fr.md) · **🇪🇸 Español**

> El mismo DMD con una **Raspberry Pi** en lugar del ESP32: mismos scripts de Recalbox, mismo contenido de tarjeta, mismas páginas web, widgets y temas. El toolkit prepara **toda la tarjeta SD de la Pi** de una vez (**Modo 1**, destino Raspberry Pi).

## Material

![Material](img/raspberry-pi/es/01_pi.png)

• **Raspberry Pi 3B o Pi 4** (validadas; Pi 400/CM4, Pi 2, Zero 2 previstas pero sin probar).  
• Una **placa de interfaz HUB75** tipo RPI2DMD (rpi2dmd.fr, o MM Workshop « PiDMD »).  
• **2 paneles P5 64×32** encadenados (128×32).  
• Un botón físico opcional entre GPIO 21 y GND.  
Si la imagen parpadea, ajuste `gpio_slowdown` (1 a 4) en `config.ini`; el software elige un valor según el modelo.

## Instalar

**1.** Toolkit del PC → arriba, **Destino: Raspberry Pi**.  
**2.** **Modo 1**: el asistente parte de una **tarjeta SD vacía** y prepara una tarjeta lista: formateo, Raspberry Pi OS Lite, su Wi-Fi / usuario / SSH, el software del DMD y sus logos en una partición `RBPIDMD`. Windows pide permisos de administrador; **la tarjeta se borra** tras confirmar.  
**3.** Ponga la tarjeta en la Pi, encienda y espere **2 a 3 minutos**: el DMD muestra **Página de configuración** y su dirección (o `http://rbpidmd.local/`).  
**4.** Indique la IP de Recalbox en los ajustes Wi-Fi y lance el **Modo 9**: los scripts son **los mismos** que para el ESP32.  
  
Sin Wi-Fi válido, la Pi abre la red **RecalBox-DMD-Config** (dirección 192.168.4.1).

## Actualizar la Pi

• **Página web del DMD** → **Ajustes**: aparece un aviso cuando se publica una versión, botón **Actualizar ahora** (~1 minuto, SHA-256 verificado, **vuelta automática** a la versión anterior si falla el arranque).  
• O **Modo 17** del toolkit (instalar / actualizar en una Pi ya arrancada).  
Su `config.ini` y el contenido de la tarjeta nunca se sobrescriben. El **Modo 16** solo prepara una tarjeta (sustituye a Raspberry Pi Imager).

## Preguntas frecuentes

**¿ESP32 o Raspberry Pi?**

Mismas funciones. El ESP32 es más barato y se monta sin soldar con la placa DMDos (paneles P4); la Pi controla paneles P5 mediante una placa HUB75. En su post de soporte, indique siempre cuál usa.

**La Pi no tiene Wi-Fi operativo, ¿cómo la configuro?**

Conecte un móvil a la red **RecalBox-DMD-Config** (192.168.4.1) creada por la Pi e introduzca su red. Mejor: indíquela ya en el Modo 1.

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
