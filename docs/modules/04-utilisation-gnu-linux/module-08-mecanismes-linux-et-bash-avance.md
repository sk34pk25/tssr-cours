# Module 08 — Mécanismes Linux et Bash avancé

!!! info "Cours enseigné en TP"
    Il n’existe pas de support de cours distinct pour ce module : la fiche ci-dessous est une synthèse tirée des corrections des travaux pratiques. Le détail complet reste dans l’énoncé et la correction du TP.

## Objectif

Combiner les mécanismes du shell : tubes et redirections, archivage `tar`, alias, et variables locales ou d’environnement.

## Commandes clés

| Commande | À quoi elle sert dans le TP |
| --- | --- |
| `ps -e | grep 'd$' > "$HOME/process/daemons.txt"` | Filtrer les processus et enregistrer le résultat |
| `find / -mount -type f -name '*.conf' 2>/dev/null | tee fichier` | Chercher sans quitter le système de fichiers, afficher et enregistrer en même temps |
| `time commande` | Mesurer le temps d’exécution |
| `... | wc -l > compteur.txt` | Enregistrer uniquement le nombre de résultats |
| `tar -cvf archive.tar "$HOME"` | Créer une archive ; `-czvf` ajoute gzip, `-cjvf` bzip2 |
| `tar -xzvf archive.tar.gz -C dossier` | Extraire dans un dossier de restauration |
| `tar -cvf ... --exclude=Restaurations` | Archiver en excluant un dossier |
| `tar -uvf archive.tar fichier` | Mettre à jour une archive |
| `alias nom='commande'` | Définir un alias pour une commande répétée |
| `$HOME`, `$PATH`, `$LOGNAME` | Variables du shell ; les répertoires du `PATH` sont séparés par `:` |
| `export PATH="$PATH:$HOME/scripts"` | Ajouter un dossier au `PATH` |
| `set` / `env` | Variables locales / variables d’environnement |
| `export monnom` | Transformer une variable locale en variable d’environnement, héritée par les sous-shells |

## Pièges relevés dans les corrections

- Comparer les tailles d’archives dans la même unité avant de conclure laquelle est la plus petite.
- Une variable locale n’est pas héritée par un sous-shell tant qu’elle n’est pas exportée.
- Vérifier le contenu d’une archive avec `tar -tf` après création ou mise à jour.

## Faire le TP

[TP1 · Énoncé](../../tp/utilisation-linux/module-08/tp1-enonces.md) · [TP2 · Énoncé](../../tp/utilisation-linux/module-08/tp2-enonces.md) · [TP3 · Énoncé](../../tp/utilisation-linux/module-08/tp3-enonces.md) · [TP4 · Énoncé](../../tp/utilisation-linux/module-08/tp4-enonces.md) · [TP1 · Correction](../../tp/utilisation-linux/module-08/tp1-corrections.md) · [TP2 · Correction](../../tp/utilisation-linux/module-08/tp2-corrections.md) · [TP3 · Correction](../../tp/utilisation-linux/module-08/tp3-corrections.md) · [TP4 · Correction](../../tp/utilisation-linux/module-08/tp4-corrections.md) · [Tous les ateliers du module](../../tp/utilisation-linux/module-08/index.md) · [Fiche de révision](../../revision/utilisation-linux/module-08-mecanismes-linux-et-bash-avance.md) · [Kahoot](../../kahoot/04-utilisation-gnu-linux-module-08-mecanismes-linux-et-bash-avance.md)
