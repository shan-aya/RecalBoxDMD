# 20. 🧩 Widgets: reloj, fecha, tiempo, marcadores y más

[🇬🇧 English](widgets.md) · [🇫🇷 Français](widgets.fr.md) · **🇪🇸 Español**

> Entre dos GIF, el DMD puede mostrar **widgets**: reloj, fecha, efemérides, cuenta atrás, tiempo, marcadores en directo, ambiente, citas e información de su Recalbox. Todo se ajusta en la página web **Widgets y Reloj**. Cada widget tiene un botón **Vista previa** para reproducirlo enseguida en el DMD. Esta guía recorre la página bloque por bloque y luego detalla las páginas que dependen de ella (Lugar, Eventos, Equipos, Programación).

▶️ **Ver el vídeo**: <https://youtu.be/8vuWvD0OsEU?t=39>

*Las capturas muestran el firmware **estable**. Ningún ajuste de esta página es exclusivo de la alfa. El título de la página sigue apareciendo en francés (« Widgets & Horloge ») en inglés y en español: es una etiqueta del firmware, no un error de las capturas.*

## 1 · El principio: un ciclo

![Fondo y disparador del ciclo](img/widgets/es/widgets_bloc_fond.png)

El DMD reproduce sus GIF como de costumbre. En cada **activación del ciclo**, reproduce una secuencia de widgets y luego vuelve a los GIF. El texto de la parte superior de la página resume la regla:

1. un **espacio principal**: **un solo** widget, elegido entre los marcados « **En lugar de** »;
2. luego los widgets marcados « **Además de** », uno detrás de otro.

**El reloj es un widget como los demás**: por defecto está en « En lugar de » con 60 segundos, así que es él quien ocupa el espacio principal.

Un juego en marcha, una puntuación o una alerta de la Recalbox recuperan siempre la pantalla: los widgets nunca pasan por delante.

## 2 · Bloque « Fondo » y disparador

| Ajuste | Lo que hace |
|---|---|
| **Fondo** | **Lista de GIFs**: el DMD reproduce sus GIF e intercala los widgets. **Solo widgets (sin lista)**: ya no se reproduce ningún GIF, los widgets se encadenan sin parar (el disparador se ignora). La lista en curso se recuerda y se reactiva al volver a « Lista de GIFs ». Los juegos, puntuaciones y alertas de la Recalbox siguen siendo prioritarios. |
| **Disparador del ciclo** | **Número de GIFs**: un ciclo de widgets tras N GIF. **Tiempo transcurrido**: un ciclo cada N minutos. |
| **Cada (GIFs)** | La N de la línea anterior, de 1 a 999 (10 por defecto). |

## 3 · Los widgets, fila por fila

Todas las filas siguen el mismo esquema: un **modo**, una **duración**, un botón **Vista previa** y, a veces, un botón que lleva a una página de ajustes.

- **Modo**: *Desactivado* (nunca se reproduce), *En lugar de* (candidato al espacio principal), *Además de* (se reproduce en cada ciclo, después del principal).
- **Duración**: en segundos, de 1 a 120 (para las citas: número de citas, de 1 a 10).
- **Vista previa**: reproduce el widget enseguida, con los ajustes mostrados (aunque no estén guardados). Ignora la programación horaria (§ 6).

### Reloj, fecha, efemérides, cuenta atrás, tiempo

![Reloj, fecha, efemérides, cuenta atrás, tiempo](img/widgets/es/widgets_bloc_liste1.png)

*En esta captura el reloj está en « En lugar de » con 60 s y los demás widgets en « Además de »: es solo un ejemplo.*

| Widget | Lo que muestra | Lo que necesita |
|---|---|---|
| **Reloj** | La hora, con 9 temas de inspiración arcade. Botón **Ajustes del reloj** (§ 4). | La hora de la red (Wi-Fi) |
| **Fecha** | Día, mes, número de semana, festivos franceses. El cielo de detrás sigue el amanecer y el atardecer reales y el tiempo. | Hora de la red; posición para el cielo |
| **Efemérides** | Amanecer y atardecer, duración del día, fase de la luna. Botón **Lugar**. | Su posición |
| **Cuenta atrás** | Días que faltan para el evento más próximo. Botón **Eventos**. | Al menos un evento |
| **Tiempo** | Temperatura, mín/máx, cielo (fuente Open-Meteo). Botón **Lugar**. | Internet + posición |

