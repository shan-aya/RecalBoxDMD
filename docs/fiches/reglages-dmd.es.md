# 28. ⚙ La página Ajustes del DMD: todo lo que contiene

[🇬🇧 English](reglages-dmd.md) · [🇫🇷 Français](reglages-dmd.fr.md) · **🇪🇸 Español**

> La página **Ajustes** reúne lo que concierne al propio DMD: su **versión** y su **canal** de firmware, sus **colores**, su **brillo** (con un programador horario), su **arranque** y sus **modos especiales** (Pinball, alertas de RetroAchievements, modo Recalbox nativo). Esta guía recorre la página de arriba abajo, sin dejar nada de lado.

<a name="ch1"></a>

## 1 · Abrir la página

En un navegador, escriba la **dirección IP del DMD** (se muestra al arrancar el DMD, salvo si el «arranque silencioso» está marcado, y en la lista de su router). Pulse la pestaña **⚙ Ajustes**.

![La página Ajustes completa](img/reglages-dmd/es/reglages_page.png)

La página se abre con la misma interfaz que todas las demás páginas de configuración (vea la sección 2), y después sus cuatro bloques: **Canal del firmware**, **Pantalla**, **Arranque y modos**, **Modo Recalbox nativo**. Los botones de abajo se explican en la sección 8.

<a name="ch2"></a>

## 2 · Lo que es común a todas las páginas

### La barra superior

- **Ayuda** (enlace arriba a la derecha): abre una ventana de bienvenida que resume la interfaz. Ciérrela con la cruz **×**.

  ![La ventana de ayuda](img/reglages-dmd/es/aide_modale.png)

  Recuerda que el DMD funciona sin configurar nada (widgets y reloj aleatorio por defecto), que la página es accesible en cualquier momento escribiendo la IP del DMD, y qué hace cada página: **Medios** (añadir GIF), **Widgets** (reloj, fecha, tiempo…), **Ajustes**, **Pantalla** (hi-score, info), **Playlist**, **Wi-Fi** (IP de la Recalbox, hasta 4, y red).

- **FR / EN / ES**: el idioma de la interfaz. La elección se recuerda.

### Los avisos naranja

Pueden aparecer tres avisos en la parte superior de las páginas.

- **«Último toolkit de PC publicado: build …»**: el DMD le indica la última versión publicada de la **herramienta de PC** (el toolkit). Es informativo: actualícelo solo si el suyo es más antiguo. Botones **Notas de la versión** y **Descargar el toolkit**. La cruz **✕** lo oculta.
- **«Actualización de los scripts de Recalbox disponible: lote N (lote M instalado · Recalbox …)»**: los **scripts** que funcionan en su Recalbox son más antiguos que los entregados con la última versión. Procedimiento: descargar el toolkit, lanzar el **Modo 9** y **reiniciar la Recalbox** (vea la guía «Instalar los scripts de Recalbox (Modo 9)»). Una pequeña insignia **«⬆ Actualización»** aparece también junto a la pestaña **Ajustes** para enviarle allí.
- En la propia página Ajustes, el mismo aviso aparece bajo la versión del firmware: «**Scripts de Recalbox por actualizar**: lance la aplicación RecalBoxDMD_toolkit en el PC y haga un Modo 9, luego reinicie la Recalbox.» con los enlaces **Descargar RecalBoxDMD_toolkit** y **Notas de la versión**.

<a name="ch3"></a>

## 3 · La versión del firmware y las actualizaciones

Bajo el título, la línea **«Firmware v4.19»** indica la versión instalada.

Cuando hay una versión más reciente disponible **en su canal**, aparece un bloque:

- **«⬆ Nueva versión disponible: vX»**
- **Actualizar ahora (Wi-Fi)**: el DMD descarga e instala él mismo la nueva versión. **Unos 2 minutos.** Mientras tanto, la **pantalla del DMD está apagada** y la página muestra «PANTALLA DEL DMD APAGADA – NO DESENCHUFAR». **No corte nunca la alimentación.** Al final, la página anuncia «Actualizado a vX» y se recarga.
- **o por USB (Web Installer)**: el otro método, desde el PC, si falla la actualización por Wi-Fi.

