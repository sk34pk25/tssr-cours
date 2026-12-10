# Module 03 — Premières commandes

!!! info "Cours enseigné en TP"
    **Support de cours original : Inexistant.** Il n’existe pas de support de cours distinct pour ce module : la fiche ci-dessous, dans l’onglet « Cours Optimisé IA », est une synthèse tirée des corrections des travaux pratiques. Le détail complet reste dans l’énoncé et la correction du TP.

## Objectif

Prendre en main le terminal : gérer son mot de passe, identifier sa session et les utilisateurs connectés, et afficher date et calendrier dans le format demandé.

## Commandes clés

| Commande | À quoi elle sert dans le TP |
| --- | --- |
| `passwd` | Changer son mot de passe, puis vérifier en fermant et rouvrant la session |
| `who am i` | Date et heure de connexion de sa propre session |
| `who` | Sessions connectées sur le serveur (plusieurs lignes possibles pour un même compte) |
| `w -u` | Temps d’inactivité de chaque session |
| `who am i --all --heading` | Détail de sa session, dont le PID dans la colonne prévue |
| `id` | UID, GID et groupes d’appartenance |
| `date +%X` | Heure seule |
| `date "+%A %d %B %Y"` | Date au format jour, numéro, mois, année |
| `cal 1 "$(date +%Y)"`, `cal 1 1900`, `cal 1900`, `cal 9 1752` | Janvier de l’année courante, puis calendriers d’un mois ou d’une année ; `man cal` explique la particularité de septembre 1752 |

## Pièges relevés dans les corrections

- Dans le TP, la commande s’écrit `date` en minuscules, pas `Date`.
- Ne jamais noter son mot de passe dans le compte rendu, seulement le succès de la reconnexion.
- La langue des noms de jours et de mois dépend du système.

## Faire le TP

[Énoncé](../../tp/utilisation-linux/module-03/enonces.md) · [Correction](../../tp/utilisation-linux/module-03/corrections.md) · [Tous les ateliers du module](../../tp/utilisation-linux/module-03/index.md) · [Fiche de révision](../../revision/utilisation-linux/module-03-premieres-commandes.md) · [Kahoot](../../kahoot/04-utilisation-gnu-linux-module-03-premieres-commandes.md)
