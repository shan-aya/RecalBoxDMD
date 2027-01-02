# 21. 💬 Citations, blagues et quiz

[🇬🇧 English](quotes-widget.md) · **🇫🇷 Français** · [🇪🇸 Español](quotes-widget.es.md)

> Le widget **Citations** affiche une citation, une blague, une devinette ou une question de quiz, en défilement vertical, tirée d'un **thème**. Un thème est un simple fichier texte : une entrée par ligne. Vous pouvez modifier les thèmes fournis, en créer, en importer, ou les restaurer.

▶️ **Voir la vidéo** : <https://youtu.be/9WRMJO24yyk?t=86>

*Captures en version **stable**.*

## 1 · Activer le widget

Page **Widgets & Horloge** → ligne **Citations**. Le mode (*Désactivé / À la place de / En plus de*) se règle comme pour les autres widgets. La « durée » est ici un **nombre de citations** par passage (1 à 10, 1 par défaut). Le petit menu « N thèmes » sous la ligne liste les thèmes à cocher : seuls les thèmes cochés sont tirés. Le bouton **Citations** ouvre la page de gestion.

## 2 · La page Citations

![La page Citations](img/citations/fr/page_quotes.png)

Le texte d'en-tête de la page résume les règles. La liste « **Thèmes de la langue** » montre chaque thème avec son nombre d'entrées et sa taille. Six thèmes sont fournis : **biscuit-chinois**, **blagues**, **citations-celebres**, **devinettes**, **quiz-jeux-video**, **quiz-retrogaming**.

| Bouton | Ce qu'il fait |
|---|---|
| **Modifier** | Charge le thème dans l'éditeur en dessous (nom + texte). |
| **Supprimer** | Supprime le thème. |
| **Restaurer les thèmes d'origine** | Remet les thèmes fournis (utile après une suppression). |

### L'éditeur

- **Nom du thème** : par exemple « blagues ».
- **Citations (une par ligne)** : le texte. Le compteur « N citation(s) » se met à jour.
- **Importer un fichier .txt** : charge un fichier texte (64 Ko au plus).
- **Enregistrer** (à droite de l'éditeur) : enregistre ce thème.
- Les boutons du bas : **Enregistrer**, **Retour aux widgets**, **Reprendre DMD**.

Vous pouvez aussi déposer vous-même des fichiers `.txt` dans le dossier `/widgets/quotes/` de la carte SD du DMD (un sous-dossier par langue, par exemple /widgets/quotes/fr/).

## 3 · Écrire une entrée : les trois formats

| Format | Exemple | Résultat sur le DMD |
|---|---|---|
| Citation | `Le savoir est une arme. \| Un auteur` | La citation, puis l'auteur. |
| Devinette | `Que dit un pixel qui a froid ? \| Brrr-ightness` | La question, une **pause**, puis la réponse. Le texte doit finir par « ? ». |
| Quiz | `Quel héros porte un chapeau vert ? \| Mario / Link / Sonic \| 2` | La question, **2 ou 3 choix** séparés par ` / ` (avec des espaces), puis ` \| ` et le **numéro de la bonne réponse, en comptant à partir de 1** (ici 2 = Link). Une barre de décompte bleue défile, puis la bonne réponse passe en **vert** et reste soulignée. Un quiz est reconnu au mot « quiz » dans le **nom du thème**. |

Les **accents sont convertis** (la police du DMD n'en a pas) : « é » s'affichera « e ».

![Une citation sur le DMD](img/citations/fr/dmd_citation.png)
![Un quiz sur le DMD](img/citations/fr/dmd_quiz.png)

## 4 · Ça ne marche pas ?

### Rien ne s'affiche
Le widget est désactivé, ou aucun thème n'est coché dans le menu « N thèmes » de la page Widgets.

### Mon fichier importé est refusé
Il dépasse 64 Ko : coupez-le en plusieurs thèmes.

### J'ai supprimé un thème fourni
**Restaurer les thèmes d'origine**.

### Une ligne s'affiche mal
Vérifiez le séparateur `|` et que les devinettes finissent par « ? ».

→ Pour aller plus loin : guide « Widgets ».
