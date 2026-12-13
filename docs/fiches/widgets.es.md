# 19. 🧩 Los widgets del DMD: reloj, tiempo, marcadores, citas…

[🇬🇧 English](widgets.md) · [🇫🇷 Français](widgets.fr.md) · **🇪🇸 Español**

> Entre dos GIF, el DMD puede mostrar **widgets**: reloj, fecha, tiempo, marcadores en directo, citas, ambientes, widgets de Recalbox. Todo se ajusta en la página web **Widgets y Reloj** (`/config/widgets`), con un botón **Vista previa** para reproducir un widget al instante.

## Cómo funciona

![Cómo funciona](img/widgets/es/01_date.png)

Cada widget está **desactivado**, **en lugar del reloj** (alterna con él) o **además** (se reproduce después), con su **duración** en segundos. **Disparador**: cada N GIF o cada N minutos. **Fondo**: playlist de GIF o **solo widgets**. Un juego que arranca recupera la pantalla en cualquier momento.

## Widgets disponibles

![Widgets disponibles](img/widgets/es/02_weather.png)

🕰️ **Reloj**: 9 temas (Tetris, Pac-Man, Invaders, Pong, Neón, Plasma, Vida, Estrellas, Lluvia).  
📅 **Fecha** · 🌅 **Efemérides** (amanecer/atardecer, luna) · ⏳ **Cuenta atrás** (10 eventos máx.).  
🌦️ **Tiempo**: temperatura, mín/máx, condiciones (open-meteo.com).  
⚽ **Marcadores en directo**: fútbol, baloncesto, hockey, NFL, béisbol, rugby, vía ESPN, sin clave.  
🌀 **Ambiente**: plasma, lluvia, estrellas, vida, líquido, arena, arena 2, lámpara de lava.  
💬 **Citas y quiz** (vea su ficha).  
🏆🎁🩺 **Recalbox**: desafío, recompensas, salud (requiere Modo 9).

## Qué necesita cada uno

![Qué necesita cada uno](img/widgets/es/03_health.png)

• **Fecha, cuenta atrás**: la hora (NTP, es decir Wi-Fi).  
• **Efemérides, tiempo, cielo**: su **ubicación** (página **Lugar**); el tiempo requiere Internet.  
• **Marcadores**: Internet (ESPN); hasta 3 competiciones y 4 equipos favoritos.  
• **Widgets de Recalbox**: los scripts del Modo 9; sin datos recibidos se omiten en silencio.  
El **cielo** tras fecha/tiempo sigue el amanecer/atardecer real y el tiempo.

## Marcadores en directo

![Marcadores en directo](img/widgets/es/04_sports.png)

Partidos **en directo** (marcador, minuto), **próximos** (el balón gira) y **terminados**.

## Preguntas frecuentes

**Un widget no aparece nunca**

Compruebe que no esté **desactivado**, que su **duración** no sea 0, que el **disparador** sea coherente y que estén sus requisitos (lugar, Internet, Modo 9). El botón **Vista previa** lo reproduce al instante.

**La hora es incorrecta**

Ajuste la **zona horaria** en la página **Widgets y Reloj**; la hora viene de la red (NTP), es decir del Wi-Fi.

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
