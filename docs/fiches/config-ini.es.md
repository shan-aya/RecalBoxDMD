# 31. 📄 config.ini: los ajustes en la tarjeta SD

[🇬🇧 English](config-ini.md) · [🇫🇷 Français](config-ini.fr.md) · **🇪🇸 Español**

> Todos los ajustes del DMD están en un archivo de texto, **`config.ini`**, en la raíz de la tarjeta microSD. Es legible y está comentado (firmware 4.31 o superior).

## Editarlo a mano

Apague el DMD, ponga la tarjeta en el PC, abra `config.ini` con el Bloc de notas, vuelva a poner la tarjeta y encienda.  
• Una línea que empieza por `#` es un comentario.  
• `1` = activado, `0` = desactivado.  
• No use `#` ni `;` en un valor, contraseña Wi-Fi incluida: el resto se ignoraría.

## La página web reescribe el archivo

Cada vez que guarda desde la página web, el archivo se **reescribe**: los valores se conservan, pero sus comentarios se sustituyen y las líneas que la página no conoce se borran.

## Preguntas frecuentes

**¿Puedo compartir mi config.ini?**

Tal cual no: contiene sus credenciales Wi-Fi. Bórrelas antes de enviarlo.

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
