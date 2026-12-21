# 45. 🆘 Solicitud de soporte desde el toolkit

[🇬🇧 English](support-request.md) · [🇫🇷 Français](support-request.fr.md) · **🇪🇸 Español**

> ¿Un problema? En la pestaña **Diagnóstico** del toolkit, pulse **Solicitud de soporte**: el bot **crea su post de soporte** en este servidor con sus versiones (firmware, toolkit, Recalbox) ya adjuntas y le envía el enlace por mensaje privado. **El post es público**; el informe completo (registros) solo lo ve el equipo.

## 1. Emparejar el toolkit (una vez)

**1.** En Discord, escriba `/dmdlink`: el bot le da un **código de emparejamiento** (solo usted lo ve).  
**2.** Toolkit → pestaña **Diagnóstico** → bloque **Discord** → pegue el código.  
Mantenga el código en privado: `/dmdlink reset:True` genera uno nuevo si hace falta.

## 2. Enviar la solicitud

**1.** Toolkit → **Diagnóstico** → **Solicitud de soporte**.  
**2.** Ponga un **título** corto (p. ej. « Pantalla negra tras actualizar ») y describa el problema: qué hacía, qué esperaba, qué ocurre.  
**3.** Pulse **Enviar**: equivale a su consentimiento, el bot crea el post **sin volver a preguntar** y le avisa por mensaje privado. El toolkit adjunta solo sus versiones y, si la capturó, su traza serie.  
Las direcciones IP/MAC y las contraseñas se **eliminan** del texto antes de publicar.

## 3. Su post de soporte

• Se crea en **#support-fr** o **#support-en** según su idioma, con **etiquetas** automáticas (hardware ESP32 / Raspberry Pi, temas citados).  
• El mensaje **fijado 📌** recuerda sus versiones detectadas (firmware, toolkit, Recalbox): el equipo las encuentra con un clic.  
• El título lleva un punto: **🔴** = esperamos su respuesta, **🟢** = el equipo respondió. Cambia solo.  
• Un nuevo envío sobre **el mismo asunto** completa este post en lugar de crear otro (y actualiza lo fijado).  
• Puede responder, añadir una foto o un archivo.

## 4. Una vez resuelto

Escriba **`/solved`** en el post: pasa a **Solved** y se archiva. El informe adjunto, reservado al equipo, se **borra**. ¿Vuelve el problema? Responda en el post archivado o pida al equipo que lo reabra.

## Preguntas frecuentes

**¿Mi post es público?**

Sí: todos pueden leerlo y ayudar. Solo el **informe completo** y los registros adjuntos son del equipo, se guardan **90 días** como máximo (se borran al marcar « Solved »).

**El botón dice « solo para el equipo » y no aparece ningún post**

Su toolkit es demasiado antiguo: las versiones **245123 y anteriores** solo envían un informe privado. Actualícelo y vuelva a enviar la solicitud.

**« Código de emparejamiento no válido » o no pasa nada**

Vuelva a escribir `/dmdlink` para ver su código (o `reset:True` para uno nuevo) y péguelo en el bloque **Discord** de la pestaña Diagnóstico, sin espacios alrededor.

**Prefiero escribirlo a mano, sin el toolkit**

Es posible: cree un post en #support-fr / #support-en indicando sus versiones (firmware, toolkit, Recalbox) y adjunte un log (ficha « Usar /diag »). Pero la solicitud desde el toolkit es más rápida para el equipo: todo va ya adjunto.

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
