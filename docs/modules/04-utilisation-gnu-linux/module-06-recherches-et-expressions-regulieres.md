# Module 06 — Recherches et expressions régulières

!!! info "Cours enseigné en TP"
    Il n’existe pas de support de cours distinct pour ce module : la fiche ci-dessous est une synthèse tirée des corrections des travaux pratiques. Le détail complet reste dans l’énoncé et la correction du TP.

## Objectif

Rechercher du texte avec `grep`, parcourir l’arborescence avec `find`, et sélectionner des noms de fichiers avec les métacaractères du shell.

## Commandes clés

| Commande | À quoi elle sert dans le TP |
| --- | --- |
| `grep Dupont Edition` | Lignes contenant le motif |
| `grep -i dupont Edition` | Recherche sans tenir compte de la casse |
| `grep -v '^$' Edition` | Toutes les lignes non vides |
| `grep -sl localhost /etc/*` | Fichiers contenant le motif, directement dans `/etc` |
| `find /etc -type f -name 'ho*'` | Fichiers standards commençant par `ho`, en parcourant les sous-répertoires |
| `find "$HOME" -type d` | Tous les répertoires du dossier personnel |
| `find "$HOME" -type f -name '*txt' -exec cp {} {}.save \;` | Copier chaque fichier `.txt` en `.txt.save` |
| `ls -d /etc/[a-d]*` | Noms commençant par a, b, c ou d, sans lister leur contenu |
| `mkdir -p Tp/{Bourne,KornShell,Divers/{Sources,lib,Executables}}` | Créer une arborescence en une commande (expansion d’accolades) |
| `touch 'fic*ier'` | Créer un fichier dont le nom contient un astérisque littéral |

## Pièges relevés dans les corrections

- `grep` sur `/etc/*` ne descend pas dans les sous-répertoires ; `find` parcourt l’arborescence.
- `rmdir` ne supprime que les répertoires vides ; `rm -r` supprime aussi le contenu — vérifier le chemin avant.
- Un motif entre crochets comme `[!aeiouy]` exclut les voyelles mais n’impose pas une lettre.
- Revenir dans `$HOME` avant de supprimer le dossier où l’on se trouve.

## Faire le TP

[TP1 · Énoncé](../../tp/utilisation-linux/module-06/tp1-enonces.md) · [TP1 · Correction](../../tp/utilisation-linux/module-06/tp1-corrections.md) · [TP2 · Énoncé](../../tp/utilisation-linux/module-06/tp2-enonces.md) · [TP2 · Correction](../../tp/utilisation-linux/module-06/tp2-corrections.md) · [Tous les ateliers du module](../../tp/utilisation-linux/module-06/index.md) · [Fiche de révision](../../revision/utilisation-linux/module-06-recherches-et-expressions-regulieres.md) · [Kahoot](../../kahoot/04-utilisation-gnu-linux-module-06-recherches-et-expressions-regulieres.md)
