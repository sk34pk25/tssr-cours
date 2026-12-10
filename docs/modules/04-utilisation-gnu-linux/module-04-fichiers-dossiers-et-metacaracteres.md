# Module 04 — Fichiers, dossiers et métacaractères

!!! info "Cours enseigné en TP"
    **Support de cours original : Inexistant.** Il n’existe pas de support de cours distinct pour ce module : la fiche ci-dessous, dans l’onglet « Cours Optimisé IA », est une synthèse tirée des corrections des travaux pratiques. Le détail complet reste dans l’énoncé et la correction du TP.

## Objectif

Se repérer dans l’arborescence, créer un fichier et lire ses attributs, puis sélectionner des noms avec un motif (métacaractère `*`).

## Commandes clés

| Commande | À quoi elle sert dans le TP |
| --- | --- |
| `pwd` | Afficher sa position dans l’arborescence |
| `ls -A` | Observer la présence de fichiers et de répertoires |
| `touch MonPremierFichier` | Créer un fichier vide |
| `ls -l MonPremierFichier` | Permissions, propriétaire et attributs du fichier |
| `ls -d -- /etc/*.conf` | Noms terminés par `.conf` dans `/etc` ; `-d` affiche le nom lui-même, même pour un répertoire |
| `ls -ld /tmp` | Attributs du répertoire `/tmp` lui-même, sans lister son contenu ; observer notamment le `t` des permissions |

## Pièges relevés dans les corrections

- L’option `-d` évite de lister le contenu du répertoire.
- Relever les permissions et le propriétaire de sa propre machine, pas ceux d’une capture.
- Le TP Métacaractères rangé avec ce module est consultable dans les travaux pratiques du module 06, d’après le titre écrit dans son document.

## Faire le TP

[Énoncé](../../tp/utilisation-linux/module-04/enonces.md) · [Correction](../../tp/utilisation-linux/module-04/corrections.md) · [Tous les ateliers du module](../../tp/utilisation-linux/module-04/index.md) · [Fiche de révision](../../revision/utilisation-linux/module-04-fichiers-dossiers-et-metacaracteres.md) · [Kahoot](../../kahoot/04-utilisation-gnu-linux-module-04-fichiers-dossiers-et-metacaracteres.md)
