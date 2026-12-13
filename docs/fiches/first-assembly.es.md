# 1. 🔧 Primer montaje — paneles, placa DMDos, ESP32 y alimentación

[🇬🇧 English](first-assembly.md) · [🇫🇷 Français](first-assembly.fr.md) · **🇪🇸 Español**

> Montar el DMD lleva unos **5 minutos, sin soldar**, con un simple destornillador. Esta ficha enumera el material, los 4 pasos y las trampas de alimentación. El montaje físico es el de **dmdos.net**; solo el **firmware** viene de RecalboxDMD.

## El material

• **ESP32 DevKit V1 USB-C** (38 pines), ~5 €.  
• **2 paneles LED HUB75 RGB P4, 64×32, 256×128 mm**, uno junto al otro → **128×32**, ~15-25 € cada uno.  
• **Placa DMDos Board V3** (recomendada: lector SD integrado, sin soldar), ~15 €.  
• Una **tarjeta microSD** de marca (ver abajo).  
• **Fuente de 5 V, 4 A o más**, ~10 €.  
• Tornillos M3 (no incluidos) y un destornillador.

## 1️⃣ Unir los dos paneles

![1️⃣ Unir los dos paneles](img/premier-montage/es/01.png)

Use las piezas de unión que vienen con la placa DMDos. Los tornillos no están incluidos: sirve cualquier tornillo M3.

## 2️⃣ Colocar la placa DMDos

![2️⃣ Colocar la placa DMDos](img/premier-montage/es/02.png)

Mantenga los componentes traseros orientados igual en ambos lados. Los dos conectores se parecen: uno es **entrada** y el otro **salida**. La placa solo funciona en la **entrada**.

## 3️⃣ Cablear la alimentación

![3️⃣ Cablear la alimentación](img/premier-montage/es/03.png)

Cables rojo/negro de cada panel a los bornes de la placa, **rojo↔rojo, negro↔negro** según la serigrafía. Después una los dos paneles con el cable plano suministrado.

## 4️⃣ Tarjeta SD, ESP32, alimentación

![4️⃣ Tarjeta SD, ESP32, alimentación](img/premier-montage/es/04.png)

Inserte la tarjeta SD preparada con el toolkit, enchufe encima el ESP32 **ya flasheado** y alimente por su puerto USB-C.  
  
⚠️ **No flashee el firmware de DMDos**: solo se reutilizan el hardware y la guía de montaje. Guía ilustrada: https://www.dmdos.net/#montaje

## Alimentación y tarjeta SD: las dos trampas

• El DMD toma **toda** su corriente del puerto/cable USB. Una imagen clara enciende muchos más LED que una oscura: con un cable fino o un puerto flojo la animación **se congela**, la imagen **se corrompe** o el puerto COM desaparece del PC. **No** es un fallo del firmware: reflashear no cambia nada.  
  En orden: cable USB **corto y de buena calidad** → **hub alimentado** o cargador de 5 V → **bajar el brillo** en la página web.  
• Una **microSD** dudosa o sin marca es la causa n.º 1 de síntomas raros (vuelve a la pantalla de configuración Wi-Fi, ajustes que no se guardan, imagen congelada). Use una tarjeta reciente y de marca. Ante la duda: apague, retire y vuelva a insertar bien la tarjeta.

## Preguntas frecuentes

**El panel queda negro o con ruido**

Compruebe la alimentación (5 V, amperaje suficiente), el cable plano entre paneles, el lado entrada/salida de la placa DMDos y que `config.ini` esté en la raíz de la SD. Publique una foto y el log de arranque en #support-en.

**¿Hay que soldar?**

No, con la placa DMDos Board V3: todo se atornilla o se enchufa.

**¿Paneles P4 o P5?**

Montaje ESP32: 2 paneles **P4 64×32**. Los **P5 64×32** son para el port Raspberry Pi (vea la ficha Raspberry Pi).

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
