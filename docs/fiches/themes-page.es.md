# 16. 🎨 Temas: enviar, actualizar, borrar

[🇬🇧 English](themes-page.md) · [🇫🇷 Français](themes-page.fr.md) · **🇪🇸 Español**

> La página **Temas** del toolkit muestra en qué estado está cada tema de su Recalbox y le permite **enviarlo** al DMD, **actualizarlo** o **borrarlo**, sin línea de comandos. Sustituye a los antiguos Modos 12 y 13.

> ℹ️ Las capturas de esta guía están hechas **sin tarjeta SD**: los nombres de temas («es-theme-exemple-…») y los tamaños son **ejemplos** para mostrar cada caso. En su equipo verá sus temas reales.

<a name="ch1"></a>

## 1 · Antes de empezar

- **Toolkit al día.**
- **Recalbox encendida** en la misma red: la página lee en ella sus temas instalados.
- **DMD ESP32**: la **tarjeta SD del DMD en el PC**. **Raspberry Pi**: la Pi encendida y con Wi-Fi (los temas se envían sin tarjeta).
- Elija su DMD con **Destino** arriba a la derecha (marca 1): «DMD ESP32 (tarjeta microSD)» o «Raspberry Pi».
- La página **no tiene botón de inicio**: se rellena **sola** al abrirla, al cambiar de destino y al volver a la pestaña.

> La pestaña **Personalización** de la versión stable solo contiene la página **Temas**. La versión alpha añade otras páginas (vea «Canal estable o alfa: ¿cuál usar?»).

<a name="ch2"></a>

## 2 · Abrir la página

![La página Temas (temas de ejemplo)](img/themes/es/themes_page.png)

Toolkit → **Personalización** → **Temas**.

1. **Destino**: tarjeta SD del DMD ESP32 o Raspberry Pi. El indicador es naranja para el ESP32, verde para la Pi.
2. **Recalbox**: la dirección de la Recalbox leída (cámbiela en la lista si hace falta) y el botón **Buscar la Recalbox y el hub…** que la busca en la red. Una vez encontrada, un indicador muestra su dirección.
3. Los **botones de acción** (sección 4).
4. La **lista** de sus temas: nombre, **estado** y **detalle**. Las filas están ordenadas: primero las actualizaciones, luego «por enviar» y el resto.
5. La **barra de progreso** y la **barra de estado** abajo del todo.

En la imagen, dos filas están seleccionadas (azul oscuro): un clic selecciona un tema, **Ctrl** o **Mayús** selecciona varios.

<a name="ch3"></a>

## 3 · Entender los estados

El color de la fila resume el estado:

- 🟢 **En el DMD y en la Recalbox**: todo bien. El detalle da la versión y el espacio ocupado.
- 🔵 **Por enviar**: instalado en la Recalbox, aún no en el DMD. El detalle dice cómo se preparará:
  - **descarga rápida**: los logos ya están listos en GitHub;
  - **conversión en su PC (≈ 30 s)**: el toolkit los fabrica;
  - **tema por defecto (GitHub)**: el tema por defecto de Recalbox, descargado.
- 🟠 **Actualización disponible**: la copia del DMD es más antigua (mismo detalle: descarga o conversión).
- 🟤 **Por actualizar en la Recalbox**: es la **propia Recalbox** la que tiene una versión más antigua que la última publicada. El detalle dice «v1.0 → v1.1: mediante el gestor de temas de la Recalbox»: actualícelo primero en la Recalbox. Estos temas **no** se tocan con «Actualizar los caducados».
- 🟣 **Solo en el DMD**: el tema no está instalado en ninguna de sus Recalbox; puede **borrarlo** para liberar espacio (se indica el tamaño).
- 🔵 **En el DMD · otra Recalbox**: está instalado en otra Recalbox de su lista distinta de la seleccionada.
- **Sin logos**: este tema no tiene ningún logo de sistema utilizable (nada que enviar).
- **Error**: falló la lectura o la conversión.
- **Destino ausente**: tarjeta SD no detectada o Pi inaccesible.

![Sin tarjeta SD: mensaje y botones atenuados](img/themes/es/themes_cible_absente.png)

Cuando falta el destino, un aviso rosa lo explica (aquí: «No se detecta ninguna tarjeta SD del DMD ESP32: insértela en el PC y pulse Actualizar») y los botones de envío quedan **atenuados**: el estado en el DMD es entonces desconocido. Para una Pi, el mensaje es «La Raspberry Pi no responde (…). Compruebe que está encendida y con Wi-Fi y pulse Actualizar».

<a name="ch4"></a>

## 4 · Los botones

- **Actualizar los caducados (n)**: actualiza de una vez todos los temas en 🟠; **n** es su número (aquí 1).
- **Enviar la selección al DMD**: seleccione uno o varios temas y luego este botón. En tarjeta SD, **expulse la tarjeta antes de sacarla**.
- **Actualizar**: vuelve a leer la Recalbox y el destino. Úselo tras insertar la tarjeta o encender la Pi.
- **Vista previa**: una **hoja de contactos** de los logos del tema elegido.
- **Borrar del DMD**: tras una confirmación, que lista los temas, el **espacio liberado** y avisos:
  - si el tema sigue en la Recalbox, podrá volver a enviarlo más tarde;
  - si **ya no** está instalado en la Recalbox, el borrado es **definitivo**;
  - si el tema por defecto de Recalbox forma parte de la selección, el DMD vuelve a sus imágenes por defecto;
  - si una Recalbox de su lista no responde, el mensaje le pide que lo compruebe antes de borrar.
- **Detalles técnicos ▸**: muestra columnas adicionales: **Hub** (catálogo oficial en línea), **Recalbox**, **SD** e **Idiomas | zonas**.

El tema **por defecto** de Recalbox puede mostrar un aviso cuando se ha actualizado (nuevos logos y nuevos sistemas): pulse **Actualizar los caducados** para volver a descargarlo.

<a name="ch5"></a>

## 5 · Idioma y región: nada que elegir

Todas las variantes están instaladas en el DMD. Toma las de los ajustes de su Recalbox y sigue si las cambia. Recalbox 10 y 11 tienen cada una su juego de logos: el toolkit elige el correcto según el **perfil** de la Recalbox (vea «Ajustes del toolkit»).

<a name="ch6"></a>

## 6 · ¿No funciona?

### Todos mis temas pasan a «Actualización disponible»

Es normal tras una nueva versión del paquete de logos: pulse **Actualizar los caducados** una vez.

### La lista está vacía

Mire el aviso rosa: tarjeta SD ausente o Pi inaccesible (**Actualizar** tras corregirlo). Compruebe también que la **Recalbox** está encendida: sin ella, la página no encuentra sus temas instalados (el botón **Buscar la Recalbox y el hub…** la busca).

### El DMD no muestra los logos de mi tema

Mire el estado: **Por enviar** → envíelo. **Destino ausente** → conecte la tarjeta (o encienda la Pi) y **Actualizar**. El DMD solo muestra el tema **activo en Recalbox**.

### Un tema está «Por actualizar en la Recalbox»

El DMD no es el que va retrasado: actualice el tema con el gestor de temas de la Recalbox y luego **Actualizar**.

### Mi tarjeta SD está llena

Borre primero los temas 🟣 (**Solo en el DMD**).

### Un mensaje habla de dependencias que faltan (resvg-py)

La conversión de logos necesita el módulo **resvg-py** (el mensaje da el comando que hay que ejecutar): `pip install resvg-py numpy pillow`.
