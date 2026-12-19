# 5. 🧭 Instalación guiada — del montaje al primer arranque

[🇬🇧 English](guided-install.md) · [🇫🇷 Français](guided-install.fr.md) · **🇪🇸 Español**

> La guía detallada, pantalla por pantalla, para preparar su DMD RecalboxDMD con ESP32 o Raspberry Pi, con o sin Recalbox: montaje, programación, todas las preguntas del toolkit, primer arranque y solución de problemas. Cada capítulo indica a quién va dirigido.

▶️ **Ver el vídeo**: <https://youtu.be/HnV_DSDsx5g>

<a name="ch0"></a>

## 0 · Elegir su recorrido

![0 · Elegir su recorrido](img/installation-guidee/es/00_1.png)

**Capítulo 0 · Su recorrido** (Todos)  
Esta guía le lleva hasta un DMD que se enciende y muestra algo. Busque su caso y lea solo estos capítulos:  
• **ESP32 con Recalbox**: 1, 2, 3, 5, 6, 7, 8, 9, 11, 12, 13, 15, 16  
• **ESP32 sin Recalbox**: 1, 2, 3, 5, 7, 9, 11, 12, 13, 16  
• **Raspberry Pi con Recalbox**: 1, 4, 5, 6, 8, 10, 11, 12, 14, 15, 16  
• **Raspberry Pi sin Recalbox**: 1, 4, 5, 10, 11, 12, 14, 16  
**¿ESP32 o Raspberry Pi?** Las funciones son las mismas. El ESP32 cuesta menos y se monta sin soldar con la placa DMDos; la Pi controla los paneles mediante una placa HUB75.  
Conviene saberlo: la instalación en el PC dura unos diez minutos (más con muchos juegos) y se puede pausar.

<a name="ch1"></a>

## 1.1 · Lo que necesita en el PC

![1.1 · Lo que necesita en el PC](img/installation-guidee/es/01_1.png)

**Capítulo 1 · Antes de empezar** (Todos)  
• Un **PC con Windows**.  
• Un **lector de tarjetas**.  
• Una **tarjeta microSD de marca**: **8 GB o más** para el DMD ESP32, **16 GB o más** para una Raspberry Pi. Una tarjeta sin marca es la primera causa de síntomas raros (ajustes perdidos, imagen congelada, vuelta a la pantalla Wi-Fi).  
• Para el DMD ESP32: un cable USB de **datos** para programarlo.  
La tarjeta se prepara por completo en el PC, sin el DMD.

## 1.2 · Si tiene una Recalbox

![1.2 · Si tiene una Recalbox](img/installation-guidee/es/01_2.png)

Antes de abrir el toolkit, compruebe tres cosas:  
**1.** La Recalbox funciona y sus juegos tienen el **scrape** hecho, con sus **logos** (si no, vea la ficha « Scrapear sus juegos »).  
**2.** Está **encendida**.  
**3.** Está en la **misma red** que el PC.  
Un juego sin logo recibe una tarjeta sencilla con su nombre.

## 1.3 · Descargar el toolkit

![1.3 · Descargar el toolkit](img/installation-guidee/es/01_3.png)

**1.** Abra la página de versiones: https://github.com/shan-aya/RecalBoxDMD/releases/latest  
**2.** Elija la última versión **estable**, no una versión previa ALPHA.  
**3.** Escoja el **instalador de Windows** (`…_Setup.exe`, recomendado) o la versión **portable** (un solo archivo, sin instalación).  
**4.** Abra « RecalBoxDMD Toolkit ».

<a name="ch2"></a>

## 2.1 · El material del DMD ESP32

![2.1 · El material del DMD ESP32](img/installation-guidee/es/02_1.png)

**Capítulo 2 · Montar el DMD ESP32** (DMD ESP32)  
*Solo DMD ESP32. Ya montado, o Raspberry Pi: pase al capítulo 3 o 4.*  
• **2 paneles LED HUB75 de 64×32**, del tamaño que convenga a su mueble  
• **1 placa DMDos Board V3** (lector de tarjetas microSD integrado)  
• **1 ESP32**  
• **1 fuente de 5 V, 4 A o más**  
• **1 destornillador** y **tornillos M3** (a menudo no incluidos)  
Sin soldaduras. El montaje lleva unos cinco minutos.