Si la actualización falla, la página muestra «Fallo de la actualización» y **el DMD conserva su firmware anterior**: no hay nada que reparar. Si el DMD ya no responde **tras 6 minutos**, la página le pide que compruebe la alimentación y el Wi-Fi antes de reintentar. Si el DMD ya está al día: «El DMD ya está al día.»

<a name="ch4"></a>

## 4 · 🔄 El bloque «Canal del firmware»

![El bloque Canal del firmware](img/reglages-dmd/es/reglages_bloc_canal.png)

El DMD existe en dos **canales**:

- **STABLE**: la versión probada, para el uso diario.
- **ALPHA**: la versión de prueba, que contiene las novedades **antes** que nadie, con más riesgos.

**Canal actual** muestra el canal y la versión, por ejemplo «STABLE (v4.19)». El botón de la derecha propone **pasar al otro canal** («Pasar al canal ALPHA…» desde stable, «Pasar al canal STABLE…» desde alpha).

Al pulsar, una **ventana de confirmación** le avisa: el DMD va a descargar e instalar el firmware del canal elegido y luego reiniciar (**aproximadamente 1 minuto**), y **la versión del canal elegido puede ser más antigua que la instalada**. Ejemplo real: de la alpha 4.20 a la stable 4.19. Si confirma, el DMD se apaga un momento y reinicia en el otro canal.

> Sus ajustes (Wi-Fi, brillo, casillas marcadas) se **conservaron** al pasar de alpha a stable, comprobado en un DMD real. Algunas funciones solo existen en alpha (por ejemplo el bloque «GIF del juego» de la página Pantalla): al volver a stable, desaparecen de la página.

<a name="ch5"></a>

## 5 · 💡 El bloque «Pantalla»

![El bloque Pantalla de la página Ajustes](img/reglages-dmd/es/reglages_bloc_affichage.png)

### Orden de colores

Si los colores están **invertidos** (el rojo se muestra azul o verde, por ejemplo), cambie el orden de colores de la matriz LED.

1. Abra la lista **Orden de colores**: **RGB, RBG, GRB, GBR, BRG, BGR**.
2. Elija un orden: el DMD muestra enseguida las letras **R, G, B en grande durante 30 segundos**. **Cada letra debe tener su color**: R rojo, G verde, B azul. El DMD **no reinicia** en esta fase.
3. Si los colores son correctos, pulse **Aplicar y reiniciar**. Se pide confirmación, el DMD reinicia con el nuevo orden y la página se recarga.

Si las letras son incorrectas, pruebe otro orden. No se guarda nada hasta que pulse **Aplicar y reiniciar**.

### Brillo (%)

El deslizador va de **0 a 100**. **El efecto se ve enseguida en el DMD** («💡 Vista previa aplicada en directo en la pantalla del DMD»): mueva el deslizador y mire la pantalla. Pulse **💾 Guardar** abajo para conservar el valor.

> Consejo: empiece entre 35 y 50 %. Es legible y la alimentación se esfuerza menos. Un DMD alimentado por el puerto USB de un PC soporta mal el 100 % (bloqueos, página web muda).

### Programador de brillo

La casilla **Programador de brillo** activa el programa horario. El botón **Configurar** abre la página del programador.

![El programador de brillo, con tres franjas](img/reglages-dmd/es/luminosite_plages.png)

En esta página:

- **+ Añadir franja** crea una línea: una **hora** (campo hh:mm con reloj) y un **deslizador de 0 a 100 %**. El porcentaje se muestra a la derecha; a 0 % muestra **«apagado»** (la pantalla está apagada).
- La cruz **✕** borra una franja.
- **Cada franja se aplica desde su hora hasta la siguiente.** La **última dura hasta la primera del día siguiente.**
- **24 franjas como máximo**. Dos franjas no pueden tener la **misma hora** (un mensaje le avisa).
- La hora es la de la **zona horaria configurada en Reloj** (página Widgets y reloj).
- Un **ajuste manual** del brillo (deslizador de la página Ajustes, botón físico, scripts) **sigue vigente hasta la siguiente franja**.
- Sin ninguna franja: «el brillo sigue siendo el de la página Ajustes».
- **💾 Guardar** conserva las franjas. **← Ajustes** vuelve a la página anterior. **▶ Reanudar DMD** reanuda la visualización normal.

