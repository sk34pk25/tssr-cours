# Module 08 — Mécanismes Linux et Bash avancé

!!! info "Cours enseigné en TP"
    **Support de cours original : Inexistant.** Il n’existe pas de support de cours distinct pour ce module : la fiche ci-dessous, dans l’onglet « Cours Optimisé IA », est une synthèse tirée des corrections des travaux pratiques. Le détail complet reste dans l’énoncé et la correction du TP.

## Objectif

Combiner les mécanismes du shell : tubes et redirections, archivage `tar`, alias, et variables locales ou d’environnement.

## Commandes clés

| Commande | À quoi elle sert dans le TP |
| --- | --- |
| `ps -e | grep 'd$' > "$HOME/process/daemons.txt"` | Filtrer les processus et enregistrer le résultat |
| `find / -mount -type f -name '*.conf' 2>/dev/null | tee "$HOME/resultats/fichiers.conf"` | Chercher sans quitter le système de fichiers, afficher et enregistrer en même temps |
| `time find / -mount -type f -name '*.conf' 2>/dev/null | tee "$HOME/resultats/fichiers.conf"` | Relancer la recherche en l’encadrant par `time` pour mesurer sa durée |
| `find / -mount -type f -name '*.conf' 2>/dev/null | wc -l > "$HOME/resultats/compteur.txt"` | Enregistrer uniquement le nombre de résultats dans `compteur.txt` |
| `tar -cvf "/tmp/$LOGNAME.tar" "$HOME"` | Créer une archive dans `/tmp`, hors du répertoire archivé ; `-czvf` ajoute gzip, `-cjvf` bzip2 |
| `tar -xzvf "/tmp/$LOGNAME.tar.gz" -C "$HOME/Restaurations"` | Extraire dans le dossier de restauration |
| `tar -cvf "/tmp/$LOGNAME-v2.tar" --exclude=Restaurations "$HOME"` | Archiver en excluant le dossier `Restaurations` |
| `tar -uvf "/tmp/$LOGNAME-v2.tar" "$HOME/new_fichier.txt"` | Mettre à jour l’archive non compressée v2 |
| `alias lister_daemons=...`, `alias rechercher_conf=...`, `alias compter_fichiers=...` | Définir les trois alias du TP, puis les vérifier avec `type lister_daemons rechercher_conf compter_fichiers` |
| `$HOME`, `$PATH`, `$LOGNAME` | Variables du shell ; les répertoires du `PATH` sont séparés par `:` |
| `export PATH="$PATH:$HOME/scripts"` | Ajouter le dossier `scripts` au `PATH` ; ajouter la même ligne une seule fois dans `$HOME/.bashrc` pour rendre l’ajout pérenne |
| `set` / `env` | `env` ne présente que l’environnement exporté ; `set` permet de retrouver aussi la variable locale `monnom` dans le shell courant |
| `export monnom` | Transformer une variable locale en variable d’environnement, héritée par les sous-shells |

## Pièges relevés dans les corrections

- Comparer les tailles d’archives dans la même unité avant de conclure laquelle est la plus petite.
- Une variable locale n’est pas héritée par un sous-shell tant qu’elle n’est pas exportée.
- Vérifier le contenu d’une archive avec `tar -tf "/tmp/$LOGNAME-v2.tar"` après création ou mise à jour.

## Faire le TP

[TP1 · Énoncé](../../tp/utilisation-linux/module-08/tp1-enonces.md) · [TP2 · Énoncé](../../tp/utilisation-linux/module-08/tp2-enonces.md) · [TP3 · Énoncé](../../tp/utilisation-linux/module-08/tp3-enonces.md) · [TP4 · Énoncé](../../tp/utilisation-linux/module-08/tp4-enonces.md) · [TP1 · Correction](../../tp/utilisation-linux/module-08/tp1-corrections.md) · [TP2 · Correction](../../tp/utilisation-linux/module-08/tp2-corrections.md) · [TP3 · Correction](../../tp/utilisation-linux/module-08/tp3-corrections.md) · [TP4 · Correction](../../tp/utilisation-linux/module-08/tp4-corrections.md) · [Tous les ateliers du module](../../tp/utilisation-linux/module-08/index.md) · [Fiche de révision](../../revision/utilisation-linux/module-08-mecanismes-linux-et-bash-avance.md) · [Kahoot](../../kahoot/04-utilisation-gnu-linux-module-08-mecanismes-linux-et-bash-avance.md)