## 2.2 · Paso 1: unir los paneles

![2.2 · Paso 1: unir los paneles](img/installation-guidee/es/02_2.png)

Ponga los dos paneles **boca abajo**, uno junto al otro, sobre una superficie que no los raye. Únalos con las **piezas de unión** que vienen con la placa DMDos, sin forzar los tornillos.  
Mire el dorso: las inscripciones y los componentes deben quedar orientados **igual** en los dos paneles.

## 2.3 · Paso 2: conectar los paneles

![2.3 · Paso 2: conectar los paneles](img/installation-guidee/es/02_3.png)

Conecte el **cable plano** desde la **salida** del primer panel a la **entrada** del segundo.  
Introduzca cada conector hasta el fondo: un cable mal enchufado deja media pantalla negra o con ruido.

## 2.4 · Paso 3: colocar la placa DMDos

![2.4 · Paso 3: colocar la placa DMDos](img/installation-guidee/es/02_4.png)

La placa va en el conector de **entrada** del primer panel.  
⚠️ Los dos conectores se parecen, pero la placa **solo funciona en la entrada**. Si al final no se ve nada, es lo primero que hay que revisar.

## 2.5 · Paso 4: cablear la alimentación

![2.5 · Paso 4: cablear la alimentación](img/installation-guidee/es/02_5.png)

Atornille los cables de alimentación de los **dos** paneles en el borne de la placa:  
• cable **rojo** en **+5 V** (RED)  
• cable **negro** en **masa** (BLACK, GND)  
Tire suavemente de cada cable para comprobar que sujeta. No lo conecte todavía: la tarjeta microSD y el ESP32 llegan en el capítulo 13.  
Imágenes del montaje: tutorial de Jamyz Gaming, https://youtu.be/xF8O88XXSwU

<a name="ch3"></a>

## 3.1 · Abrir el instalador web

![3.1 · Abrir el instalador web](img/installation-guidee/es/03_1.png)

**Capítulo 3 · Programar el ESP32** (DMD ESP32)  
*Solo DMD ESP32. Ya programado: capítulo siguiente.* Se hace **una sola vez**: las actualizaciones posteriores no necesitan cable.  
**1.** Conecte el ESP32 al PC con un cable USB de **datos** (un cable solo de carga no muestra ningún puerto).  
**2.** Cierre los programas que usen el puerto serie (monitor serie, toolkit).  
**3.** Abra con **Chrome o Edge** (no Firefox): https://shan-aya.github.io/RecalBoxDMD/install/

## 3.2 · Programar la placa

![3.2 · Programar la placa](img/installation-guidee/es/03_2.png)

**1.** Pulse **Instalar RecalBoxDMD**.  
**2.** En la ventana del navegador, elija el **puerto COM** del ESP32 (desconéctelo y vuelva a conectarlo para ver cuál aparece).  
**3.** Marque **Erase device** en una primera instalación, o si la placa tenía otro firmware.  
**4.** Espere al final, alrededor de un minuto, sin desconectar.  
**5.** Desconecte el ESP32.

## 3.3 · ¿Ningún puerto COM?

![3.3 · ¿Ningún puerto COM?](img/installation-guidee/es/03_3.png)

En este orden:  
**1.** Pruebe otro cable (de **datos**).  
**2.** Pruebe otro puerto USB del PC.  
**3.** Instale el controlador USB de su placa: **CP2102** o **CH340/CH341** (enlaces al final de la página del instalador).  
**4.** Desconecte, vuelva a conectar y recargue la página.  
⚠️ No cargue el firmware de DMDos: aquí solo se usan su hardware y su placa.

<a name="ch4"></a>

## 4.1 · El material del DMD Raspberry Pi

