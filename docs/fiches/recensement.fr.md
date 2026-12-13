# 33. 📊 Le recensement anonyme des DMD

[🇬🇧 English](recensement.md) · **🇫🇷 Français** · [🇪🇸 Español](recensement.es.md)

> Pour savoir combien de DMD tournent et sur quelles versions, chaque DMD envoie un **signal anonyme** très court. Vous pouvez le couper.

## Ce qui est envoyé

Un **identifiant brouillé** (une empreinte calculée à partir de la puce, jamais l'adresse MAC elle-même), la plateforme (ESP32 ou Pi), la version et le canal (stable ou alpha). Ni nom, ni adresse IP conservée, ni lien avec votre compte Discord.

## Quand

Seulement quand la version ou le canal change, ou une fois tous les 30 jours. Jamais pendant une partie. Présent sur ESP32 depuis le firmware 4.32 ; pour un DMD plus ancien, le toolkit peut le compter à sa place.

## Le couper

Dans `config.ini` sur la carte SD : `anon_stats=0`, puis redémarrez le DMD. Plus rien n'est envoyé.

## Questions fréquentes

**Est-ce obligatoire ?**

Non : avec `anon_stats=0`, le DMD fonctionne exactement pareil.

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
