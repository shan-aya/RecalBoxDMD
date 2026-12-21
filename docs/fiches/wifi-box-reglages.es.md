# 38. 📡 Ajustes Wi-Fi del router: lo que admite el DMD, opciones que desactivar

[🇬🇧 English](wifi-box-reglages.md) · [🇫🇷 Français](wifi-box-reglages.fr.md) · **🇪🇸 Español**

> El DMD (ESP32) es un aparato pequeño: **una sola antena, Wi-Fi solo de 2,4 GHz, 802.11 b/g/n**. En la gran mayoría de los casos, los ajustes por defecto del router sirven. Esta guía es para cuando la **página web carga mal aunque la señal y el ping sean buenos**. Las opciones avanzadas son **pistas que probar una a una**, no causas confirmadas.

## 1 · Lo que acepta el DMD

![La página Wi-Fi del DMD (valores de ejemplo)](img/wifi-dmd/es/wifi_page.png)

- **Solo banda de 2,4 GHz** (sin 5 GHz, sin Wi-Fi 6).
- **WPA2-PSK (AES)**. Una red **WPA2/WPA3 mixta** sirve (el DMD se conecta en WPA2). **Solo WPA3**: no probado.
- **Rechazados**: red abierta, WEP, solo WPA (TKIP), WPA2-Enterprise, portal cautivo.
- El DMD elige el punto de acceso con la **mejor señal** entre los que llevan el nombre de su red.

## 2 · Ajustes básicos del router (2,4 GHz)

- **Separe el 2,4 GHz y el 5 GHz** (dos nombres de red) y conecte el DMD al 2,4 GHz.
- **Ancho de banda: 20 MHz** (no 40 MHz).
- **Canal fijo y poco saturado** (1, 6 u 11 no se solapan; otro canal limpio también sirve). Evite un canal secundario.
- **Modo 802.11n activado**; desactive el Wi-Fi 6 en el 2,4 GHz si el router lo ofrece.
- En caso de duda: **solo WPA2 (AES)**.
- Sin **aislamiento de clientes**; si filtra por dirección MAC, autorice el DMD.
- Dele una **IP fija** (guía «Wi-Fi»).

## 3 · Opciones avanzadas que desactivar, una a una

En una **Freebox**: *Ajustes de la Freebox → Wi-Fi → tarjeta 2,4 GHz → Modificar → ajustes avanzados*. En otro router, busque estos nombres en la configuración avanzada del Wi-Fi. Pruébelas **solo si la página web carga mal**.

1. **shortgi20 / shortgi40** (intervalo de guarda corto): **desmarque**. Es la pista principal, aún en verificación.
2. **tx_stbc / rx_stbc**: desmarque o ponga a 0 si la primera pista no cambió nada.
3. **greenfield, ldpc**: déjelos **desmarcados**.
4. **smps, delayed_ba, psmp, lsig_txop_prot, max_amsdu_7935**: no hace falta tocarlos.

## 4 · Cómo probar sin perderse

1. **Un solo ajuste a la vez** y después **reinicie el DMD**.
2. **Una sola pestaña**: escriba `http://` + la IP del DMD + `/config/widgets`.
3. **Cárguela 20 veces** (esperando cada vez) y anote **cuántas se muestran a la primera**. Compare antes y después.
4. Si nada cambia, **vuelva a poner el valor original** y pase al siguiente.
5. **Comunique el resultado** en el canal de soporte: es lo que confirma o no estas pistas.

## 5 · Probar sin el router: el punto de acceso de rescate

El DMD puede crear su propio Wi-Fi **`RecalBox-DMD-Config`** durante **3 minutos** (duración leída en el firmware 4.45). Con **Recalbox 10**, lance el script manual **DMD WiFi Recovery** (Menú principal → Ajustes avanzados → Scripts de usuario). Conecte un teléfono a ese Wi-Fi y abra `http://192.168.4.1/config/widgets`. El DMD vuelve solo a su Wi-Fi pasados 3 minutos. Si las páginas cargan bien aquí pero no a través del router, el problema es del router.

## 6 · Preguntas frecuentes

### ¿Qué canal Wi-Fi elegir?

Un canal **fijo y poco saturado**. En las pruebas realizadas hasta hoy, **cambiar de canal no resolvió** una página que cargaba mal.

### El ping es bueno pero la página se queda azul

El ping solo usa paquetes muy pequeños; una página web pide muchos más. Una sola pestaña, sin recargas en ráfaga (guía «La página web es lenta») y después las pistas anteriores una a una.
