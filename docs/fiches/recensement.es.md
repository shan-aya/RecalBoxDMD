# 34. 📊 El censo anónimo de los DMD

[🇬🇧 English](recensement.md) · [🇫🇷 Français](recensement.fr.md) · **🇪🇸 Español**

> Para saber cuántos DMD funcionan y con qué versiones, cada DMD envía una **señal anónima** muy corta. Puede desactivarla.

## Qué se envía

Un **identificador cifrado** (una huella calculada a partir del chip, nunca la dirección MAC), la plataforma (ESP32 o Pi), la versión y el canal (estable o alfa). Ni nombre, ni dirección IP guardada, ni vínculo con su cuenta de Discord.

## Cuándo

Solo cuando cambia la versión o el canal, o una vez cada 30 días. Nunca durante una partida. Integrado en el ESP32 desde el firmware 4.32; para un DMD más antiguo, el toolkit puede contarlo en su lugar.

## Desactivarlo

En `config.ini` de la tarjeta SD: `anon_stats=0` y reinicie el DMD. Ya no se envía nada.

## Preguntas frecuentes

**¿Es obligatorio?**

No: con `anon_stats=0` el DMD funciona exactamente igual.

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
