# 4. 🔎 Hacer el scrape de sus juegos en Recalbox para el DMD

[🇬🇧 English](scrape-recalbox.md) · [🇫🇷 Français](scrape-recalbox.fr.md) · **🇪🇸 Español**

> El DMD muestra el **logotipo** de cada juego: Recalbox debe haberlo descargado (« scrape ») **en el campo correcto** antes de lanzar el **Modo 1** del toolkit. El ajuste correcto depende de lo que ofrezca su menú **SCRAPER**.

## 1. ¿Qué ajuste es el suyo?

![1. ¿Qué ajuste es el suyo?](img/scraper-recalbox/es/00_acces.png)

En Recalbox, abra el menú (**START**) y luego **SCRAPER**, y mire las opciones:  
  
• Tiene **SELECT LOGO TYPE** (Recalbox 10.1 o posterior) → sección 2, perfil del toolkit **11.x-10.x**.  
• **No** tiene ese campo (Recalbox 9.x, y también 10.0.x) → sección 3, perfil **9.x**.  
• Sus logotipos ya están en el campo **imagen** → sección 4, perfil **legacy**.  
  
El número de versión aparece al pie del menú.  
*Las capturas muestran un menú de Recalbox en francés.*

## 2. Con « SELECT LOGO TYPE » (perfil 11.x-10.x)

![2. Con « SELECT LOGO TYPE » (perfil 11.x-10.x)](img/scraper-recalbox/es/v10_logo.png)

Ponga **SELECT LOGO TYPE** en **CLEAR** (recuadro rojo).  
No use « Seleccionar el tipo de imagen » (punteado) para esto: sirve para la imagen principal, no para el logotipo.  
  
Los logotipos van a `media/wheels/` de cada sistema (etiqueta `<logo>` del `gamelist.xml`).

## 3. Sin ese campo (perfil 9.x)

![3. Sin ese campo (perfil 9.x)](img/scraper-recalbox/es/v9_marquee.png)

Ponga **Seleccionar el tipo de miniatura** en **MARQUEE** (recuadro rojo), y no el « tipo de imagen » (punteado).  
  
Los logotipos van a `media/thumbnails/` (etiqueta `<thumbnail>`).

## 4. Logotipos en el campo imagen (perfil legacy)

![4. Logotipos en el campo imagen (perfil legacy)](img/scraper-recalbox/es/v9_image_type.png)

**Seleccionar el tipo de imagen** en **logotipo recortado** (LOGO DÉTOURÉ) o **MARQUEE**: carpeta `media/images/`, etiqueta `<image>`.  
Úselo solo si sus logotipos están realmente ahí; si no, prefiera el perfil **9.x**.

## 5. Lanzarlo y pasar al toolkit

![5. Lanzarlo y pasar al toolkit](img/scraper-recalbox/es/05_lancer.png)

**1.** En **SISTEMAS**, elija los sistemas.  
**2.** Si esos juegos ya se procesaron con otro ajuste, revise el **FILTRO**: « solo sin scrape » los ignoraría.  
**3.** **HACER SCRAPE AHORA** → **LANZAR**, y espere a que termine.  
**4.** Toolkit → pestaña **Instalación** → **Comenzar la instalación**: elija el **mismo** perfil de versión de Recalbox y su carpeta de juegos.  
  
El botón **« ¿Cómo hacer el scrape? »** del toolkit muestra estas capturas. **Limpiar carpetas antes del scrape** borra las imágenes antiguas del perfil elegido (ni ROMs ni `gamelist.xml`): no se puede deshacer.

## Preguntas frecuentes

**El DMD muestra una carátula o captura en lugar del logotipo**

El perfil del toolkit no corresponde al campo procesado. Vuelva a la sección 1 y relance el **Modo 1**.

**El toolkit dice que casi no encontró logotipos**

O el selector de versión está mal, o aún no se ha hecho el scrape. Si continúa, los juegos sin logotipo reciben una tarjeta de texto con su nombre.

**¿Cómo compruebo lo que se ha procesado?**

El **Modo 8** (pestaña Avanzado) lista lo que existe realmente por sistema y juego.

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
