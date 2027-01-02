# 40. 🩺 La page Diagnostic : mesurer le Wi-Fi et la liaison Recalbox

[🇬🇧 English](page-diagnostic.md) · **🇫🇷 Français** · [🇪🇸 Español](page-diagnostic.es.md)

> La page **Diagnostic** montre en direct la qualité du Wi-Fi du DMD et de sa liaison avec la Recalbox, une mesure par seconde. Les mêmes chiffres s'affichent sur la dalle du DMD. Elle sert à savoir si un problème de logos ou de scores en retard vient du **Wi-Fi**, de la **Recalbox** ou du **réseau**, et à générer un **rapport** à joindre à une demande d'assistance.

▶️ **Voir la vidéo** : <https://youtu.be/VLx3GX1Rp_M?t=71>

*Captures en version **stable**. L'adresse et la borne visibles sont des valeurs factices.*

<a name="ch1"></a>

## 1 · Ouvrir la page et ce qu'elle déclenche

Page d'accueil du DMD → bouton **🩺 Diagnostic** (dans le menu, avec Réglages, Affichage, Playlist… Bouton), ou action « Diagnostic » d'un geste du bouton physique. Sur ESP32, un **appui court sur le bouton BOOT** lance aussi le diagnostic **sur la dalle**.

![En-tête de la page](img/page-diagnostic/fr/diag_haut.png)

Dès l'ouverture, le DMD passe en **mode diagnostic** : il affiche ses mesures sur la dalle et les envoie à la page (pastille verte « Mode diagnostic actif sur le DMD »). Le mode **s'arrête** quand vous quittez la page, changez d'onglet ou fermez le navigateur ; un appui sur le bouton BOOT l'arrête aussi. Gardez donc la page **ouverte et visible** pendant la mesure.

<a name="ch2"></a>

## 2 · Le bloc Wi-Fi

![Le bloc Wi-Fi](img/page-diagnostic/fr/diag_wifi.png)

| Valeur | Signification |
|---|---|
| **Signal** (dBm) et **Qualité** | Plus proche de 0 = meilleur. ≥ −55 excellent · −55 à −67 bon · −67 à −75 moyen (pertes possibles) · −75 à −82 faible · < −82 très faible, déconnexions probables. |
| **Réseau**, **Canal** | Le réseau rejoint et son canal. En 2,4 GHz, les canaux 1, 6 et 11 ne se chevauchent pas. Un canal encombré augmente les pertes : changez le canal de la box. |
| **Point d'accès** | L'adresse de la borne rejointe. |
| **IP du DMD / passerelle** | Les adresses du DMD et de la box. |
| **Courbe** | L'historique du signal sur les 20 dernières mesures. |
| **Reconnexions** | Nombre de pertes de Wi-Fi depuis le démarrage (0 = stable). **Dernière déconnexion** : quand. |
| **Historique Wi-Fi** | Les événements récents, le plus récent en haut. Deux adresses de borne qui alternent = le DMD saute d'une borne à l'autre (réseau maillé, répéteur) : rapprochez-le de la bonne. |

Motifs de déconnexion que l'historique peut afficher : « balises perdues » ou « point d'accès introuvable » (signal trop faible ou perturbation radio : haut-parleurs, alimentations, voisins), « échange de clés expiré » (signal limite).

<a name="ch3"></a>

## 3 · Le bloc Liaison avec la Recalbox

![Liaison avec la Recalbox](img/page-diagnostic/fr/diag_liaison.png)

Le DMD « interroge » la Recalbox une fois par seconde.

| Valeur | Signification |
|---|---|
| **Recalbox testée** | L'adresse interrogée (celle de la page Wi-Fi). |
| **Perte** (20 derniers tests) | Part des tests sans réponse. 0 % sain · 1 à 10 % à surveiller · > 10 % liaison dégradée. |
| **Latence** min / moy / max | Aller-retour DMD ↔ Recalbox. < 80 ms bon (< 20 ms excellent, typique d'une Recalbox en câble) · 80 à 200 ms moyen · > 200 ms mauvais : logos et scores arrivent en retard. |
| **Gigue** | Écart de latence d'un test au suivant. < 10 ms stable · 10 à 40 ms irrégulier · > 40 ms saccades probables (jeu, mode natif, Pinball). |
| **Dernier paquet reçu** | Doit rester sous 2 s ; s'il augmente, la Recalbox ne répond plus. |
| **Coupures UDP** | Silences de plus de 15 s depuis le démarrage du DMD. 0 = stable ; un chiffre qui monte régulièrement = Wi-Fi instable. |

<a name="ch4"></a>

## 4 · Le bloc Système et le rapport

![Système](img/page-diagnostic/fr/diag_systeme.png)

**Mémoire libre (minimum)** : la mémoire disponible et son plus bas niveau depuis le démarrage ; **Fonctionne depuis** : la durée depuis le dernier démarrage (un nombre bas qui revient = redémarrages, voir le guide « Redémarrages en boucle »).

![Rapport](img/page-diagnostic/fr/diag_rapport.png)

**Rapport** : génère un texte (mesures, historique, courbes) à joindre à une demande d'assistance. **Générer** le crée, **Copier** le met dans le presse-papiers, **Télécharger** l'enregistre en fichier. Vérifiez qu'il ne contient rien de personnel avant de le poster publiquement.

<a name="ch5"></a>

## 5 · Que conclure ?

![Comment lire ces valeurs](img/page-diagnostic/fr/diag_lire.png)

Le bloc « Comment lire ces valeurs » est déplié en bas de page. Les conclusions types :

- **Signal bon mais pertes élevées** : le problème vient de la Recalbox ou du réseau (box, répéteur, CPL), pas du Wi-Fi du DMD.
- **Signal faible avec pertes** : rapprochez le DMD de la box, éloignez-le des métaux et des alimentations, ou changez de canal.
- **Aucune réponse de la Recalbox** : Recalbox éteinte ou en veille, mauvaise IP (page Wi-Fi), ou scripts Recalbox non installés (**Mode 9** du toolkit).

<a name="ch6"></a>

## 6 · Les boutons du bas

![Boutons](img/page-diagnostic/fr/diag_boutons.png)

- **Arrêter** : arrête le mode diagnostic (la dalle reprend son affichage).
- **Retour** : revient à la page précédente.
- **Reprendre DMD** : remet le DMD en lecture normale.

<a name="ch7"></a>

## 7 · Ça ne marche pas ?

### Les valeurs restent vides
Le diagnostic n'a pas démarré : rechargez la page et attendez quelques secondes (mesure par seconde). Pas de bouton BOOT sur Raspberry Pi : ouvrez la page ou utilisez l'action « Diagnostic » du bouton.

### La dalle reste sur les mesures
Cliquez **Arrêter** ou **Reprendre DMD**, ou un appui sur BOOT.

### Rien ne répond côté Recalbox
Voir § 5, puis le guide « Wi-Fi et réglages de la box ».

→ Pour aller plus loin : guides « Page Wi-Fi », « Utiliser /diag » (analyse d'un log) et « Demande de support ».