Ejemplo de la captura: **09:00 → 60 %**, **20:00 → 30 %**, **23:30 → apagado**.

> El programador solo funciona si la casilla **Programador de brillo** está **marcada en la página Ajustes** (y guardada). El mensaje de la página del programador habla de marcar «Activar»: es esta casilla.

Para cambiar el brillo **sin la página web** (botón físico, scripts desde la Recalbox), vea la guía «Brillo, programación y orden de colores».

<a name="ch6"></a>

## 6 · 🚀 El bloque «Arranque y modos»

![El bloque Arranque y modos](img/reglages-dmd/es/reglages_bloc_demarrage.png)

Cada fila tiene un botón **?**: pase el ratón por encima (o tóquelo en el móvil) para leer la burbuja de ayuda.

### Arranque silencioso

![Burbuja de ayuda Arranque silencioso](img/reglages-dmd/es/reglages_aide_silent_boot.png)

- **Marcado**: al arrancar, el DMD muestra **solo el título/logo**, sin detalles técnicos.
- **Desmarcado (por defecto)**: muestra también la **dirección IP detectada**, la sincronización de la hora, etc. Es **útil para diagnosticar un problema de conexión** al arrancar.

Si le cuesta encontrar la dirección del DMD, desmárquelo: es la dirección que hay que escribir en el navegador.

### Modo Pinball (VPX)

![Burbuja de ayuda Modo Pinball](img/reglages-dmd/es/reglages_aide_vpinball.png)

- **Marcado**: el DMD muestra **en directo la pantalla DMD de las mesas de Visual Pinball (VPX)** lanzadas desde la Recalbox, como un ZeDMD-WiFi.
- En la Recalbox hay que declarar el DMD: **plugin DMDUtil, `ZeDMDWiFiAddr` = dirección IP de este DMD**.
- **Ningún reinicio del DMD al lanzar una mesa**: la imagen de la mesa se muestra directamente. Al terminar la partida (o unos **5 segundos** después de que se detenga la imagen), el DMD **reanuda solo** su funcionamiento normal. Durante la mesa, la playlist y las pantallas de Recalbox quedan suspendidas.
- **Desmarcado**: ningún cambio de comportamiento.
- **Efecto en el próximo reinicio del DMD**: use **Guardar y reiniciar**.

⚠️ **Atención, lea esto**: marcar esta opción **autoriza a un script de la Recalbox a modificar automáticamente el archivo de configuración de Visual Pinball** (`VPinballX-configgen.ini`: plugins DMDUtil/ZeDMD WiFi y AlphaDMD), al arrancar la Recalbox y después de cada partida. **Desmarcada, el script está inactivo y no se toca ningún archivo de la Recalbox.** Vea la guía «Modo Pinball: el DMD de las mesas de Visual Pinball».

### Alertas de RetroAchievements de ES (experimental)

![Burbuja de ayuda Alertas de RetroAchievements de ES](img/reglages-dmd/es/reglages_aide_ra_window.png)

Muestra en el DMD **la alerta de logro dibujada por la propia EmulationStation**, en lugar de la simple línea de texto del DMD.

1. En la Recalbox, ajuste **`dmd.zedmd.wifi` = dirección IP de este DMD**.
2. **Reinicie el DMD y luego la Recalbox.**

Bajo la casilla, un **indicador de estado** le informa:

- **«✅ ES conectado»**: EmulationStation es visto por el DMD, se muestra la alerta gráfica.
- **«⚠️ ES no visto: logros en texto (¿ZeDMD WiFi?)»**: EmulationStation **aún no se ha conectado**. Mientras tanto, el logro se muestra **en texto**. Compruebe el ajuste `dmd.zedmd.wifi`.

Durante Pinball, la alerta solo aparece en una partida de **VPinball**. La función es **experimental**.

<a name="ch7"></a>

## 7 · 🖥 El bloque «Modo Recalbox nativo»

![El bloque Modo Recalbox nativo](img/reglages-dmd/es/reglages_bloc_natif.png)

