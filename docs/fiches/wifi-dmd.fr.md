# 7. 📶 Connecter le DMD au Wi-Fi et trouver son adresse

[🇬🇧 English](wifi-dmd.md) · **🇫🇷 Français** · [🇪🇸 Español](wifi-dmd.es.md)

> Le Wi-Fi sert à ouvrir la page web du DMD, à recevoir ce que fait la Recalbox et à mettre à jour. L'ESP32 n'utilise que le **2,4 GHz**. Sur Raspberry Pi, le Wi-Fi se choisit quand le toolkit écrit la carte.

▶️ **Voir la vidéo** : <https://youtu.be/wmyB_MD8Rkc?t=24>

<a name="ch1"></a>

## 1 · Régler le Wi-Fi avec le toolkit (le plus simple)

![La question Wi-Fi de l'installation guidée](img/wifi-dmd/fr/wifi_toolkit.png)

Pendant l'installation guidée, à la question **WiFi du DMD** :

1. Choisissez votre réseau **2,4 GHz** (**Actualiser** s'il n'apparaît pas).
2. Saisissez le mot de passe.
3. Cliquez **Vérifier**, puis **Continuer**.

Le réglage est écrit sur la carte : le DMD se connecte dès le premier démarrage.

<a name="ch2"></a>

## 2 · Ou par le réseau de secours du DMD

Le DMD crée son propre réseau **RecalBox-DMD-Config** (sans mot de passe) dans ces cas :

- **aucun réseau n'est enregistré** : carte neuve, `config.ini` absent ou illisible, nom de réseau vide ;
- un mauvais mot de passe (ou un réseau introuvable) **tant que la configuration n'a jamais été enregistrée** depuis la page web ;
- vous demandez le **mode Wi-Fi de secours**, qui dure 3 minutes : script « DMD WiFi Recovery », bouton physique (appui très long) ou ligne `force_ap_recovery=1` dans `config.ini`.

1. Avec un téléphone, rejoignez **RecalBox-DMD-Config**.
2. Ouvrez **http://192.168.4.1** (le DMD affiche en alternance le nom du réseau et cette adresse).
3. Choisissez votre réseau (ou tapez son nom), le mot de passe, puis **Sauvegarder & Redémarrer**.

![La page de configuration Wi-Fi du réseau de secours](img/wifi-dmd/fr/page_secours.png)

Cette page propose le **Réseau WiFi** (liste, avec **Scanner les réseaux**, ou saisie du nom à la main), le **Mot de passe** (l'œil l'affiche) et une **IP statique** facultative : laissée vide, le DMD prend une adresse automatique (DHCP).

⚠️ **Mauvais mot de passe : tout dépend du moment.**

- **Première configuration** (carte tout juste préparée) : le DMD ouvre son réseau de secours, ressaisissez le mot de passe.
- **DMD déjà configuré** (par exemple après un changement de mot de passe sur la box) : il n'ouvre pas ce réseau tout seul et continue d'essayer. Refaites le Wi-Fi avec le toolkit, ou lancez le mode de secours avec le bouton ou la ligne `force_ap_recovery=1` (le script de la Recalbox ne peut pas joindre un DMD hors réseau).

<a name="ch3"></a>

## 3 · Trouver l'adresse du DMD

- Au démarrage, le DMD affiche **WIFI OK** suivi de son adresse (sauf si **Démarrage silencieux** est coché).
- La liste des appareils de votre box la donne aussi.
- Le toolkit cherche le DMD tout seul sur le réseau.

Tapez cette adresse dans un navigateur : la page web du DMD s'ouvre.

<a name="ch4"></a>

## 4 · La page Wi-Fi

![La page Wi-Fi de la page web](img/wifi-dmd/fr/wifi_page.png)

- **Réseau** et **Mot de passe**.
- **IP statique** : adresse, passerelle, masque, DNS.
- **IP Recalbox** : une ou plusieurs adresses (4 au maximum), séparées par des virgules. Laissé vide, le champ se remplit tout seul si la Recalbox répond au nom « recalbox » sur votre réseau.
- **Recalbox cible** : « Automatique », ou celle que ce DMD doit suivre.

<a name="ch5"></a>

## 5 · Garder la même adresse

Les scripts Recalbox retrouvent le DMD tout seuls, mais une adresse stable reste utile pour la page web, le **mode natif** et les **scripts manuels**. **Une seule** des deux méthodes :

- **réservation DHCP** sur la box (la plus simple) ;
- **IP statique** dans le DMD.

⚠️ N'utilisez pas les deux : les adresses entrent en conflit.

<a name="ch6"></a>

## 6 · Vérifier la liaison

![La page Diagnostic](img/wifi-dmd/fr/diag.png)

Un **appui court sur le bouton BOOT** de l'ESP32, ou la page **🩺 Diagnostic**, mesure le signal Wi-Fi, la latence et les pertes avec la Recalbox. Un signal au-dessus de −67 dBm est bon ; en dessous de −75 dBm, rapprochez le DMD de la box.

<a name="ch7"></a>

## 7 · 🥧 Sur un Raspberry Pi

Vous avez un ESP32 ? Passez à la partie suivante.

- Le Wi-Fi se saisit quand le toolkit prépare la carte (Mode 1). La page s'ouvre ensuite à l'adresse affichée par le DMD, ou sur `http://rbpidmd.local/`.
- Le réseau de secours est le même (**RecalBox-DMD-Config**, `192.168.4.1`) : au premier démarrage sans connexion, ou à la demande pendant 3 minutes (bouton, script « DMD WiFi Recovery »).
- Un Pi déjà configuré dont le Wi-Fi tombe n'ouvre pas ce réseau : il réessaie tout seul.
- Le Pi n'a pas de bouton BOOT : pour le diagnostic, utilisez la page **Diagnostic** ou le bouton optionnel.

<a name="ch8"></a>

## 8 · Ça ne marche pas ?

### Le DMD ne se connecte pas

1. Réseau bien en **2,4 GHz** ?
2. Mot de passe retapé : la faute de frappe est la cause la plus fréquente.
3. Essayez une autre carte microSD : une carte abîmée n'enregistre pas le réglage.

### La page web est lente ou ne charge pas

Utilisez **un seul onglet**. Attendez l'erreur du navigateur, réessayez une fois, puis redémarrez le DMD.