La duración de origen de cada widget es un buen punto de partida; **Restablecer duraciones** (§ 5) la restaura.

![DMD: la fecha](img/widgets/es/dmd_date.png)
![DMD: las efemérides](img/widgets/es/dmd_ephemeride.png)
![DMD: la cuenta atrás](img/widgets/es/dmd_compte.png)
![DMD: el tiempo](img/widgets/es/dmd_meteo.png)

### Marcadores en directo y ambiente

![Marcadores en directo y ambiente](img/widgets/es/widgets_bloc_liste2.png)

- **Marcadores en directo**: resultados de los partidos de sus equipos favoritos o de su selección nacional, en juego, terminados o próximos. Botón **Equipos** (§ 4). Hace falta Internet.
- **Ambiente**: animación decorativa. A la derecha del botón Vista previa, un menú elige el **estilo**: *Aleatorio*, *Plasma*, *Lluvia*, *Estrellas*, *Vida* (juego de la vida), *Líquido*, *Arena*, *Arena 2 (estratos)*, *Lava lamp*. La vista previa usa el estilo mostrado. La casilla **Objeto flotante** afecta al estilo Líquido: un objeto flota en la superficie.

![Los 8 ambientes](img/widgets/es/dmd_ambiances.png)

### Citas y widgets Recalbox

![Citas y widgets Recalbox](img/widgets/es/widgets_bloc_liste3.png)

- **Citas**: una cita o adivinanza por pasada, con desplazamiento vertical, sacada de un tema (archivo de texto). La « duración » aquí es un **número de citas** (1 por defecto). El botón **Citas** abre la página de gestión; el pequeño menú « Todos los temas » lista los temas que se pueden marcar para el sorteo. Detalles en la guía « Citas ».
- **Recalbox: desafío**: días restantes, clasificación (top 3 y movimientos), su puesto y sus GG. Datos enviados por la Recalbox.
- **Recalbox: recompensas**: recompensas por ganar en el desafío en curso (icono, nombre, condición).
- **Recalbox: salud**: luces de temperatura, alimentación, reloj, red, disco y memoria, y cifras clave de la Recalbox.

Los tres widgets Recalbox necesitan los **scripts del Modo 9** instalados en la Recalbox. Si no reciben datos, se saltan en silencio.

![DMD: el desafío](img/widgets/es/dmd_challenge.png)
![DMD: las recompensas](img/widgets/es/dmd_recompenses.png)
![DMD: la salud de la Recalbox](img/widgets/es/dmd_sante.png)
![DMD: una cita](img/citations/es/dmd_citation.png)
![DMD: un quiz](img/citations/es/dmd_quiz.png)
![DMD: los marcadores](img/widgets/es/dmd_scores.png)

## 4 · Las páginas que dependen de ella

### Ajustes del reloj

Botón **Ajustes del reloj** → página **Reloj**. Consulte la guía « Relojes »: zona horaria, tema, estilo Neon, temas del sorteo, colores.

### Lugar

![La página Lugar](img/widgets/es/page_place.png)

*El lugar mostrado (París) es un ejemplo.* Se abre con los botones **Lugar** de las efemérides y del tiempo. Allí se ajusta:

- **Buscar**: escriba una ciudad o un código postal. La búsqueda la hace **su navegador** (Internet); el DMD no la necesita para este paso. Elija el resultado.
- **Nombre mostrado**, **Latitud**, **Longitud**: modificables a mano. El DMD solo guarda estos tres valores.
- **Zona horaria**: la misma que en la página Reloj.

### Eventos

![La página Eventos](img/widgets/es/page_events.png)

Alimenta la **cuenta atrás**: hasta **10 eventos**.

