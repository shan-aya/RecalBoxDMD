# 19. 🕰️ Los relojes: 9 temas de inspiración arcade

[🇬🇧 English](horloges.md) · [🇫🇷 Français](horloges.fr.md) · **🇪🇸 Español**

> El reloj es un **widget** del DMD, con **9 temas**: Tetris, Pac-Man, Space Invaders, Pong, Neon, Plasma, Vida, Estrellas y Lluvia. Se ajusta en dos páginas: **Reloj** (zona horaria, tema, sorteo) y **Colores del reloj** (colores de cada tema). Las dos muestran el resultado **en directo en el DMD** mientras lo modifica.

▶️ **Ver el vídeo**: <https://youtu.be/8vuWvD0OsEU?t=18>

*Las capturas son de la versión **estable**. Las imágenes « DMD » son grabaciones del simulador del firmware: en la pantalla real el aspecto es el mismo.*

## 1 · Dónde está el reloj

Página web del DMD → **Widgets y Reloj** → fila **Reloj** → botón **Ajustes del reloj**. En esa fila también decide *cuándo* aparece: modo (« En lugar de » por defecto) y duración (60 s por defecto). Todo eso se explica en la guía « Widgets ».

## 2 · Los 9 temas

![Los temas del reloj](img/horloges/es/dmd_horloges.png)

| Tema | Lo que se ve |
|---|---|
| **Tetris** | Una partida de Tetris se juega en un marco mientras la hora se muestra al lado. |
| **Pac-Man** | Pac-Man se come bolitas por un pasillo, pasan los fantasmas; la hora se muestra en grande. |
| **Space Invaders** | Los invasores bajan, un cañón dispara; las cifras están entre los refugios. |
| **Pong** | Dos palas se devuelven la pelota alrededor de las cifras. |
| **Neon** | Cifras luminosas, 4 **estilos**: Neon, Matrix, Fire, Rainbow (§ 3). |
| **Plasma** | Fondo de plasma de colores animado, cifras blancas. |
| **Vida** | Un fondo de « juego de la vida » que evoluciona alrededor de las cifras. |
| **Estrellas** | Cielo estrellado, cifras amarillas. |
| **Lluvia** | Lluvia digital verde (tipo Matrix) que cae a lo largo de las cifras. |

## 3 · La página Reloj

![La página Reloj](img/horloges/es/page_clock.png)

| Ajuste | Función |
|---|---|
| **Zona horaria** | Hora del reloj **y de la fecha**. Lista de 18 zonas (Francia / España / Alemania / Italia por defecto…). También se ajusta en la página **Lugar**: es el mismo ajuste. |
| **Tema** | **Aleatorio** (un tema sorteado entre los marcados más abajo) o un tema fijo. La vista previa se muestra en directo en el DMD mientras la página esté abierta. |
| **Estilo Neon** | Solo para el tema Neon: Neon, Matrix, Fire o Rainbow. |
| **Temas del sorteo** | 9 casillas: los temas que el sorteo *Aleatorio* puede elegir. Hace falta **al menos uno**. |

Botones de abajo:

- **Guardar**: conserva el tema, el estilo, la zona horaria y el sorteo.
- **Volver a los widgets**: vuelve a la página Widgets y Reloj.
- **Colores**: abre la página de colores (§ 4).
- **Reiniciar**: reinicia el DMD (útil si la pantalla se queda congelada).
- **Reanudar DMD**: sale del modo de configuración y retoma la reproducción normal.

## 4 · Los colores del reloj

![La página Colores del reloj](img/horloges/es/page_clockcolors.png)

Para cada tema que lo permite, dos colores:

- **Animación**: el color del fondo animado (plasma, vida, estrellas, lluvia).
- **Dígitos**: el color de las cifras.
- **Neon** solo tiene cifras; los dos puntos toman automáticamente el color **complementario**.

Cada color tiene una casilla **Auto**: marcada, el DMD conserva los **colores de origen** del tema. Desmárquela para elegir un color con el selector. Mientras cambia los colores, el DMD muestra el tema **en directo**; **Vista previa** fuerza la visualización del tema de la fila. **Guardar** conserva los colores, **Volver al reloj** vuelve a la página Reloj.

Los temas Tetris, Pac-Man, Space Invaders y Pong conservan sus colores de juego originales: no tienen ajuste de color.

## 5 · ¿No funciona?

### La hora es incorrecta
Corrija la **zona horaria**. La hora viene de la red: sin Wi-Fi puede no estar al día.

### Un tema no aparece nunca en modo Aleatorio
Está desmarcado en **Temas del sorteo**.

### Mis colores no se conservan
Hay que hacer clic en **Guardar** (página Colores) y luego volver al reloj. Una casilla **Auto** marcada ignora el color elegido.

### El reloj no aparece con suficiente frecuencia
Consulte la guía « Widgets »: modo, duración, disparador del ciclo y programación horaria.

→ Para ir más lejos: la guía « Widgets ».