![4.1 · El material del DMD Raspberry Pi](img/installation-guidee/es/04_1.png)

**Capítulo 4 · Montar el DMD Raspberry Pi** (Raspberry Pi)  
*Solo Raspberry Pi.*  
• **Raspberry Pi 3B o 4**  
• **1 placa HUB75** de tipo RPI2DMD (o MM Workshop « PiDMD »)  
• **2 paneles LED HUB75 de 64×32**, del tamaño que convenga a su mueble, sus **cables planos** y su **alimentación**  
La tarjeta microSD se prepara en el capítulo 10: no ponga nada en ella antes.

## 4.2 · Paso 1: enchufar la placa HUB75

![4.2 · Paso 1: enchufar la placa HUB75](img/installation-guidee/es/04_2.png)

Con la Pi **desconectada**, enchufe la placa sobre los pines (GPIO), bien alineada y hasta el fondo. Un desfase de una fila impide toda imagen.  
Foto: placa de MM Workshop; existen otros modelos.

## 4.3 · Paso 2: conectar los cables planos

![4.3 · Paso 2: conectar los cables planos](img/installation-guidee/es/04_3.png)

En el dorso de cada panel, las **flechas** indican el sentido.  
**1.** Un cable va de la placa a la **entrada** del primer panel.  
**2.** Un segundo cable va de la **salida** del primero a la **entrada** del siguiente.

## 4.4 · Paso 3: alimentación y botón

![4.4 · Paso 3: alimentación y botón](img/installation-guidee/es/04_4.png)

Alimente los paneles y la Pi siguiendo las **instrucciones del vendedor** de su placa.  
Se puede añadir un **botón** entre el pin **GPIO 21** y la masa: no es obligatorio.  
No dé corriente antes de poner la tarjeta microSD (capítulo 10).  
Fotos: tienda RPI2DMD.

<a name="ch5"></a>

## 5.1 · Sus dos elecciones

![5.1 · Sus dos elecciones](img/installation-guidee/es/05_1.png)

**Capítulo 5 · La pantalla de inicio: dos opciones** (Todos)  
Abra el toolkit, pestaña **Instalación**.  
**Paso 1, su situación**  
• *Sin Recalbox*: el DMD muestra GIF, un reloj y widgets de forma autónoma.  
• *Con una Recalbox*: lo mismo, más los logos y la información de sus juegos.  
**Paso 2, su dispositivo**: *DMD ESP32* o *Raspberry Pi*. De esto depende la tarjeta que se prepara: compruébelo.

## 5.2 · Comprobar y empezar

![5.2 · Comprobar y empezar](img/installation-guidee/es/05_2.png)

**Paso 3**: el toolkit busca su Recalbox por sí solo y recuerda lo que necesita a mano. Un indicador verde « Recalbox encontrada » es la señal. Si no, enciéndala y pulse **Comprobar de nuevo**.  
El recuadro de la izquierda anuncia las grandes etapas y su duración (unos 10 minutos en total).  
**Paso 4**: pulse **Empezar la instalación**. La guía hace sus preguntas una a una (la lista está a la izquierda) y luego trabaja sola. **Cancelar la instalación** sigue disponible durante las preguntas.

<a name="ch6"></a>

## 6.1 · Carpeta de juegos y sistemas

![6.1 · Carpeta de juegos y sistemas](img/installation-guidee/es/06_1.png)

**Capítulo 6 · Sus juegos** (Con Recalbox)  
*Solo con Recalbox.*  
**Carpeta de juegos**: indique la carpeta **ROMS** de su Recalbox, en la red (recurso compartido) o en un disco, con **Examinar**, y luego **Siguiente**.  
**Sistemas a procesar**: todo está marcado por defecto. Desmarque lo que no necesite (**Marcar todos / Desmarcar todos** ayudan): la instalación será más corta. Luego **Siguiente**.  
Si la lista está vacía, la carpeta no es la correcta: suba o baje un nivel.

## 6.2 · La versión de su Recalbox

![6.2 · La versión de su Recalbox](img/installation-guidee/es/06_2.png)

