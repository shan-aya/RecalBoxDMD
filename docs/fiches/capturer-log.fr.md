# 43. 🧾 Capturer le journal (log) du DMD

[🇬🇧 English](capturer-log.md) · **🇫🇷 Français** · [🇪🇸 Español](capturer-log.es.md)

> Le **journal série** raconte ce que fait le DMD : version, cause du dernier redémarrage, Wi-Fi, carte SD. C'est la pièce la plus utile pour le support.

## Avec le toolkit (ESP32 en USB)

**1.** Branchez l'ESP32 au PC avec un câble **données**.  
**2.** Toolkit → **Diagnostic** → **USB (série)** → **Connecter** (115200 bauds).  
**3.** Cliquez **Redémarrer la carte** pour voir la bannière de démarrage.  
**4.** Reproduisez le problème, puis bouton **TXT** → **Copier** et enregistrez dans un fichier `.txt`.

## Le dossier complet pour le support

**Exporter (.zip)** réunit le rapport (PC, ports USB, DMD, mesures), le journal série complet et les mesures. Les mots de passe sont masqués. Sur un **Raspberry Pi**, utilisez la mesure **Wi-Fi** du même onglet, puis exportez.

## L'envoyer

Sur Discord : `/diag` + le fichier `.txt` ou `.log` pour une analyse immédiate, puis joignez-le à votre post de support.

## Questions fréquentes

**Aucun port série**

Changez de câble (données), installez le pilote **CP2102** ou **CH340/CH341**, et fermez tout programme qui occupe déjà le port.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
