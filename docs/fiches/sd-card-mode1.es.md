# 6. 💾 Preparar la tarjeta SD con el Modo 1 del toolkit

[🇬🇧 English](sd-card-mode1.md) · [🇫🇷 Français](sd-card-mode1.fr.md) · **🇪🇸 Español**

> El **Modo 1** (pestaña **Instalación**) lo hace todo: lee sus juegos de Recalbox, convierte los logotipos al formato del DMD, construye los índices, instala los scripts del lado Recalbox y lo copia todo en la **tarjeta SD del DMD**. Es lo primero que hay que hacer, incluso antes de encender el DMD.

## Instalar el toolkit

Página **Releases** del proyecto: https://github.com/shan-aya/RecalBoxDMD/releases  
• **Instalador de Windows** (recomendado): `RecalBoxDMD_Toolkit_Setup.exe`.  
• **Portable**: `RecalBoxDMD_GUI.exe`, un solo archivo, sin instalación ni Python.  
Luego abra « RecalBoxDMD Toolkit ».

## Lanzar el Modo 1

![Lanzar el Modo 1](img/carte-sd-mode1/es/01_main.png)

**1.** En Recalbox, haga el **scrapeo** de sus juegos (ficha « Scrapear sus juegos »).  
**2.** Toolkit → pestaña **Instalación**: elija **Sin** o **Con una Recalbox** y después su aparato (**DMD ESP32** o **Raspberry Pi**).  
**3.** Pulse **Comenzar la instalación**.  
**4.** Responda a las preguntas en el panel: carpeta de juegos, sistemas, versión de Recalbox, Wi-Fi, tarjeta microSD…  
**5.** Inserte la tarjeta SD: al final, la copia se hace en el mismo panel.  
  
El Modo 1 encadena: extracción de gamelist → conversión raw565 → índices → imágenes de reserva → scripts de Recalbox → copia a la SD.

## El Wi-Fi también se configura aquí

El paso Wi-Fi del Modo 1 **escanea sus redes**, prueba la contraseña con una conexión real desde el PC y la escribe en `config.ini` **antes** de que la tarjeta entre en el DMD: el DMD se une a su red en el primer arranque, sin pasar por su portal de configuración.

## Qué contiene la tarjeta

Tarjeta en **FAT32** (ESP32):  
• `config.ini` en la raíz  
• `systems/<sistema>/`: un `.raw565` por juego (+ `.raw565pack`/`.meta` para los animados) y `_defaults/` (imágenes de reserva)  
• `gifs/`: las listas de espera · `playlists/`  
• `games_cache.bin` y `systems_cache.dat`: los índices  
Tamaño: deje margen, un logo animado pesa ~8 KB por imagen.

## Preguntas frecuentes

**No se detecta ninguna unidad extraíble**

Compruebe que la tarjeta aparece en el Explorador de Windows. El aparato elegido en el toolkit (ESP32 o Raspberry Pi) debe coincidir con su tarjeta.

**El DMD muestra la imagen equivocada (carátula en lugar del logo)**

Compruebe la **versión de Recalbox** elegida y vuelva a scrapear como indica « ¿Cómo scrapear? ». El **Modo 8** (pestaña Avanzado) lista lo que existe realmente por sistema y juego.

**Imagen lenta o pantalla negra entre juegos**

Confirme que el **Modo 1** terminó. Si su tarjeta es rápida, puede subir el umbral de sistema lento (pestaña Ajustes).

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