Es la pregunta **más importante**: indica al toolkit dónde buscar los logos.  
• Si duda, conserve la propuesta: el toolkit la comprueba a continuación.  
• **¿Cómo hacer el scrape?** muestra los ajustes que hay que hacer en Recalbox.  
• ⚠️ **Limpiar carpetas antes del scrape** borra las imágenes antiguas del perfil elegido (no los juegos). Es **irreversible**: úselo solo si va a repetir el scrape.  
Luego **Continuar**.

## 6.3 · Recalbox 10.1 o posterior: campo « logo »

![6.3 · Recalbox 10.1 o posterior: campo « logo »](img/installation-guidee/es/06_3.png)

En Recalbox, menú **SCRAPER**, ponga **SELECT LOGO TYPE** en **CLEAR** y lance el scrape.  
Si sus juegos ya se habían procesado de otra forma, revise el **filtro**: « solo sin scrape » los ignoraría.

## 6.4 · Versiones anteriores: « marquee »

![6.4 · Versiones anteriores: « marquee »](img/installation-guidee/es/06_4.png)

Sin el campo « SELECT LOGO TYPE » (Recalbox 9.x, y también 10.0.x), ponga **Seleccionar el tipo de miniatura** en **MARQUEE**, y no el « tipo de imagen ».  
Elija después el perfil correspondiente en el toolkit.

## 6.5 · El control de los logos

![6.5 · El control de los logos](img/installation-guidee/es/06_5.png)

El toolkit comprueba su elección con una muestra de juegos. Si encuentra pocos logos, muestra las cifras y propone la versión que mejor conviene.  
⚠️ Este aviso solo es fiable después de un **scrape completo**, con los mismos ajustes en todo. Si solo se procesaron algunos sistemas, repita el scrape antes de aceptar.

## 6.6 · El idioma de las descripciones

![6.6 · El idioma de las descripciones](img/installation-guidee/es/06_6.png)

La descripción de un juego se muestra en el **idioma usado en el scrape**: nunca se traduce.  
Si es el correcto, responda **Sí**. Si no, repita primero el scrape en Recalbox con el idioma correcto y vuelva.

<a name="ch7"></a>

## 7.1 · Elegir y probar la red

![7.1 · Elegir y probar la red](img/installation-guidee/es/07_1.png)

**Capítulo 7 · El Wi-Fi del DMD ESP32** (DMD ESP32)  
*Solo DMD ESP32 (en Raspberry Pi, el Wi-Fi se configura en el capítulo 10).*  
**1.** Elija en la lista su red de **2,4 GHz** (la de 5 GHz no funciona). **Actualizar** repite la búsqueda.  
**2.** Escriba la contraseña (el ojo permite releerla).  
**3.** Pulse **Verificar**: el PC se conecta un momento para probarla.  
**4.** **Continuar** se activa cuando la prueba tiene éxito.  
Se puede **omitir**: el DMD creará su propia red **RecalBox-DMD-Config** en el primer arranque, que se configura desde un móvil.

## 7.2 · Una dirección que no cambie

![7.2 · Una dirección que no cambie](img/installation-guidee/es/07_2.png)

Los scripts de Recalbox llegan al DMD por su dirección: si cambia, deja de mostrarse todo, sin ningún mensaje de error.  
Elija **un solo** método:  
• **Reserva de dirección en su router**: lo más sencillo.  
• **Dirección fija** en el toolkit: marque la casilla y rellene los campos.  
⚠️ Nunca los dos: crea conflictos difíciles de diagnosticar.

<a name="ch8"></a>

## 8.1 · La Recalbox detectada

![8.1 · La Recalbox detectada](img/installation-guidee/es/08_1.png)

**Capítulo 8 · La Recalbox y su aspecto** (Con Recalbox)  
*Solo con Recalbox.*  
El toolkit muestra la dirección encontrada. Compruebe que es **la correcta** (sobre todo si hay varias Recalbox encendidas) y pulse **Sí** para instalar en ella los scripts.

