# Module 05 — Lire des fichiers et gérer les liens

!!! info "Cours enseigné en TP"
    **Support de cours original : Inexistant.** Il n’existe pas de support de cours distinct pour ce module : la fiche ci-dessous, dans l’onglet « Cours Optimisé IA », est une synthèse tirée des corrections des travaux pratiques. Le détail complet reste dans l’énoncé et la correction du TP.

## Objectif

Créer et concaténer des fichiers texte avec `cat`, compter et extraire des lignes, puis comprendre la différence entre lien physique et lien symbolique.

## Commandes clés

| Commande | À quoi elle sert dans le TP |
| --- | --- |
| `cat > MonDeuxiemeFichier` puis Ctrl + D | Créer un fichier en saisissant son contenu au clavier |
| `cat MonDeuxiemeFichier MonTroisiemeFichier > fichier2+3` | Concaténer deux fichiers dans l’ordre |
| `wc -l /etc/passwd` | Compter les lignes (une ligne = une entrée de compte) |
| `head -n 2 /etc/hosts` | Afficher uniquement les deux premières lignes |
| `ln Edition edition1.txt` | Lien physique : même inode, même système de fichiers |
| `ln -s "$HOME/edition1.txt" /tmp/stagxx/edition2.txt` | Lien symbolique : contient un chemin vers la cible |
| `ls -li` | Comparer les numéros d’inode des liens (aide de vérification ajoutée dans la correction du site ; le document demande les caractéristiques avec `ls -l`) |

## Pièges relevés dans les corrections

- Un lien symbolique devient cassé si sa cible est supprimée ; un lien physique continue de donner accès au contenu.
- Pour un lien symbolique, un chemin absolu évite que la cible soit interprétée par rapport au dossier du lien.
- `cat` s’écrit en minuscules.

## Faire le TP

[TP1 · Énoncé](../../tp/utilisation-linux/module-05/tp1-enonces.md) · [TP1 · Correction](../../tp/utilisation-linux/module-05/tp1-corrections.md) · [TP2 · Énoncé](../../tp/utilisation-linux/module-05/tp2-enonces.md) · [TP2 · Correction](../../tp/utilisation-linux/module-05/tp2-corrections.md) · [Tous les ateliers du module](../../tp/utilisation-linux/module-05/index.md) · [Fiche de révision](../../revision/utilisation-linux/module-05-lire-des-fichiers-et-gerer-les-liens.md) · [Kahoot](../../kahoot/04-utilisation-gnu-linux-module-05-lire-des-fichiers-et-gerer-les-liens.md)
