---
name: compile-fw
description: Compile le firmware RecalBox_DMD via compile.ps1, contrôle le numéro de version et la taille du binaire.
disable-model-invocation: true
---

# Compilation du firmware

Dossier : `firmware arduino IDE/RecalBox_DMD/`. Répondre en français.

1. **Version.** Regarder `git diff` sur `RecalBox_DMD.ino`, `web_config.h` et `clock_themes.h`.
   Si le code d'un de ces fichiers a changé, sa ligne `Version actuelle : vNNN` (en-tête safe-modify)
   doit avoir augmenté, avec une entrée d'historique. Sinon le signaler avant de compiler.
2. **Compiler** avec `compile.ps1` uniquement (timeout 600000 ms, la compilation est `--clean`) :
   `& "firmware arduino IDE\RecalBox_DMD\compile.ps1"`
   Il régénère `web_config_html_gz.h` avant d'appeler arduino-cli.
3. **Échec** : montrer les premières erreurs du compilateur telles quelles, avec fichier et ligne.
4. **Succès** : rapporter
   - la taille du programme et son pourcentage (partition `huge_app` : 3145728 octets), alerter au-delà de 90 % ;
   - la RAM des variables globales, et l'écart si une compilation précédente est connue (la marge de heap en jeu est faible) ;
   - l'emplacement du binaire (`compiled/`).
5. **Ne pas flasher** sauf demande explicite. Terminer en disant ce qui reste à tester sur le matériel :
   une compilation réussie ne valide rien.