## 8.2 · Otras Recalbox

![8.2 · Otras Recalbox](img/installation-guidee/es/08_2.png)

¿Tiene varias? Escriba sus direcciones **separadas por comas**; si no, deje vacío.  
El DMD cambiará solo a la que esté encendida.

## 8.3 · Recalbox inalcanzable

![8.3 · Recalbox inalcanzable](img/installation-guidee/es/08_3.png)

**1.** Compruebe que está encendida y en la misma red.  
**2.** Pulse **Reintroducir IP** y escriba su dirección (aparece en los ajustes de red de Recalbox).  
**3.** Si sigue sin responder: **Modo 9 más tarde**, y continúe. Instalará los scripts después desde la pestaña **Avanzado**, o copiándolos en `share/userscripts`.  
⚠️ Sin los scripts, el DMD solo muestra la playlist y el reloj.

## 8.4 · La imagen de reserva

![8.4 · La imagen de reserva](img/installation-guidee/es/08_4.png)

Es la imagen que se muestra cuando un juego o un sistema no tiene nada propio.  
• **No**: se usa la imagen del proyecto.  
• **Sí**: elija una propuesta, o **Importar mi imagen** (se redimensiona sola a 128×32).  
Se puede cambiar más tarde desde la pestaña **Avanzado**. Las imágenes de sistemas se instalan en tres idiomas y siguen el de su Recalbox.

## 8.5 · Los temas

![8.5 · Los temas](img/installation-guidee/es/08_5.png)

El DMD puede mostrar los **logos de consolas del tema** que usa en Recalbox.  
• **Sí**: marque después los temas que quiere instalar (al menos el que usa).  
• **No**: se conservan los logos por defecto; se puede cambiar más tarde en la página web del DMD.

<a name="ch9"></a>

## 9 · Elegir y formatear la tarjeta

![9 · Elegir y formatear la tarjeta](img/installation-guidee/es/09_1.png)

**Capítulo 9 · La tarjeta del DMD ESP32** (DMD ESP32)  
*Solo DMD ESP32.*  
**1.** Inserte la tarjeta en el PC y pulse **Actualizar**.  
**2.** Selecciónela: compruebe la **letra** y el **tamaño**.  
**3.** Tarjeta nueva, en exFAT o de más de 32 GB: **Formatear en FAT32**.  
⚠️ Formatear **lo borra todo**: compruebe dos veces la letra de la unidad.  
**4.** **OK**.  
¿No aparece la tarjeta? Vuelva a insertarla, actualice, pruebe otro lector y compruebe que se ve en el Explorador de Windows.

<a name="ch10"></a>

## 10.1 · La tarjeta que se escribe

![10.1 · La tarjeta que se escribe](img/installation-guidee/es/10_1.png)

**Capítulo 10 · La tarjeta de la Raspberry Pi** (Raspberry Pi)  
*Solo Raspberry Pi.*  
Inserte una tarjeta de **16 GB como mínimo** y elíjala en « Tarjeta microSD a escribir ».  
⚠️ Se **borrará por completo**: compruebe que es la correcta.  
**Imagen del sistema**: deje *Automática*, Raspberry Pi OS Lite se descarga y se verifica solo.

## 10.2 · Los ajustes de la Pi

![10.2 · Los ajustes de la Pi](img/installation-guidee/es/10_2.png)

**Nombre de la Pi**: `rbpidmd` sirve.  
**Usuario** y **contraseña** (seis caracteres como mínimo), con confirmación. Anótelos.  
**Wi-Fi**: **Buscar**, elija su red y escriba la contraseña. Con cable Ethernet, **deje vacío**.  
**País Wi-Fi**: el suyo.  
**IP de la Recalbox**: **Detectar**, o escríbala (hasta 4, separadas por comas). Sin Recalbox, deje vacío.

## 10.3 · La escritura

![10.3 · La escritura](img/installation-guidee/es/10_3.png)

Windows pide **permiso de administrador** para escribir la tarjeta: acéptelo.  
Deje terminar la escritura sin retirar la tarjeta.

