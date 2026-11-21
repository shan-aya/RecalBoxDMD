// fw_channel.h -- CANAL DU BUILD (stable / alpha), VERROUILLE A LA COMPILATION : ce n'est pas un reglage de l'utilisateur.
// v428 - 2026-11-18 - Creation. Un build « alpha » (compile avec -DFW_ALPHA=1) lit son manifeste, son binaire (OTA), ses animations de demarrage et
// ses ressources sur la branche `alpha` du depot public ; un build stable (defaut, FW_ALPHA absent ou 0) sur `main` : adresses STRICTEMENT inchangees.
// La web config lit le canal dans GET /load (fw_channel) pour interroger le bon manifeste et proposer le bon installateur USB.
// Compiler un build alpha : compile.ps1 -Channel alpha  (ou  --build-property compiler.cpp.extra_flags=-DFW_ALPHA=1).
#pragma once

#ifndef FW_ALPHA
#define FW_ALPHA 0
#endif

// FW_INSTALL_URL / FW_RELEASES_URL : liens proposes par la web config (installateur USB, page des releases du canal) ; la page les recoit via GET /load
// (fw_mu / fw_iu / fw_ru) : AUCUNE adresse de canal n'est ecrite dans la page elle-meme (budget de poids des pages, voir tools/gen_web_config_gz.py).
// Titre affiche sur la dalle : « STABLE v4.28 » (stable) / « ALPHA v4.28 » en rouge (alpha) ; FW_VER_PREFIX : ecran d'infos du bouton (« ALPHA v4.28 -52dBm »).
// (avant la v428 le titre etait « RawEdition v4.27 » : decision utilisateur du 18/11 : le canal est la premiere information du titre.)
#if FW_ALPHA
#define FW_EDITION       "ALPHA"
#define FW_VER_PREFIX    "ALPHA "
#define FW_TITLE_R       255
#define FW_TITLE_G       70
#define FW_TITLE_B       70
#else
#define FW_EDITION       "STABLE"
#define FW_VER_PREFIX    "STABLE "
#define FW_TITLE_R       235
#define FW_TITLE_G       235
#define FW_TITLE_B       235
#endif

// DEUX JEUX D'ADRESSES FIXES (aucune adresse fournie par un client) : le build utilise le sien par defaut ; un CHANGEMENT DE CANAL demande depuis la web config
// (/ota/start?chan=alpha|stable, config.ini ota_chan=) bascule UNE SEULE mise a jour sur l'autre jeu (ota_update.h : otaBranch(), otaManifestUrl()).
#define FW_BRANCH_STABLE    "main"
#define FW_BRANCH_ALPHA     "alpha"
#define FW_MANIFEST_STABLE  "https://shan-aya.github.io/RecalBoxDMD/install/manifest.json"
#define FW_MANIFEST_ALPHA   "https://raw.githubusercontent.com/shan-aya/RecalBoxDMD/alpha/docs/install/manifest.json"

#if FW_ALPHA
#define FW_CHANNEL       "alpha"
#define FW_BRANCH        "alpha"
#define FW_MANIFEST_URL  "https://raw.githubusercontent.com/shan-aya/RecalBoxDMD/alpha/docs/install/manifest.json"
#define FW_INSTALL_URL   "https://shan-aya.github.io/RecalBoxDMD/install-alpha/"
#define FW_RELEASES_URL  "https://github.com/shan-aya/RecalBoxDMD/releases?q=prerelease%3Atrue"   /* pre-releases seulement (filtre GitHub verifie) */
#else
#define FW_CHANNEL       "stable"
#define FW_BRANCH        "main"
#define FW_MANIFEST_URL  "https://shan-aya.github.io/RecalBoxDMD/install/manifest.json"
#define FW_INSTALL_URL   "https://shan-aya.github.io/RecalBoxDMD/install/"
#define FW_RELEASES_URL  "https://github.com/shan-aya/RecalBoxDMD/releases/latest"
#endif

// MARQUEUR DE CANAL DANS LE BINAIRE (« RBDMD_CHAN=stable; » / « RBDMD_CHAN=alpha; ») : le workflow sync-installer-version REFUSE un binaire dont le canal ne correspond
// pas a la branche (un build alpha ne doit jamais etre publie sur main, ni un build stable sur alpha). `used` : conserve par l'editeur de liens meme sans reference.
static const char FW_CHANNEL_MARKER[] __attribute__((used)) = "RBDMD_CHAN=" FW_CHANNEL ";";
