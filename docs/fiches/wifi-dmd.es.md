# 7. 📶 Conectar el DMD al Wi-Fi y encontrar su dirección

[🇬🇧 English](wifi-dmd.md) · [🇫🇷 Français](wifi-dmd.fr.md) · **🇪🇸 Español**

> El Wi-Fi sirve para abrir la página web del DMD, para recibir lo que hace la Recalbox y para actualizar. El ESP32 solo usa los **2,4 GHz**. En una Raspberry Pi, el Wi-Fi se elige cuando el toolkit escribe la tarjeta.

▶️ **Ver el vídeo**: <https://youtu.be/vPMAR-cS9hI?t=23>

<a name="ch1"></a>

## 1 · Configurar el Wi-Fi con el toolkit (lo más sencillo)

![La pregunta de Wi-Fi de la instalación guiada](img/wifi-dmd/es/wifi_toolkit.png)

Durante la instalación guiada, en la pregunta **Wi-Fi del DMD**:

1. Elija su red de **2,4 GHz** (**Actualizar** si no aparece).
2. Escriba la contraseña.
3. Pulse **Verificar** y luego **Continuar**.

El ajuste se escribe en la tarjeta: el DMD se conecta desde el primer arranque.

<a name="ch2"></a>

## 2 · O mediante la red de rescate del DMD

El DMD crea su propia red, **RecalBox-DMD-Config** (sin contraseña), en estos casos:

- **no hay ninguna red guardada**: tarjeta nueva, `config.ini` ausente o ilegible, nombre de red vacío;
- una contraseña incorrecta (o una red que no se encuentra) **mientras la configuración no se haya guardado nunca** desde la página web;
- usted pide el **modo Wi-Fi de rescate**, que dura 3 minutos: el script «DMD WiFi Recovery», el botón físico (pulsación muy larga) o una línea `force_ap_recovery=1` en `config.ini`.

1. Con un teléfono, conéctese a **RecalBox-DMD-Config**.
2. Abra **http://192.168.4.1** (el DMD muestra alternativamente el nombre de la red y esta dirección).
3. Elija su red (o escriba su nombre), la contraseña y luego **Guardar y reiniciar**.

![La página de configuración Wi-Fi de la red de rescate](img/wifi-dmd/es/page_secours.png)

Esta página ofrece la **Red WiFi** (una lista, con **Escanear redes**, o el nombre escrito a mano), la **Contraseña** (el ojo la muestra) y una **IP estática** opcional: si la deja vacía, el DMD toma una dirección automática (DHCP).

⚠️ **Contraseña incorrecta: todo depende del momento.**

- **Primera configuración** (tarjeta recién preparada): el DMD abre su red de rescate, vuelva a escribir la contraseña.
- **DMD ya configurado** (por ejemplo, tras cambiar la contraseña en el router): no abre esta red por sí solo y sigue intentándolo. Rehaga el Wi-Fi con el toolkit, o inicie el modo de rescate con el botón o la línea `force_ap_recovery=1` (el script de la Recalbox no puede alcanzar un DMD que está fuera de la red).

<a name="ch3"></a>

## 3 · Encontrar la dirección del DMD

- Al arrancar, el DMD muestra **WIFI OK** seguido de su dirección (salvo si **Arranque silencioso** está marcado).
- La lista de dispositivos de su router también la da.
- El toolkit encuentra el DMD por sí solo en la red.

Escriba esta dirección en un navegador: se abre la página web del DMD.

<a name="ch4"></a>

## 4 · La página Wi-Fi

![La página Wi-Fi de la página web](img/wifi-dmd/es/wifi_page.png)

- **Red** y **Contraseña**.
- **IP estática**: dirección, puerta de enlace, máscara de subred, DNS.
- **IP de Recalbox**: una o varias direcciones (4 como máximo), separadas por comas. Si la deja vacía, el campo se rellena solo si la Recalbox responde al nombre «recalbox» en su red.
- **Recalbox destino**: «Automático», o la que este DMD debe seguir.

<a name="ch5"></a>

## 5 · Mantener la misma dirección

Los scripts de la Recalbox encuentran el DMD por sí solos, pero una dirección estable sigue siendo útil para la página web, el **modo nativo** y los **scripts manuales**. **Solo uno** de los dos métodos:

- una **reserva DHCP** en el router (el más sencillo);
- una **IP estática** en el DMD.

⚠️ No use los dos: las direcciones entrarían en conflicto.

<a name="ch6"></a>

## 6 · Comprobar el enlace

![La página Diagnóstico](img/wifi-dmd/es/diag.png)

Una **pulsación corta del botón BOOT** del ESP32, o la página **🩺 Diagnóstico**, mide la señal Wi-Fi, la latencia y las pérdidas con la Recalbox. Una señal por encima de −67 dBm es buena; por debajo de −75 dBm, acerque el DMD al router.

<a name="ch7"></a>

## 7 · 🥧 En una Raspberry Pi

¿Tiene un ESP32? Pase a la siguiente parte.

- El Wi-Fi se introduce cuando el toolkit prepara la tarjeta (Modo 1). La página se abre después en la dirección que muestra el DMD, o en `http://rbpidmd.local/`.
- La red de rescate es la misma (**RecalBox-DMD-Config**, `192.168.4.1`): en el primer arranque sin conexión, o a petición durante 3 minutos (botón, script «DMD WiFi Recovery»).
- Una Pi ya configurada que pierde el Wi-Fi no abre esta red: vuelve a intentarlo sola.
- La Pi no tiene botón BOOT: para el diagnóstico, use la página **Diagnóstico** o el botón opcional.

<a name="ch8"></a>

## 8 · ¿No funciona?

### El DMD no se conecta

1. ¿La red es realmente de **2,4 GHz**?
2. Vuelva a escribir la contraseña: una errata es la causa más frecuente.
3. Pruebe otra tarjeta microSD: una tarjeta dañada no guarda el ajuste.

### La página web va lenta o no carga

Use **una sola pestaña**. Espere el error del navegador, reintente una vez y luego reinicie el DMD.