<a name="ch11"></a>

## 11.1 · Las citas

![11.1 · Las citas](img/installation-guidee/es/11_1.png)

**Capítulo 11 · Citas, animaciones y listas** (Todos)  
Citas célebres, chistes, adivinanzas, quiz: el DMD las muestra cuando no pasa nada.  
**Sí**: marque los temas que le gusten (la vista previa enseña el resultado). **No**: podrá añadirlas más tarde.

## 11.2 · El pack de 600 animaciones

![11.2 · El pack de 600 animaciones](img/installation-guidee/es/11_2.png)

Un pack **gratuito** de 600 GIF de temas variados. **Sí** inicia la descarga enseguida, en segundo plano, mientras responde lo que sigue.  
La pregunta siguiente propone añadir **sus propios GIF** (una carpeta del PC): **Sí** o **Más tarde**.

## 11.3 · Las listas de reproducción

![11.3 · Las listas de reproducción](img/installation-guidee/es/11_3.png)

La lista **ALL** (todos los GIF) ya existe: este paso es **opcional**.  
Para crear una: póngale un **nombre**, marque carpetas y pulse **Crear la lista**. Si no, **Más tarde**: la pestaña **Playlist** sigue disponible.  
La lista activa se elige después en la página web del DMD.

<a name="ch12"></a>

## 12.1 · Seguir el avance

![12.1 · Seguir el avance](img/installation-guidee/es/12_1.png)

**Capítulo 12 · El toolkit trabaja** (Todos)  
Se acabaron las preguntas. A la izquierda la lista de pasos, a la derecha el paso en curso.  
Puede **minimizar** la ventana, **pero no la cierre**: interrumpiría la instalación.  
**Pausar**, **Reanudar** y **Parar** están abajo; **Ver el detalle técnico** muestra lo que ocurre.  
Leer la lista de sus juegos es el paso más largo cuando están en un NAS.

## 12.2 · Sin Recalbox: más corto

![12.2 · Sin Recalbox: más corto](img/installation-guidee/es/12_2.png)

Sin Recalbox no hay scripts ni logos que convertir: solo unos pocos pasos (carpeta de trabajo, animaciones de arranque, pack de GIF, copia).

<a name="ch13"></a>

## 13.1 · Copiar en la tarjeta

![13.1 · Copiar en la tarjeta](img/installation-guidee/es/13_1.png)

**Capítulo 13 · Copia y primer arranque: ESP32** (DMD ESP32)  
*Solo DMD ESP32.* Compruebe que la tarjeta elegida sigue en el PC.  
• **Copiar (reemplazar los archivos existentes)**: tarjeta nueva o actualización.  
• **Copiar (conservar los archivos existentes)**: solo se añaden los nuevos.  
• **Terminar (copiar más tarde)**: la carpeta preparada se queda en el PC.  
No retire la tarjeta durante la copia. Si falla: vuelva a encajar la tarjeta y pulse **Reintentar**.

## 13.2 · Terminar el montaje

![13.2 · Terminar el montaje](img/installation-guidee/es/13_2.png)

**1.** Expulse la tarjeta desde Windows.  
**2.** Introdúzcala en el lector de la placa DMDos.  
**3.** Enchufe el ESP32 encima, en el sentido correcto, sin pines desplazados.  
**4.** Aliméntelo por su **puerto USB-C** con un cable **corto y robusto**, en un cargador o un hub alimentado.  
Una alimentación débil congela o ensucia la imagen: volver a programarlo no cambia nada. También puede bajar el brillo en la página web.

## 13.3 · Primer arranque

![13.3 · Primer arranque](img/installation-guidee/es/13_3.png)

El DMD reproduce su **animación de arranque** (nombre y versión del firmware) y luego su lista.  
**¿Wi-Fi sin configurar?** Abre la red **RecalBox-DMD-Config**: conecte un móvil y siga la página (dirección 192.168.4.1).  
**¿Pantalla negra?** Alimentación, luego placa DMDos en la **entrada**, luego cable plano, luego tarjeta microSD bien metida.