- Un menú de fechas predefinidas (festivos FR/EN/ES) + **Añadir** crea la fila con un clic.
- Cada evento tiene un **nombre** (a partir de 14 caracteres se desplaza), una **fecha**, **Activo** y **Cada año**.
- El DMD muestra el evento activo más próximo: « 12 DIAS », « MANANA » u « HOY ».

### Equipos (marcadores en directo)

![La página Equipos](img/widgets/es/page_sports.png)

- Hasta **3 competiciones** entre una lista de 16.
- Hasta **4 equipos favoritos**, indicados por su código de 2 a 5 letras.
- Opción **Mostrar también los próximos partidos**.
- Durante un partido, los datos de ESPN se actualizan cada minuto.
- Botones **Guardar**, **Vista previa**, **Volver** y **Reanudar DMD**.

## 5 · Programación, orden y resumen

![Programación y restablecimiento](img/widgets/es/widgets_bloc_planif.png)

- **Programación de widgets**: página que limita cada widget a ciertos días y horas (véase § 6).
- **Restablecer duraciones**: recupera las duraciones de origen. No se conserva nada hasta que haga clic en **Guardar**.

![Espacio principal y elementos « además de »](img/widgets/es/widgets_bloc_creneau.png)

- **Espacio principal**: *Aleatorio* (uno de los widgets « En lugar de » al azar) o *En orden (rotación)* (cada uno por turno).
- **Elementos « además de »**: *Todos, en orden*, o *Aleatorio* con un número (1 a 10) de elementos sorteados en cada ciclo entre los marcados « Además de ».

![Resumen del ciclo](img/widgets/es/widgets_bloc_cycle.png)

El bloque **Ciclo** se actualiza en directo: « cada 10 GIFs », el espacio principal y luego « Fecha + Efemérides + … ». Relea esto antes de guardar: es exactamente lo que hará el DMD.

Botones de abajo: **Guardar** (conserva los ajustes) y **Reanudar DMD** (véase más abajo).

> **Reanudar DMD**: cuando la página muestra un mensaje en el DMD o reproduce una vista previa, el DMD está en modo « configuración ». Este botón lo devuelve a la reproducción normal.

## 6 · Programación: cuándo mostrar cada widget

![La página Programación](img/widgets/es/planif_page.png)

![Limitar un widget a franjas horarias](img/widgets/es/planif_limiter.png)

*Ejemplo: el reloj solo se muestra de 8:00 a 12:00 de lunes a viernes, y de 18:00 a 22:00 el fin de semana.*

Cada widget tiene una casilla **Limitar**. Marcada, abre hasta **3 franjas horarias**, cada una con los días de la semana (Lu a Do).

- Una franja puede **pasar la medianoche** (p. ej. 22:00 → 02:00).
- Inicio = fin: la franja cubre **todo el día**.
- Fuera de todas sus franjas, el widget se salta. Si **todos** los widgets están fuera de franja, los GIF continúan solos.
- Un widget desactivado va seguido de « (desactivado) » en la lista.
- El botón **Vista previa** y el botón físico del DMD **ignoran** las franjas.
- Las horas siguen la zona horaria de la página Reloj.

## 7 · ¿No funciona?

### Un widget no aparece nunca

Compruebe por orden: su **modo** no es Desactivado; su **duración** es válida; no está **limitado** por la programación; sus requisitos están (lugar, Internet, scripts del Modo 9). Si el espacio principal se sortea al azar, un widget « En lugar de » puede tardar varios ciclos en salir. **Vista previa** lo reproduce enseguida.

### La hora es incorrecta

Ajuste la **zona horaria** en la página Reloj (o Lugar): la hora viene de la red.

### No cambia nada en el DMD tras un ajuste

Haga clic en **Guardar**. Una vista previa o un mensaje en pantalla pone el DMD en modo de configuración: **Reanudar DMD** para volver a la reproducción normal.

### El tiempo o los marcadores siguen vacíos

Necesitan Internet desde el DMD. Compruebe el Wi-Fi (guía Wi-Fi) y luego **Vista previa**.

→ Para ir más lejos: las guías « Relojes », « Citas », « Brillo » (programador de brillo) y « Scripts Recalbox » (Modo 9).
