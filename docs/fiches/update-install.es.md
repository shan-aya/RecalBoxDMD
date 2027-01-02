# 51. 🔄 Añadir consolas nuevas sin reinstalarlo todo

[🇬🇧 English](update-install.md) · [🇫🇷 Français](update-install.fr.md) · **🇪🇸 Español**

> ¿Ha añadido una consola a su Recalbox o ha rehecho un scrape? No hace falta reinstalar todo: en la pestaña **Instalación**, pulse **Actualizar mi instalación**. El toolkit **completa** su tarjeta SD o su Raspberry Pi sin borrar nada. Pruebe primero con **Simulación**.

## 1 · Cuándo usarlo

• Ha **añadido una consola** (un sistema nuevo con sus juegos) a la Recalbox.  
• Ha **rehecho un scrape** y quiere imágenes nuevas.  
• Su DMD **ya está instalado** y funciona: no se toca lo que funciona.  
Si el DMD aún no está instalado, siga mejor la ficha «Instalación guiada».

## 2 · Lo que se conserva

• No se borra nada.  
• Los archivos de caché se **completan**, nunca se rehacen desde cero.  
• Las cachés antiguas se guardan como `.bak`.  
• Por defecto, no se modifica ninguna imagen existente.

## 3 · Abrir la herramienta

1. Abra el toolkit, pestaña **Instalación**, y elija **Con una Recalbox** (sin Recalbox el recuadro no aparece: no hay consolas que añadir).  
2. En el recuadro **¿Ya instalado?**, bajo las dos tarjetas de situación, pulse **Actualizar mi instalación**.

## 4 · Los cuatro pasos

**1. ¿Dónde está la instalación?** **Tarjeta microSD / carpeta**: elija la letra de la unidad (o la carpeta que contiene `systems`) y pulse **Leer el destino**. **Raspberry Pi**: indique la dirección de la Pi, el usuario y la contraseña, y pulse **Leer el destino**.  
  
**2. ¿De dónde vienen las ROMs y los scrapes?** Indique la carpeta de ROMs de su Recalbox (la que contiene las consolas) y su versión. Puede añadir **hasta 3 fuentes**, por ejemplo dos Recalbox: para un mismo juego, la fuente **de arriba** va primero. Pulse **Listar las consolas**.  
  
**3. ¿Qué consolas?** Las consolas **ya presentes en el destino** aparecen en gris; aun así puede marcarlas para un scrape nuevo. **Marcar las novedades** selecciona de un clic lo que falta. Ctrl o Mayús para elegir varias.  
  
**4. Para una consola que ya está.** **Solo las que faltan** (por defecto): se añaden las imágenes ausentes y nada más cambia. **Reemplazar todo**: las imágenes del mismo nombre se reemplazan por las del scrape nuevo; una tarjeta de texto nunca reemplaza un logo real.

## 5 · Probar sin escribir nada

Marque **Simulación (no escribir nada)** y pulse **Actualizar**: la ventana lista lo que se haría, consola por consola, y no se copia nada. Recomendado la primera vez.

## 6 · Lanzar la actualización

1. Desmarque la simulación.  
2. Pulse **Actualizar** y lea el resumen: consolas, política elegida, destino.  
3. Confirme. Cuente con **varios minutos**: extracción y conversión de las imágenes, luego copia y actualización de las cachés.  
4. Al final, la ventana indica cuántas consolas se añadieron o actualizaron, y cuántas no tenían imágenes.  
Para una consola **nueva**, la herramienta completa también las imágenes por defecto y los logos de temas que faltan. Nunca sobrescribe los que ya existen.

## 7 · Tras la actualización

• **Raspberry Pi**: el servicio de la Pi se reinicia automáticamente.  
• **Tarjeta SD**: vuelva a poner la tarjeta en el DMD y reinícielo.

## 8 · Quitar una consola o limpiar las cachés

En la pestaña **Avanzado**, categoría **Cachés de la tarjeta**:  
• **Modo 22: Quitar una consola.** Desaparece de las cachés (actualizadas, nunca rehechas); si lo pide, su carpeta de imágenes también se borra, y es **definitivo**. Las demás consolas no se tocan.  
• **Modo 23: Limpieza de las cachés.** Pone las cachés de acuerdo con lo que hay realmente en la tarjeta o en la Pi (por ejemplo tras añadir o borrar una consola a mano). El análisis no cambia nada; la corrección guarda las cachés antiguas como `.bak`.  
En ambos casos: elija el destino, **Leer el destino** (modo 22) o **Analizar** (modo 23), y puede lanzar antes una **Simulación** (modo 22). Para **añadir** una consola, use «Actualizar mi instalación».

## 9 · Si algo falla

• **«No hay carpeta « systems »»**: elija la unidad o la carpeta que contiene `systems`.  
• **«Contraseña rechazada por la Pi»**: compruebe el usuario y la contraseña de la Pi.  
• **«Pi inaccesible»**: compruebe la dirección de la Pi y que esté encendida, en la misma red que este PC.  
• **«Consola no encontrada en las fuentes»**: la carpeta de ROMs elegida no contiene esa consola.  
• **«Indique al menos una carpeta de ROMs válida»**: la carpeta debe contener consolas con un `gamelist.xml`. Haga primero el scrape en la Recalbox.

## Preguntas frecuentes

**¿Borra mis imágenes o mis cachés?**

No. Las cachés se completan (las antiguas se guardan como `.bak`) y, por defecto, no se modifica ninguna imagen existente.

**¿Puedo probarlo todo sin riesgo?**

Sí: marque **Simulación (no escribir nada)**; la ventana lista lo que se haría sin copiar nada.

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