<a name="ch14"></a>

## 14.1 · Insertar la tarjeta y arrancar

![14.1 · Insertar la tarjeta y arrancar](img/installation-guidee/es/14_1.png)

**Capítulo 14 · Primer arranque: Raspberry Pi** (Raspberry Pi)  
*Solo Raspberry Pi.* La tarjeta ya está escrita, **no hay nada que copiar**.  
Póngala en la Pi y conéctela. Termina de instalarse sola, en **tres o cuatro minutos**: no la desconecte.

## 14.2 · La página de configuración

El DMD muestra entonces la **dirección de su página de configuración** (o pruebe http://rbpidmd.local/). Ábrala en el PC o en el móvil y guarde sus ajustes.  
**¿Sin Wi-Fi válido?** La Pi abre la red **RecalBox-DMD-Config**: conéctese desde un móvil (192.168.4.1).  
**¿La imagen parpadea?** Ajuste `gpio_slowdown` (1 a 4) en `config.ini`.

<a name="ch15"></a>

## 15.1 · La prueba

![15.1 · La prueba](img/installation-guidee/es/15_1.png)

**Capítulo 15 · La prueba con la Recalbox** (Con Recalbox)  
*Con Recalbox.* Encienda la Recalbox y el DMD y recorra una lista de juegos: el **logo del juego seleccionado** debe aparecer en el DMD.  
**¿No cambia nada?** Compruebe, en este orden: scripts instalados (**Modo 9**), dirección de la Recalbox escrita en el DMD, dirección del DMD sin cambios.

## 15.2 · ¿Una carátula en lugar del logo?

![15.2 · ¿Una carátula en lugar del logo?](img/installation-guidee/es/15_2.png)

La versión de Recalbox elegida no corresponde a su scrape.  
El **Modo 8** (pestaña **Avanzado**) lista lo que existe realmente para cada sistema y cada juego. Corrija el ajuste y repita la instalación.

<a name="ch16"></a>

## 16 · Pedir ayuda

![16 · Pedir ayuda](img/installation-guidee/es/16_1.png)

**Capítulo 16 · ¿Necesita ayuda?** (Todos)  
Pestaña **Diagnóstico** del toolkit:  
**1.** En el Discord del proyecto (https://discord.gg/CYAyGJSvp4), escriba `/dmdlink` para obtener un **código de emparejamiento**.  
**2.** Introdúzcalo y pulse **Solicitud de soporte**. No se envía nada sin su clic y las contraseñas se ocultan.  
**Exportar (.zip)** permite también adjuntar usted mismo el informe a un mensaje.  
Indique siempre su dispositivo (ESP32 o Raspberry Pi) y añada una foto del montaje.

## Preguntas frecuentes

**El toolkit no encuentra mi Recalbox**

Debe estar encendida y en la misma red que el PC. Pulse *Comprobar de nuevo* en el inicio. Si sigue sin aparecer, el panel le deja escribir su dirección IP a mano.

**Mi tarjeta microSD no aparece en la lista**

Insértela y pulse *Actualizar*. Tanto para el ESP32 como para la Pi, cuente con al menos 8 GB. Se acepta una tarjeta nueva o ya usada para una Pi; si hace falta se ofrece el botón *Formatear en FAT32*.

**Tengo que empezar de nuevo: ¿hay riesgo?**

No. Repita la instalación; elija *Copiar (conservar los archivos existentes)* para no tocar lo que ya está en la tarjeta.

**Quiero detener o pausar**

*Pausar* / *Parar* en la parte baja de la ventana, o *Cancelar la instalación* durante las preguntas. No cierre la ventana mientras trabaja.

**Nada funciona tras una actualización**

Puede que los scripts de Recalbox sean demasiado antiguos: vuelva a lanzar el **Modo 9** (pestaña Avanzado).

**Algunos juegos no tienen logo**

Haga su scrape en Recalbox con el ajuste correcto (capítulo 6) y repita la instalación.

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
