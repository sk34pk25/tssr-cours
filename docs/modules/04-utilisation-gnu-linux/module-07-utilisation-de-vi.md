# Module 07 — Utilisation de Vi

!!! info "Cours enseigné en TP"
    **Support de cours original : Inexistant.** Il n’existe pas de support de cours distinct pour ce module : la fiche ci-dessous, dans l’onglet « Cours Optimisé IA », est une synthèse tirée des corrections des travaux pratiques. Le détail complet reste dans l’énoncé et la correction du TP.

## Objectif

Éditer un fichier dans Vi/Vim : naviguer, insérer, supprimer, dupliquer des lignes et faire des substitutions, y compris avec expressions régulières.

## Commandes clés

| Commande | À quoi elle sert dans le TP |
| --- | --- |
| `vi "$HOME/Edition"` | Ouvrir le fichier |
| `/Dupont Jean` puis Entrée | Rechercher ; `n` répète la recherche dans son sens, `N` dans le sens opposé ; `?motif` recherche en arrière |
| `i` / `a` | Insérer du texte (dans le TP : `a` après le n de Jean, `i` avant le P de Pierre) ; Échap revient au mode normal |
| `o` / `O` | Ouvrir une ligne après / avant la ligne courante |
| `gg` / `G` | Début / fin du fichier |
| `dd` | Supprimer la ligne |
| `yy` puis `p` | Copier la ligne puis la coller après |
| `cw` | Dans le TP, changer le texte sur Dupont |
| `:wq` | Enregistrer et quitter |
| `:!date` | Exécuter une commande externe sans quitter Vi |
| `:%s/Dupont/Durand/g` | Remplacer toutes les occurrences dans tout le fichier |
| `:g/Durand/m$` | Déplacer les lignes contenant le motif en fin de fichier |
| `set number`, `set tabstop=5`, `set nocompatible` | Options du fichier `.vimrc` du TP |

## Pièges relevés dans les corrections

- Le TP fait appuyer sur Échap à plusieurs étapes pour revenir au mode normal.
- Dans `:%s/.../.../g`, `%` vise toutes les lignes et `g` toutes les occurrences d’une ligne ; sans eux, le remplacement est partiel.
- Le séparateur de substitution peut changer, par exemple `:%s#JEAN#Jean#g` (forme de l’aide pédagogique ; le document d’origine utilise `:g/Dupont/s//Durand/g` et conserve `/` comme séparateur à la question 19).
- Le fichier de configuration s’appelle `.vimrc`.

## Faire le TP

[Énoncé](../../tp/utilisation-linux/module-07/enonces.md) · [Correction](../../tp/utilisation-linux/module-07/corrections.md) · [Tous les ateliers du module](../../tp/utilisation-linux/module-07/index.md) · [Fiche de révision](../../revision/utilisation-linux/module-07-utilisation-de-vi.md) · [Kahoot](../../kahoot/04-utilisation-gnu-linux-module-07-utilisation-de-vi.md)
