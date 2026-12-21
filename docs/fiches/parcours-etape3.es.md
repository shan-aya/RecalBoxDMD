# 🗺️ Recorrido B: conectar y ajustar su DMD

[🇬🇧 English](parcours-etape3.md) · [🇫🇷 Français](parcours-etape3.fr.md) · **🇪🇸 Español**

> ¿Su DMD está montado y su tarjeta lista? Este es el **recorrido completo en 5 pasos**, en orden, para conectarlo a su red y a su Recalbox y ajustarlo. Cada paso tiene su ficha detallada; el vídeo de 11 minutos los recorre todos.

## Los 5 pasos

**1. El Wi-Fi** (todos) : conectar el DMD a su red, encontrar su IP y fijarla.  
[Ficha 7](https://discord.com/channels/1566550819065561199/1575399691859001409) · [guía](https://shan-aya.github.io/RecalBoxDMD/fiches/wifi-dmd.es.html) · [vídeo 0:23](https://youtu.be/loG5fLdHedw?t=23)  
  
**2. Los scripts de Recalbox** (con Recalbox) : hacer que el DMD sepa lo que ocurre en la Recalbox: juego elegido, juego lanzado, reposo.  
[Ficha 8](https://discord.com/channels/1566550819065561199/1575399676256198683) · [guía](https://shan-aya.github.io/RecalBoxDMD/fiches/recalbox-scripts.es.html) · [vídeo 3:47](https://youtu.be/loG5fLdHedw?t=227)  
  
**3. La página web del DMD** (todos) : configurar el DMD desde un navegador, página por página.  
[Ficha 9](https://discord.com/channels/1566550819065561199/1581387391585878100) · [guía](https://shan-aya.github.io/RecalBoxDMD/fiches/page-web.es.html) · [vídeo 5:53](https://youtu.be/loG5fLdHedw?t=353)  
  
**4. Brillo y colores** (todos) : fuerza de la pantalla, apagado nocturno, orden de los colores.  
[Ficha 10](https://discord.com/channels/1566550819065561199/1581387361328037955) · [guía](https://shan-aya.github.io/RecalBoxDMD/fiches/luminosite.es.html) · [vídeo 7:37](https://youtu.be/loG5fLdHedw?t=457)  
  
**5. El modo nativo** (con Recalbox, opcional) : dejar que la Recalbox dibuje la pantalla. En caso de duda, quédese con los scripts.  
[Ficha 11](https://discord.com/channels/1566550819065561199/1575399655989182468) · [guía](https://shan-aya.github.io/RecalBoxDMD/fiches/recalbox-native-mode.es.html) · [vídeo 9:08](https://youtu.be/loG5fLdHedw?t=548)

## Quién hace qué

• **ESP32 con Recalbox**: los 5 pasos. El modo nativo es opcional.  
• **ESP32 sin Recalbox**: pasos 1, 3 y 4.  
• **Raspberry Pi**: el Wi-Fi se elige cuando el toolkit escribe la tarjeta; después, los mismos pasos según tenga o no una Recalbox.  
  
Cada capítulo del vídeo indica a quién va dirigido: salte los que no le afecten. ¿Aún sin montar ni flashear? Empiece por las fichas 1 a 6.

## Preguntas frecuentes

**¿Por dónde empiezo?**

Por el paso 1, el Wi-Fi: sin red, el DMD no puede abrirse en un navegador ni recibir lo que hace la Recalbox.

**¿Scripts o modo nativo?**

En caso de duda, quédese con los scripts (paso 2). El modo nativo (paso 5) es una opción: la Recalbox dibuja la pantalla y el DMD solo muestra.

**¿Qué versión del vídeo veo?**

La de su idioma: los enlaces de cada paso de arriba ya apuntan al minuto correcto.

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
