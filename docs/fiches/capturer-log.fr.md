# 43. 🧾 Capturer le journal (log) du DMD

[🇬🇧 English](capturer-log.md) · **🇫🇷 Français** · [🇪🇸 Español](capturer-log.es.md)

> Le **journal série** raconte ce que fait le DMD : version, cause du dernier redémarrage, Wi-Fi, carte SD, mémoire. C'est la pièce la plus utile pour le support. Ce guide explique comment l'obtenir **proprement**, et surtout **quel fichier** envoyer.

▶️ **Voir la vidéo** : <https://youtu.be/VLx3GX1Rp_M?t=138>

## 1 · Avec le toolkit (ESP32 en USB)

![Le moniteur USB de l'onglet Diagnostic (adresse masquée)](img/capturer-log/fr/diag_usb_connecte.png)

Toolkit → onglet **Diagnostic**. Le **journal** est le cadre de droite.

1. Branchez l'ESP32 au PC avec un câble **données** (pas « charge seule »).
2. **Source** : choisissez **USB (série)**. L'autre choix, **Wi-Fi (événements)**, ne donne **pas** le journal brut : il reconstitue des événements (redémarrage, déconnexions Wi-Fi, mémoire…) à partir des mesures du DMD, car ni l'ESP32 ni le Pi n'exposent leur journal par le réseau.
3. **Port** : choisissez celui de la carte (ici « COM4 — Silicon Labs CP210x »). **Actualiser** relit la liste des ports. **Débit** : **115200** (valeur par défaut).
4. **Connecter**. Le message vert dit « Connecté à COM4 (115200 bauds) — **la carte n'est PAS redémarrée** » : le journal s'affiche à partir de maintenant, sans rien relancer. Le bouton devient **Déconnecter**.
5. **Redémarrer la carte** : à utiliser si vous voulez voir la **bannière de démarrage** (version du firmware, cause du dernier redémarrage). C'est le bon moment pour capturer un problème qui survient **au démarrage**.
6. Reproduisez le problème. **Effacer** vide l'affichage si besoin de repartir à zéro.

### Le filtre « Masquer les lignes contenant »

Le champ contient par défaut **`WIFIPS`** : certaines lignes (jusqu'à plusieurs milliers par seconde sur certains DMD) noieraient le journal, elles ne sont pas conservées. Le compteur à droite indique le nombre de lignes écartées (ici 32 223). Vous pouvez changer le mot-clé ou le vider.

## 2 · Obtenir le fichier à envoyer

C'est l'étape où l'on se trompe le plus souvent. Les boutons du bas du toolkit :

- **Afficher rapport : HTML / TXT** : ouvre le **rapport** de diagnostic (PC, ports USB, DMD, mesures). Ce n'est **pas** le journal brut.
- **Copier (bloc-notes)** : copie ce **rapport** dans le presse-papiers.
- **Exporter (.zip)** : écrit un dossier complet. **C'est celui-ci qu'il faut pour le support.** Le zip contient notamment :
  - `report.html` et `report.txt` : le rapport ;
  - **`serial_log.txt`** : le **journal série complet** ;
  - `wifi_samples.csv` : les mesures Wi-Fi en tableau ;
  - des fichiers de configuration du DMD et du réseau du PC (mots de passe masqués).

> **Pour `/diag` sur Discord**, ouvrez le zip et envoyez **`serial_log.txt`** : c'est lui que le bot sait lire (il y cherche les lignes de démarrage et de plantage). Le rapport seul ne suffit pas.

Si la version de la Recalbox n'a pas pu être lue, le toolkit vous le dit à l'export : allumez la Recalbox et exportez de nouveau, le support en a besoin.

## 3 · L'envoyer

- **Analyse immédiate** : sur Discord, `/diag` + `serial_log.txt` (guide « Utiliser /diag »).
- **Demande d'aide** : dans l'onglet Diagnostic, bloc **Discord** : tapez `/dmdlink` sur le serveur Discord pour obtenir un **code d'appairage**, saisissez-le, puis **Demande de support**. La fenêtre montre **exactement ce qui part** (adresses IP, adresses MAC et nom du Wi-Fi retirés), avec le zip en pièce jointe, et **rien n'est envoyé sans votre clic sur Envoyer**. Le post créé est **public** (titre, description, versions) ; le rapport détaillé n'est lisible que par l'équipe de support (guide « Demande de support »).

## 4 · Sur un Raspberry Pi

Le Pi n'expose pas de journal série brut par le réseau. Utilisez la **mesure Wi-Fi** du même onglet (**Détecter**, puis **Démarrer la mesure**), puis **Exporter (.zip)**.

## 5 · Aucun port série ?

La liste affiche « Aucun port série (branchez l'ESP32 en USB) » : changez de câble (**données**), installez le pilote **CP2102** ou **CH340/CH341**, et fermez tout programme qui occupe déjà le port. Le message « pyserial est absent » signifie que le module de lecture série n'est pas installé dans le Python utilisé par le toolkit.
