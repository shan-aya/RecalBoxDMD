# 39. 📶 La página Wi-Fi del DMD, campo por campo

[🇬🇧 English](page-wifi.md) · [🇫🇷 Français](page-wifi.fr.md) · **🇪🇸 Español**

> La página **Wi-Fi** de la página web configura la conexión del DMD a su router y **la dirección de la(s) Recalbox** que debe seguir. Esta guía detalla cada campo. Para *conectar* un DMD nuevo, o la red de rescate, vea la guía «Conectar el DMD al Wi-Fi».

*Capturas de la versión **stable**. Las direcciones y la contraseña que se ven son valores ficticios: las suyas serán distintas.*

<a name="ch1"></a>

## 1 · El bloque Wi-Fi

![El bloque Wi-Fi, IP estática marcada](img/page-wifi/es/wifi_bloc_wifi.png)

| Campo | Función |
|---|---|
| **Activado** | Wi-Fi encendido o apagado. Déjelo **marcado**: desmarcado, el DMD se queda sin red (sin página web, sin Recalbox). |
| **Red** | Lista de las redes de **2,4 GHz** que ve el DMD (el ESP32 solo usa 2,4 GHz). La lista se llena tras un escaneo de unos segundos; «Seleccione» = ninguna elección. |
| **Contraseña** | La del router. Vuelva a escribirla si cambia de red. |
| **IP estática** | Casilla **desmarcada por defecto**: el DMD recibe su dirección del router (DHCP). |
| **IP fija / Puerta de enlace / Máscara / DNS 1 / DNS 2** | Visibles cuando IP estática está marcada. Normalmente: una dirección libre de su red, puerta de enlace = la dirección del router, máscara `255.255.255.0`, DNS = el router. DNS 2 es opcional. |

⚠️ **No marque IP estática** si su router ya reserva una dirección fija para el DMD (reserva DHCP): el DHCP normal basta. Una IP, puerta de enlace o máscara erróneas pueden dejar el DMD **inaccesible**; en ese caso, el **modo Wi-Fi de rescate** (red *RecalBox-DMD-Config*, botón físico o script) permite reconfigurarlo.

Elija **un solo** método para conservar la misma dirección: reserva DHCP **o** IP estática, no las dos.

<a name="ch2"></a>

## 2 · El bloque MQTT/UDP: dónde está la Recalbox

![El bloque MQTT/UDP](img/page-wifi/es/wifi_bloc_mqtt.png)

Por aquí el DMD recibe lo que hace la Recalbox (juego lanzado, puntuaciones, alertas).

- **IP Recalbox (una o varias, separadas por comas)**: la dirección de su Recalbox, por ejemplo `192.168.1.20`. Puede indicar **hasta 4** (varias Recalbox para un mismo DMD). Si se deja vacío, el campo se rellena solo si la Recalbox responde al nombre «recalbox» en su red.
- **Recalbox destino**: *Automática (la primera accesible)* o el número 1 a 4 de la dirección que **este** DMD debe seguir. Bajo la lista, «**Recalbox activa: …**» indica la dirección que se sigue en ese momento.

Un caso típico para «Recalbox destino»: dos Recalbox en la red y dos DMD, cada uno unido a su Recalbox (vea la guía «Varias Recalbox, varios DMD»).

<a name="ch3"></a>

## 3 · Los botones

![Los cuatro botones](img/page-wifi/es/wifi_boutons.png)

- **Guardar**: conserva los ajustes. Un cambio de red o de IP solo se aplica al **reiniciar**.
- **Guardar y reiniciar**: el más útil aquí: guarda, reinicia y el DMD se reconecta con los nuevos ajustes.
- **Reiniciar**: reinicia sin guardar.
- **Reanudar DMD**: sale del modo «configuración» (vea la guía «La página web del DMD»).

Tras un reinicio, espere unos segundos: el DMD muestra **WIFI OK** y luego su dirección. Si la dirección ha cambiado (paso a IP estática), vuelva a abrir la página en la nueva dirección.

<a name="ch4"></a>

## 4 · ¿No funciona?

### Tras guardar, la página ya no responde
Es normal si la dirección ha cambiado. Busque la nueva (la muestra el DMD, o la lista del router). Si el DMD sigue inaccesible tras una IP estática, vuelva a lanzar el **modo Wi-Fi de rescate** y empiece de nuevo con DHCP.

### «Recalbox activa» sigue vacío o no es la correcta
Compruebe la dirección escrita, que la Recalbox esté encendida y que los scripts del **Modo 9** estén instalados; pruebe con la página **Diagnóstico** (guía siguiente).

### Mi red no aparece en la lista
Es solo de 5 GHz: active los 2,4 GHz en el router.

→ Para ir más lejos: guías «Conectar el DMD al Wi-Fi», «La página Diagnóstico», «Varias Recalbox, varios DMD».
