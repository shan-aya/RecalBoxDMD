# 21. 💬 Citas, chistes y quizzes

[🇬🇧 English](quotes-widget.md) · [🇫🇷 Français](quotes-widget.fr.md) · **🇪🇸 Español**

> El widget **Citas** muestra una cita, un chiste, una adivinanza o una pregunta de quiz, con desplazamiento vertical, sacada de un **tema**. Un tema es un simple archivo de texto: una entrada por línea. Puede modificar los temas incluidos, crear otros, importarlos o restaurarlos.

▶️ **Ver el vídeo**: <https://youtu.be/8vuWvD0OsEU?t=84>

*Las capturas son de la versión **estable**.*

## 1 · Activar el widget

Página **Widgets y Reloj** → fila **Citas**. El modo (*Desactivado / En lugar de / Además de*) se ajusta como en los demás widgets. La « duración » aquí es un **número de citas** por pasada (de 1 a 10, 1 por defecto). El pequeño menú « Todos los temas » bajo la fila lista los temas que se pueden marcar: solo se sortean los temas marcados (ninguno marcado = todos). El botón **Citas** abre la página de gestión.

## 2 · La página Citas

![La página Citas](img/citations/es/page_quotes.png)

El texto de cabecera resume las reglas. La lista « **Temas del idioma** » muestra cada tema con su número de entradas y su tamaño. Se incluyen seis temas: **biscuit-chinois** (galleta de la fortuna), **blagues** (chistes), **citations-celebres** (citas célebres), **devinettes** (adivinanzas), **quiz-jeux-video** (quiz de videojuegos) y **quiz-retrogaming** (quiz de retrogaming). Su contenido sigue el idioma del DMD.

| Botón | Lo que hace |
|---|---|
| **Editar** | Carga el tema en el editor de abajo (nombre + texto). |
| **Borrar** | Borra el tema. |
| **Restaurar los temas de origen** | Vuelve a poner los temas incluidos (útil tras un borrado). Los archivos del mismo nombre se reemplazan. |

### El editor

- **Nombre del tema**: por ejemplo « chistes ».
- **Citas (una por línea)**: el texto. El contador « N cita(s) » se actualiza mientras escribe.
- **Importar un archivo .txt**: carga un archivo de texto (64 KB como máximo).
- **Guardar** (a la derecha del editor): guarda este tema.
- Los botones de abajo: **Guardar**, **Volver a los widgets**, **Reanudar DMD**.

También puede copiar usted mismo archivos `.txt` en la carpeta `/widgets/quotes/` de la tarjeta SD del DMD (una subcarpeta por idioma, por ejemplo /widgets/quotes/es/).

## 3 · Escribir una entrada: los tres formatos

| Formato | Ejemplo | Resultado en el DMD |
|---|---|---|
| Cita | `El saber es un arma. \| Un autor` | La cita y luego el autor. |
| Adivinanza | `¿Qué dice un píxel con frío? \| Brrr-illo` | La pregunta, una **pausa** y luego la respuesta. El texto debe terminar en « ? ». |
| Quiz | `¿Qué héroe lleva un gorro verde? \| Mario / Link / Sonic \| 2` | La pregunta, **2 o 3 opciones** separadas por ` / ` (con espacios), luego ` \| ` y el **número de la respuesta correcta, contando desde 1** (aquí 2 = Link). Una barra azul de cuenta atrás se desplaza, luego la respuesta correcta se pone en **verde** y queda subrayada. Un quiz se reconoce por la palabra « quiz » en el **nombre del tema**. |

Los **acentos se convierten** (la fuente del DMD no los tiene): « é » se mostrará « e ».

![Una cita en el DMD](img/citations/es/dmd_citation.png)
![Un quiz en el DMD](img/citations/es/dmd_quiz.png)

## 4 · ¿No funciona?

### No se muestra nada
El widget está desactivado, o no hay ningún tema marcado en el menú « N temas » de la página Widgets.

### Mi archivo importado se rechaza
Supera los 64 KB: divídalo en varios temas.

### He borrado un tema incluido
**Restaurar los temas de origen**.

### Una línea se ve mal
Compruebe el separador `|` y que las adivinanzas terminen en « ? ».

→ Para ir más lejos: la guía « Widgets ».
