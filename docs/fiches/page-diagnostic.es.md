# 40. 🩺 La página Diagnóstico: medir el Wi-Fi y el enlace con la Recalbox

[🇬🇧 English](page-diagnostic.md) · [🇫🇷 Français](page-diagnostic.fr.md) · **🇪🇸 Español**

> La página **Diagnóstico** muestra en directo la calidad del Wi-Fi del DMD y de su enlace con la Recalbox, una medición por segundo. Las mismas cifras aparecen en el panel del DMD. Sirve para saber si unos logos o puntuaciones con retraso vienen del **Wi-Fi**, de la **Recalbox** o de la **red**, y para generar un **informe** que adjuntar a una solicitud de soporte.

▶️ **Ver el vídeo**: <https://youtu.be/5nCNKx1bQX8?t=70>

*Capturas de la versión **stable**. La dirección y el punto de acceso que se ven son valores ficticios.*

<a name="ch1"></a>

## 1 · Abrir la página y qué desencadena

Página de inicio del DMD → botón **🩺 Diagnóstico** (en el menú, con Ajustes, Pantalla, Playlist… Botón), o la acción «Diagnóstico» de un gesto del botón físico. En ESP32, una **pulsación corta del botón BOOT** también lanza el diagnóstico **en el panel**.

![Cabecera de la página](img/page-diagnostic/es/diag_haut.png)

Nada más abrir la página, el DMD pasa a **modo diagnóstico**: muestra sus mediciones en el panel y las envía a la página (indicador verde «Modo diagnóstico activo en el DMD»). El modo **se detiene** al salir de la página, cambiar de pestaña o cerrar el navegador; pulsar el botón BOOT también lo detiene. Mantenga por tanto la página **abierta y visible** durante la medición.

<a name="ch2"></a>

## 2 · El bloque Wi-Fi

![El bloque Wi-Fi](img/page-diagnostic/es/diag_wifi.png)

| Valor | Significado |
|---|---|
| **Señal** (dBm) y **Calidad** | Más cerca de 0 = mejor. ≥ −55 excelente · −55 a −67 buena · −67 a −75 media (posibles pérdidas) · −75 a −82 débil · < −82 muy débil, desconexiones probables. |
| **Red**, **Canal** | La red a la que se unió y su canal. En 2,4 GHz, los canales 1, 6 y 11 no se solapan. Un canal saturado aumenta las pérdidas: cambie el canal del router. |
| **Punto de acceso** | La dirección del punto de acceso al que se unió. |
| **IP del DMD / puerta de enlace** | Las direcciones del DMD y del router. |
| **Curva** | El historial de la señal en las últimas 20 mediciones. |
| **Reconexiones** | Número de pérdidas de Wi-Fi desde el arranque (0 = estable). **Última desconexión**: cuándo. |
| **Historial Wi-Fi** | Los eventos recientes, el más reciente arriba. Dos direcciones de punto de acceso que alternan = el DMD salta de un punto a otro (red en malla, repetidor): acérquelo al correcto. |

Motivos de desconexión que el historial puede mostrar: «balizas perdidas» o «punto de acceso no encontrado» (señal demasiado débil o interferencia de radio: altavoces, fuentes de alimentación, vecinos), «intercambio de claves caducado» (señal justa).

<a name="ch3"></a>

## 3 · El bloque Enlace con la Recalbox

![Enlace con la Recalbox](img/page-diagnostic/es/diag_liaison.png)

El DMD «consulta» a la Recalbox una vez por segundo.

| Valor | Significado |
|---|---|
| **Recalbox probada** | La dirección consultada (la de la página Wi-Fi). |
| **Pérdida** (últimas 20 pruebas) | Parte de las pruebas sin respuesta. 0 % sano · 1 a 10 % a vigilar · > 10 % enlace degradado. |
| **Latencia** mín / media / máx | Ida y vuelta DMD ↔ Recalbox. < 80 ms buena (< 20 ms excelente, típica de una Recalbox por cable) · 80 a 200 ms media · > 200 ms mala: logos y puntuaciones llegan tarde. |
| **Jitter** | Diferencia de latencia de una prueba a la siguiente. < 10 ms estable · 10 a 40 ms irregular · > 40 ms tirones probables (juego, modo nativo, Pinball). |
| **Último paquete recibido** | Debe quedar por debajo de 2 s; si aumenta, la Recalbox ya no responde. |
| **Cortes UDP** | Silencios de más de 15 s desde el arranque del DMD. 0 = estable; una cifra que sube de forma regular = Wi-Fi inestable. |

<a name="ch4"></a>

## 4 · El bloque Sistema y el informe

![Sistema](img/page-diagnostic/es/diag_systeme.png)

**Memoria libre (mínimo)**: la memoria disponible y su nivel más bajo desde el arranque; **Funciona desde**: el tiempo transcurrido desde el último arranque (un número bajo que vuelve = reinicios, vea la guía «El DMD se reinicia en bucle o solo»).

![Informe](img/page-diagnostic/es/diag_rapport.png)

**Informe**: genera un texto (mediciones, historial, curvas) que adjuntar a una solicitud de soporte. **Generar** lo crea, **Copiar** lo pone en el portapapeles, **Descargar** lo guarda como archivo. Compruebe que no contiene nada personal antes de publicarlo.

<a name="ch5"></a>

## 5 · ¿Qué concluir?

![Cómo leer estos valores](img/page-diagnostic/es/diag_lire.png)

El bloque «Cómo leer estos valores» está desplegado al final de la página. Conclusiones típicas:

- **Señal buena pero pérdidas altas**: el problema viene de la Recalbox o de la red (router, repetidor, PLC), no del Wi-Fi del DMD.
- **Señal débil con pérdidas**: acerque el DMD al router, aléjelo de metales y fuentes de alimentación, o cambie de canal.
- **Ninguna respuesta de la Recalbox**: Recalbox apagada o en reposo, IP errónea (página Wi-Fi), o scripts de Recalbox no instalados (**Modo 9** del toolkit).

<a name="ch6"></a>

## 6 · Los botones de abajo

![Botones](img/page-diagnostic/es/diag_boutons.png)

- **Detener**: detiene el modo diagnóstico (el panel recupera su visualización).
- **Volver**: vuelve a la página anterior.
- **Reanudar DMD**: devuelve el DMD a la reproducción normal.

<a name="ch7"></a>

## 7 · ¿No funciona?

### Los valores siguen vacíos
El diagnóstico no ha arrancado: recargue la página y espere unos segundos (una medición por segundo). No hay botón BOOT en Raspberry Pi: abra la página o use la acción «Diagnóstico» del botón.

### El panel se queda en las mediciones
Pulse **Detener** o **Reanudar DMD**, o una pulsación de BOOT.

### Nada responde en el lado de la Recalbox
Vea el § 5 y luego la guía «Ajustes Wi-Fi del router: qué admite el DMD, opciones a desactivar».

→ Para ir más lejos: guías «La página Wi-Fi del DMD», «Usar /diag: hacer analizar un log» y «Solicitud de soporte desde el toolkit».
