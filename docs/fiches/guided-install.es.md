# 5. 🧭 Instalación guiada del toolkit (Modo 1)

[🇬🇧 English](guided-install.md) · [🇫🇷 Français](guided-install.fr.md) · **🇪🇸 Español**

> La pestaña **Instalación** del toolkit le guía de principio a fin: una página de inicio y luego un panel que hace todas las preguntas y muestra el avance paso a paso, hasta tener la **tarjeta microSD lista** para el DMD. Todo ocurre en el mismo panel, sin ventanas aparte.
> 
> *Disponible en el toolkit 238118 (estable) y en el alpha 238119.*

## 1 · Inicio: su situación y su dispositivo

![1 · Inicio: su situación y su dispositivo](img/installation-guidee/es/01_accueil.png)

**Paso 1**: *Sin Recalbox* (el DMD muestra GIF, un reloj y widgets de forma autónoma) o *Con una Recalbox* (lo mismo, pero conectado a su Recalbox muestra también sus logos y su información).  
**Paso 2**: *DMD ESP32* (una tarjeta microSD que se desliza en el DMD) o *Raspberry Pi* (una tarjeta microSD preparada para la Pi).  
**Paso 3**: el toolkit busca su Recalbox por sí solo (incluso renombrada) y recuerda lo que necesita a mano: una **tarjeta microSD de 8 GB o más** para el ESP32 (el toolkit sabe formatearla en FAT32).  
Luego **Comenzar la instalación**. Duración total: unos 10 minutos, se puede pausar.

## 2 · Las preguntas, dentro del panel

![2 · Las preguntas, dentro del panel](img/installation-guidee/es/02_questions.png)

A la izquierda, la lista de pasos con lo que ya ha respondido. A la derecha, la pregunta en curso: **carpeta de juegos**, **sistemas a procesar**, versión de Recalbox, idioma de la descripción, Wi-Fi del DMD (ESP32), su Recalbox, imagen de reserva, temas, tarjeta microSD, citas, pack de GIF, GIF propios, listas.  
Los **botones siempre quedan visibles abajo**; las listas largas (sistemas, temas, unidades…) se desplazan solas. Para una Raspberry Pi, los ajustes de la Pi también se piden aquí.

## 3 · Citas, GIF propios y listas

![3 · Citas, GIF propios y listas](img/installation-guidee/es/03_citations.png)

Los **temas de citas** (citas célebres, chistes, adivinanzas, quiz…) se muestran con una **vista previa** antes de elegir. También puede añadir sus **propios GIF** (una carpeta del PC) y luego crear sus **listas** a partir de sus carpetas y de las del pack de 600 GIF: se propone el nombre de la carpeta marcada.

## 4 · El avance

![4 · El avance](img/installation-guidee/es/04_avancement.png)

Cada paso se muestra con su progreso: preparación, scripts instalados en su Recalbox, **lectura de la lista de sus juegos** (el más largo cuando los juegos están en un NAS), conversión de imágenes, índices, imágenes por defecto, logos de los temas, animaciones de arranque, pack de GIF, preparación de la copia.  
Puede **minimizar la ventana**; cerrar la aplicación interrumpiría la instalación. Hay pausa, reanudar y stop.

## 5 · La tarjeta microSD está lista

![5 · La tarjeta microSD está lista](img/installation-guidee/es/05_carte_prete.png)

**ESP32**: al final, la copia a la tarjeta se hace **dentro del panel**: *Copiar (reemplazar los archivos existentes)*, *Copiar (conservar los archivos existentes)* o *más tarde*. También se ofrece una tarjeta que ya sirvió para una Raspberry Pi (se reformatea si hace falta). Al terminar, *Terminar* le devuelve al inicio. Ponga la tarjeta en el DMD y enciéndalo.  
**Raspberry Pi**: el toolkit escribe la tarjeta por sí mismo (aparece una petición de administrador de Windows).

## Preguntas frecuentes

**El toolkit no encuentra mi Recalbox**

Debe estar encendida y en la misma red que el PC. Pulse *Verificar de nuevo* en el inicio. Si sigue sin aparecer, el panel le deja escribir su dirección IP a mano.

**Mi tarjeta microSD no aparece en la lista**

Insértela y pulse *Actualizar*. Tanto para el ESP32 como para la Pi, cuente con al menos 8 GB. Se acepta una tarjeta nueva o ya usada para una Pi; si hace falta se ofrece el botón *Formatear en FAT32*.

**Quiero detener o pausar**

Use *Pausa* / *Stop* bajo la barra de progreso, o *Cancelar la instalación* durante las preguntas. No cierre la ventana durante el proceso.

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
