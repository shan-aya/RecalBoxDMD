# 45. 🆘 Solicitud de soporte desde el toolkit

[🇬🇧 English](support-request.md) · [🇫🇷 Français](support-request.fr.md) · **🇪🇸 Español**

> Desde la pestaña **Diagnóstico** del toolkit, **Solicitud de soporte** hace que el bot cree su publicación de soporte, con sus versiones (firmware, toolkit, Recalbox) ya adjuntas. Le envía el enlace por mensaje privado. **La publicación es pública**; el informe completo (registros) queda reservado al equipo.

▶️ **Ver el vídeo**: <https://youtu.be/5nCNKx1bQX8?t=138>

## 1 · Emparejar el toolkit (una sola vez)

![El bloque Discord y el botón Solicitud de soporte, en la parte inferior de la pestaña Diagnóstico](img/demande-support/es/diag_toolkit.png)

1. En Discord, escriba `/dmdlink`: el bot le da un **código de emparejamiento** (visible solo para usted).
2. Toolkit → pestaña **Diagnóstico** → bloque **Discord** (barra inferior) → pegue el código en **Código de emparejamiento**. No se envía nada sin su clic.

Guárdelo para usted: `/dmdlink reset:True` genera uno nuevo si hace falta.

## 2 · Enviar la solicitud

1. Toolkit → **Diagnóstico** → **Solicitud de soporte**.
2. En la ventana que se abre, ponga un **título** (de **8 a 90 caracteres**, se muestra un contador; el botón sigue bloqueado por debajo de 8) y una **descripción** de **900 caracteres como máximo**: qué hacía, qué ocurrió, qué esperaba, desde cuándo. No escriba ninguna contraseña.
3. La ventana recuerda que la publicación será **pública** (título, descripción y versiones) y muestra en directo **lo que se enviará**, con las direcciones IP, las direcciones MAC y el nombre del Wi-Fi **retirados**. El adjunto es **diagnostic.zip** (informe + registro serie) con su tamaño.
4. **Enviar** (o **Cancelar**): el bot crea la publicación y le avisa por mensaje privado. Si el envío falla, su texto se **conserva** en la ventana.

Dos envíos deben estar separados por al menos **30 segundos**.

> La línea **«No detectado: …»** le dice lo que el toolkit no pudo leer (dirección del DMD vacía, DMD inaccesible, **Recalbox inaccesible: no se lee su versión**). Encienda la Recalbox antes de enviar: el equipo necesita su versión.

Las direcciones IP, MAC y las posibles contraseñas se **retiran** del texto antes de publicar.

## 3 · Su publicación de soporte

- Creada en **#support-fr** o **#support-en** según su idioma, con **etiquetas** automáticas (hardware, temas mencionados).
- El mensaje **fijado 📌** recuerda sus versiones detectadas.
- El título lleva un punto: **🔴** = se espera su respuesta, **🟢** = el equipo ha respondido. Cambia solo.
- Un nuevo envío sobre **el mismo asunto** completa esta publicación en lugar de crear otra.
- Puede responder en ella, añadir una foto o un archivo.

## 4 · Una vez resuelto

Escriba **`/solved`** en la publicación: pasa a **Solved** y se archiva. El informe adjunto, reservado al equipo, se **borra** entonces. ¿Vuelve el problema? Responda en la publicación archivada o pida que se reabra.

## 5 · ¿No funciona?

### ¿Es pública mi publicación?

Sí: todos pueden leerla y ayudarle. Solo el **informe completo** y los registros adjuntos son del equipo, y se conservan **90 días** como máximo (se borran en cuanto se marca como Solved).

### El toolkit dice que es «demasiado antiguo para el envío»

Actualice el toolkit (guía «Canal estable o alfa» para el canal correcto) y vuelva a enviar la solicitud.

### «Código de emparejamiento no válido»

El mensaje es «Código de emparejamiento no válido». Vuelva a escribir `/dmdlink` para ver su código (o `reset:True` para crear uno nuevo), péguelo en el bloque **Discord** de la pestaña Diagnóstico, sin espacios alrededor.

### Prefiero escribir a mano

Cree una publicación en #support-fr o #support-en con sus versiones y un registro (guía «Usar /diag»). La solicitud desde el toolkit sigue siendo más rápida para el equipo.
