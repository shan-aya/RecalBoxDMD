# Brouillon : section « Dalle LED » pour docs/fiches/config-ini.{fr,md,es}.md

NON PUBLIE. A coller dans les fiches de la branche `main` (section 3, apres « Info, langue, luminosite »)
SEULEMENT quand le firmware 4.46 (stable) / 4.53 (alpha) est publie : un push de fiche declenche l'annonce
Discord par le bot. Les clés ne marchent qu'à partir de ce firmware. Non teste sur dalle a balayage 1/8.

Cas reel confirme (forum, 2026-12-23) : dalles P2.5 64x32 achetees il y a ~8 ans, image etalee, couleurs
correctes -> `panel_clkphase=1` SEUL corrige. `panel_driver=fm6126a` seul degrade l'image.

---------------------------------------------------------------------------------------------------

## FR

### Dalle LED (image étirée, mélangée ou rayée)

À essayer seulement si les **couleurs et l'animation sont bonnes mais l'image est étirée, mélangée ou rayée**.
Le DMD ne peut pas deviner sa dalle : on change **un seul réglage à la fois** et on garde celui qui donne un motif net.

1. Ajoutez `panel_test=1` : un motif de test (cadre, diagonales, coins rouge / vert / bleu / blanc) s'affiche 12 secondes au démarrage. Cette ligne se remet à `0` toute seule.
2. Essayez **`panel_clkphase=1`** en premier : c'est le réglage qui a corrigé des dalles P2.5 anciennes à l'image étirée.
3. Sinon, essayez les autres réglages, toujours un à la fois.

| Clé | Valeurs | Rôle |
|---|---|---|
| `panel_clkphase` | `0` (défaut), `1` | Phase de l'horloge. `1` corrige l'image étirée de certaines dalles anciennes |
| `panel_scan` | `1_16` (défaut), `1_8`, `1_8_alt` | Balayage de la dalle (`1_8` pour les dalles « 8S ») |
| `panel_driver` | `shiftreg` (défaut), `fm6124`, `fm6126a`, `icn2038s`, `mbi5124`, `dp3246` | Puce de colonnes |
| `panel_line_decoder` | `138` (défaut), `595`, `sm5266p` | Décodeur de lignes |
| `panel_i2s_mhz` | `10` (défaut), `8`, `16`, `20` | Vitesse de l'affichage |
| `panel_test` | `0`, `1` | Motif de test au prochain démarrage |

Garde-fou : si le DMD redémarre 3 fois d'affilée sans tenir 30 secondes avec un réglage non standard, il revient seul au profil standard. Le toolkit (Mode 21, onglet Avancé) permet aussi d'essayer ces profils par Wi-Fi.

## EN

### LED panel (stretched, scrambled or streaked image)

Only try this if **colours and animation are correct but the image is stretched, scrambled or streaked**.
The DMD cannot detect its panel: change **one setting at a time** and keep the one that gives a clean pattern.

1. Add `panel_test=1`: a test pattern (frame, diagonals, red / green / blue / white corners) shows for 12 seconds at boot. The line resets itself to `0`.
2. Try **`panel_clkphase=1`** first: it fixed older P2.5 panels showing a stretched image.
3. Otherwise try the other settings, still one at a time.

| Key | Values | Role |
|---|---|---|
| `panel_clkphase` | `0` (default), `1` | Clock phase. `1` fixes the stretched image of some older panels |
| `panel_scan` | `1_16` (default), `1_8`, `1_8_alt` | Panel scan (`1_8` for "8S" panels) |
| `panel_driver` | `shiftreg` (default), `fm6124`, `fm6126a`, `icn2038s`, `mbi5124`, `dp3246` | Column chip |
| `panel_line_decoder` | `138` (default), `595`, `sm5266p` | Row decoder |
| `panel_i2s_mhz` | `10` (default), `8`, `16`, `20` | Display speed |
| `panel_test` | `0`, `1` | Test pattern at next boot |

Safety: if the DMD restarts 3 times in a row without lasting 30 seconds with a non-standard setting, it goes back to the standard profile by itself. The toolkit (Mode 21, Advanced tab) can also try these profiles over Wi-Fi.

## ES

### Panel LED (imagen estirada, mezclada o rayada)

Pruebe esto solo si los **colores y la animación son correctos pero la imagen sale estirada, mezclada o rayada**.
El DMD no puede detectar su panel: cambie **un solo ajuste cada vez** y conserve el que dé un patrón limpio.

1. Añada `panel_test=1`: un patrón de prueba (marco, diagonales, esquinas roja / verde / azul / blanca) se muestra 12 segundos al arrancar. La línea vuelve sola a `0`.
2. Pruebe **`panel_clkphase=1`** primero: corrigió paneles P2.5 antiguos con imagen estirada.
3. Si no, pruebe los demás ajustes, siempre uno cada vez.

| Clave | Valores | Función |
|---|---|---|
| `panel_clkphase` | `0` (por defecto), `1` | Fase del reloj. `1` corrige la imagen estirada de algunos paneles antiguos |
| `panel_scan` | `1_16` (por defecto), `1_8`, `1_8_alt` | Barrido del panel (`1_8` para paneles «8S») |
| `panel_driver` | `shiftreg` (por defecto), `fm6124`, `fm6126a`, `icn2038s`, `mbi5124`, `dp3246` | Chip de columnas |
| `panel_line_decoder` | `138` (por defecto), `595`, `sm5266p` | Decodificador de filas |
| `panel_i2s_mhz` | `10` (por defecto), `8`, `16`, `20` | Velocidad de la pantalla |
| `panel_test` | `0`, `1` | Patrón de prueba en el próximo arranque |

Protección: si el DMD se reinicia 3 veces seguidas sin aguantar 30 segundos con un ajuste no estándar, vuelve solo al perfil estándar. El toolkit (Modo 21, pestaña Avanzado) también permite probar estos perfiles por Wi-Fi.
