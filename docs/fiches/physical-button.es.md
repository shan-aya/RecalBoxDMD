# 22. 🔘 El botón físico — cableado, ajustes y solución de problemas

[🇬🇧 English](physical-button.md) · [🇫🇷 Français](physical-button.fr.md) · **🇪🇸 Español**

> Un simple pulsador permite controlar el DMD sin abrir la página web: GIF siguiente, pausa, reloj, brillo, pantalla de información… Es **opcional** y está **desactivado** mientras no lo marque. Sirve para el DMD con ESP32 y con Raspberry Pi.

▶️ **Ver el vídeo**: <https://youtu.be/AbojAKJiUP4>

<a name="ch1"></a>

## 1 · Lo que necesita

- Un **pulsador normalmente abierto** (el contacto solo se cierra mientras pulsa). Sirve cualquier modelo sencillo, incluido un botón de arcade.
- **Dos cables**.
- **Nada más**: ni resistencia ni alimentación. La resistencia pull-up ya está en la placa.

<a name="ch2"></a>

## 2 · Cablear el botón

![Cableado entre GPIO 21 y GND](img/bouton/es/01_cablage.png)

1. **Desenchufe la alimentación** del DMD.
2. Conecte una patilla del botón a **GPIO 21**.
3. Conecte la otra patilla a **GND** (masa). El sentido no importa.
4. Vuelva a enchufar.

**En la Raspberry Pi**, GPIO 21 es el pin físico **40** del conector, y justo al lado hay una masa, en el pin **39**. Según su placa hija, estos pines pueden estar llevados a otro sitio: siga sus marcas.

⚠️ No envíe **ninguna tensión** a GPIO 21 (ni 3,3 V ni 5 V): el botón solo une el pin con la masa.

<a name="ch3"></a>

## 3 · Abrir la página «Botón»

![La página de inicio del DMD, línea Botón](img/bouton/es/02_menu.png)

1. Desde un teléfono o un PC de la misma red, abra la **página web del DMD** (su dirección IP en el navegador).
2. Elija **🔘 Botón**.

<a name="ch4"></a>

## 4 · Activar el botón

![La casilla Activado y la elección del pin](img/bouton/es/03_activer.png)

1. Marque **Activado**. Sin esta casilla no se tiene en cuenta ninguna pulsación.
2. Deje **Pin (GPIO)** en **21** si ha seguido el cableado anterior. La lista ofrece también **0 (BOOT)**, para usar el botón ya soldado en la placa ESP32, y **2**. En la Raspberry Pi, deje **21**.
3. Haga clic en **💾 Guardar**. Si ha cambiado de pin, use **Guardar y reiniciar**.
4. Haga clic en **▶ Reanudar DMD** antes de probar el botón: durante la configuración la pantalla está en pausa y algunas acciones no responden.

<a name="ch5"></a>

## 5 · Los cuatro gestos

![Duración de cada gesto](img/bouton/es/04_gestes.png)

| Gesto | Cómo hacerlo | Acción de origen |
|---|---|---|
| **Corto** | una pulsación breve | GIF siguiente |
| **Doble** | dos pulsaciones seguidas | Secuencia de widgets ahora |
| **Largo** | mantener 1,5 s y soltar | Pausa / reanudar |
| **Muy largo** | mantener 10 s y soltar | Pantalla de información |

- La acción se ejecuta **al soltar**, no mientras mantiene pulsado.
- Si hay una doble pulsación asignada, la pulsación corta espera **0,35 s** por si llega una segunda. Ponga la doble pulsación en «Ninguna acción» para que la corta sea inmediata.
- Las dos duraciones se ajustan al final de la página: pulsación larga de **500 a 5000 ms**, muy larga de **3000 a 30000 ms**.

<a name="ch6"></a>

## 6 · Elegir las acciones

![Una lista por gesto](img/bouton/es/05_reglages.png)

![Las acciones disponibles](img/bouton/es/06_actions.png)

| Acción | Qué hace |
|---|---|
| Ninguna acción | el gesto se ignora |
| GIF siguiente | pasa al siguiente GIF de la playlist |
| Pausa / reanudar | congela la pantalla en «PAUSE»; el mismo gesto reanuda |
| Secuencia de widgets ahora | lanza sus widgets al momento, sin esperar su turno |
| Solo reloj ahora (forzado) | muestra el reloj, aunque esté desactivado |
| Brillo (ciclo 25-100 %) | 25, 50, 75, 100 % y vuelve a empezar; el ajuste **se conserva** |
| Pantalla apagada / encendida | pone la pantalla en negro sin detener nada; **no se conserva** tras un reinicio |
| Pantalla de información (IP, versión, Wi-Fi) | dirección IP y tiempo de funcionamiento; en ESP32, además la versión, la señal Wi-Fi y la memoria libre, en dos pantallas que una pulsación cierra |
| Mostrar URL de configuración | escribe en el DMD la dirección de su página web |
| Reanudar DMD | sale de la pausa o de la pantalla de configuración |
| Diagnóstico Wi-Fi / Recalbox | muestra la señal y el enlace con la Recalbox; otra pulsación lo cierra |

**Si su Recalbox controla ella misma la pantalla** (modo nativo), solo funcionan el brillo, la pantalla apagada, la pantalla de información, la URL de configuración, el diagnóstico y el mantenimiento.

<a name="ch7"></a>

## 7 · Las acciones de mantenimiento (pulsación muy larga)

![Las dos acciones adicionales](img/bouton/es/07_maintenance.png)

Solo la pulsación muy larga ofrece además:

- **Modo Wi-Fi de rescate (AP)**: el DMD crea su propia red Wi-Fi para poder reconfigurarlo cuando ya no se conecta a la suya.
- **Reiniciar**.

Como protección, un reinicio pedido con el botón **menos de 5 minutos después del encendido** no puede entrar en bucle: en ESP32, el botón se ignora en el siguiente arranque; en la Raspberry Pi, estas dos acciones se ignoran durante los primeros 5 minutos.

<a name="ch8"></a>

## 8 · El botón BOOT del ESP32

![El botón BOOT en la placa](img/bouton/es/08_boot.png)

La placa ESP32 ya lleva un botón **BOOT**. Una **pulsación corta** (menos de un segundo) lanza el **diagnóstico Wi-Fi / Recalbox**, aunque Activado no esté marcado. La Raspberry Pi no lo tiene: asigne la acción de diagnóstico a un gesto del botón GPIO 21.

<a name="ch9"></a>

## 9 · ¿No funciona?

### Ninguna pulsación hace nada

1. ¿Está marcado **Activado** y ha **guardado**?
2. ¿Ha hecho clic en **Reanudar DMD**?
3. ¿El pin elegido corresponde a su cableado?
4. El botón debe estar **suelto al menos un segundo** tras el encendido antes de tenerse en cuenta.
5. Compruebe los dos cables y que el botón sea de verdad *normalmente abierto*.

### El botón funcionaba y ha dejado de responder

Si permanece pulsado mucho más que una pulsación muy larga (botón atascado, cable tocando masa), se deja de lado. Libérelo: vuelve tras un segundo en reposo.

### El DMD reacciona solo o se reinicia sin motivo

Suele ser un pin sin botón o un cable suelto. Si no hay ningún botón conectado, **desmarque Activado**.

### La doble pulsación se interpreta como dos cortas

Pulse más rápido: la segunda pulsación debe llegar menos de 0,35 s después de la primera.
