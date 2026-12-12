---
name: handoff
description: Rédige le fichier HANDOFF_SESSION du jour pour reprendre le travail après /clear, et met la mémoire à jour.
disable-model-invocation: true
argument-hint: "[sujet court]"
---

# Passation de session

Écrire `firmware arduino IDE/RecalBox_DMD/HANDOFF_SESSION_<AAAA-MM-JJ>_<sujet>.md`, en français,
pour une session qui ne connaît rien de cette conversation. Sujet : `$ARGUMENTS`, sinon le déduire.
Ne jamais écraser un handoff existant : ajouter un suffixe.

Vérifier les faits au moment d'écrire (`git branch --show-current`, `git status --short`,
`git log --oneline -10`, en-têtes `Version actuelle`) plutôt que de les reprendre de mémoire.

## Plan du fichier

1. **Tâche demandée** : la demande de l'utilisateur et ses consignes (ce qu'il ne faut pas faire sans son accord).
2. **État vérifié** : branche, dernier commit, versions, fichiers modifiés non commités
   (distinguer ceux de cette session de ceux trouvés déjà modifiés).
3. **Fait cette session** : résultats, avec pour chacun `testé sur matériel`, `compilé seulement` ou `non testé`.
4. **Prochaine étape immédiate** : une action précise, puis les suivantes.
5. **Pistes écartées** et pourquoi, pour ne pas les refaire.
6. **Fichiers à lire en priorité.**

Ne pas y écrire de mot de passe ni de jeton : indiquer seulement où les trouver.
Ne pas commiter le fichier sauf demande.

## Mémoire

Mettre à jour la note mémoire du chantier (ou en créer une) avec seulement ce qui ne se retrouve
pas dans le dépôt, et ajouter le chemin du handoff.