![Burbuja de ayuda Modo Recalbox nativo](img/reglages-dmd/es/reglages_aide_native.png)

- **Marcado**: el DMD **ya no ejecuta ninguna** de sus funciones (playlist, hi-scores, info, RetroAchievements, reloj, scripts) y se convierte en una **simple pantalla controlada por la propia Recalbox** (EmulationStation y libdmdutil, protocolo ZeDMD-WiFi). **Solo la página web, el Wi-Fi y la actualización siguen activos.**
- Al marcar la casilla, una **ventana de confirmación** le recuerda todo lo que se desactiva y que hace falta reiniciar. Puede rechazar.
- **Hace falta un reinicio** para aplicarlo (botón **Guardar y reiniciar**).
- **Para volver al modo normal**: desmarque la casilla, guarde y reinicie.

Vea la guía «¿Scripts o modo Recalbox nativo: cuál elegir?» para saber cuándo usarlo.

<a name="ch8"></a>

## 8 · Los botones de abajo

- **💾 Guardar**: guarda los ajustes de la página (brillo, programador, arranque silencioso, Pinball, RetroAchievements, modo nativo). Aparece un mensaje **«Guardado»**. Algunos ajustes se aplican **enseguida**, otros **en el próximo reinicio** (Pinball, modo nativo).
- **🔄 Guardar y reiniciar**: guarda y luego reinicia el DMD. Úselo para **Pinball** y para el **modo Recalbox nativo**.
- **▶ Reanudar DMD**: tras guardar, la página **copia su mensaje en la pantalla del DMD** y lo pone en modo «pausa / configuración». Este botón le hace **reanudar su visualización normal**.

El **orden de colores** y el **cambio de canal** tienen su propio botón: no pasan por **Guardar**.

<a name="ch9"></a>

## 9 · Un bloque reservado a la Raspberry Pi

En la versión **Raspberry Pi** del DMD puede aparecer un bloque adicional: **«Nombres de archivo: acentos y espacios»**. Indica que la **partición de medios** está en modo ASCII: los logos cuyo nombre contiene un acento o un espacio duro (algunas mesas de Pinball, por ejemplo) no se muestran. El botón **OK** pasa la partición a **UTF-8**: la pantalla se apaga unos diez segundos, el archivo `/etc/fstab` se **respalda**, **no se modifica ni se borra ningún archivo**. Si falla, se conserva el montaje original. Solo aparece en la versión Raspberry Pi.

<a name="ch10"></a>

## 10 · ¿No funciona?

### Los colores son incorrectos

Vea la sección 5, «Orden de colores». Elija el orden en el que R es rojo, G verde, B azul y luego **Aplicar y reiniciar**.

### La pantalla se bloquea o la página web no responde

Un DMD alimentado por un puerto USB de PC con el brillo al **100 %** sufre: baje el brillo a 35–50 %, o use una fuente de 5 V más potente.

### El brillo cambia solo

El **programador** está marcado: abra **Configurar** y compruebe las franjas.

### Ya no encuentro la dirección del DMD

Desmarque el **arranque silencioso** (sección 6) y reinicie: la dirección se muestra al arrancar. Vea también la guía «Conectar el DMD al Wi-Fi y encontrar su dirección».

### El DMD se quedó en un mensaje tras guardar

Es el modo «pausa / configuración»: pulse **▶ Reanudar DMD**.

### Falla la actualización por Wi-Fi

El DMD conserva su firmware anterior. Reintente comprobando el Wi-Fi, o use el USB (**Web Installer**).

### Tras un cambio de canal, ha desaparecido una función

Solo existe en el otro canal (es el caso de las funciones «alpha»). Vuelva al canal que la contiene, o espere a que llegue a stable.

<a name="ch11"></a>

## 11 · Para ir más lejos

- Orden de colores, programación, botón físico: guía «Brillo, programación y orden de colores».
- Elegir entre stable y alpha: guía «Canal estable o alfa: ¿cuál usar?».
- Funciones del modo nativo: guía «¿Scripts o modo Recalbox nativo: cuál elegir?».
- Planificar los **widgets** por franjas horarias: guía «Los widgets del DMD: reloj, tiempo, marcadores, citas…».
