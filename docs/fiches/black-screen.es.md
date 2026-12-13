# 35. 🌑 No se muestra nada: el árbol de decisión

[🇬🇧 English](black-screen.md) · [🇫🇷 Français](black-screen.fr.md) · **🇪🇸 Español**

> ¿Panel negro, con ruido o congelado? Siga estas comprobaciones **en orden**, de la más frecuente (alimentación) a la más rara. En cada paso, si el problema desaparece, deténgase.

## 1️⃣ La alimentación (causa n.º 1)

![1️⃣ La alimentación (causa n.º 1)](img/ecran-noir/es/01_cablage.png)

El DMD toma **toda** su corriente del cable USB. Una imagen clara enciende más LED: con un cable fino o un puerto flojo la imagen **se congela**, **se corrompe** o el puerto COM desaparece del PC.  
• Fuente de **5 V, 4 A o más**.  
• Cable USB **corto y grueso**.  
• Pruebe un **hub alimentado** o un cargador de 5 V.  
• **Baje el brillo** en la página web.  
**Reflashear no cambia nada**: es el presupuesto de potencia del USB.

## 2️⃣ El montaje

![2️⃣ El montaje](img/ecran-noir/es/02_final.png)

• El **cable plano** entre los dos paneles está bien conectado.  
• La placa DMDos está en el conector de **entrada** (no de salida).  
• Cables de alimentación **rojo↔rojo, negro↔negro**.  
• El ESP32 está bien enchufado en la placa.

## 3️⃣ La tarjeta microSD

`config.ini` debe estar **en la raíz** de una tarjeta **FAT32** de marca. Una tarjeta dudosa causa síntomas raros: vuelve a la pantalla de configuración Wi-Fi, ajustes que no se guardan, imagen congelada. **Apague, retire y vuelva a insertar bien** la tarjeta; si hace falta pruebe otra.

## 4️⃣ El firmware y el puerto COM

¿No hay puerto COM en el PC? Cambie el cable (de **datos**, no solo de carga) e instale el controlador **CP2102** o **CH340/CH341**. Para (re)flashear: vea la ficha « Flashear el firmware ». Para ver qué hace la placa, capture su registro serie: toolkit → **Diagnóstico** → **USB (serie)**.

## Preguntas frecuentes

**Sigue sin funcionar tras todo esto**

Abra un post en #support-en con una **foto** del montaje, las **versiones**, la **placa** (ESP32 / Pi) y el **log de arranque** (ficha « Cómo capturar un log »).

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
