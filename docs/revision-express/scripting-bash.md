# 📜 Initiation au scripting Bash — express

## 📌 L’essentiel

```mermaid
flowchart LR
  B["🎯 Besoin"] --> A["🧠 Algorithme"] --> S["⌨️ Script"] --> T["✅ Tester chaque branche"]
```

| 🧩 Thème | À retenir |
|---|---|
| ▶️ En-tête | `#!/bin/bash`, puis `chmod u+x` |
| 📦 Variables | `nom="valeur"` ; `export` pour les processus enfants |
| 🔢 Paramètres | `$0` `$1` `$#` `$@` · `$?` = dernier statut |
| 🔀 Enchaîner | `;` toujours · `&&` si succès · `\|\|` si échec |
| ❓ Tester | `if`, `case` ; `-d` `-f` `-r` `-w` `-x` `-s` |
| 🔁 Boucles | `while` · `until` · `for` |
| 🧩 Fonctions | Déclarer avant d’appeler ; `local`, `return` |

## ⚠️ Les pièges

- Pas d’espaces autour de `=`.
- `"$@"` garde les arguments séparés ; `"$*"` les réunit.
- Lire `$?` **immédiatement** après la commande.
- `>` remplace le contenu du fichier.
- Une boucle alimentée par un tube s’exécute dans un sous-shell : les variables sont perdues.
- Enregistrer le script avec des fins de ligne LF.

## ❓ 5 questions flash

??? question "1. Vérifier la syntaxe sans exécuter ?"
    `bash -n monscript.sh`
??? question "2. Voir les commandes exécutées ?"
    `bash -x monscript.sh`
??? question "3. Différence entre -n et -z ?"
    `-n` chaîne non vide, `-z` chaîne vide.
??? question "4. Où placer le motif * dans un case ?"
    En dernier.
??? question "5. Comment une fonction renvoie du texte ?"
    Sur la sortie standard.

## ⌨️ Commandes et repères clés

| Besoin | Repère |
|---|---|
| Lire une saisie | `read -r nom` |
| Lire un fichier ligne à ligne | `while IFS= read -r ligne` |
| Afficher proprement | `printf '%s\n' "$valeur"` |
| Écarter les erreurs | `2>/dev/null` |
| Comparer des entiers | `-eq` `-ne` `-gt` `-lt` |
| Charger des fonctions | `source` |

---

**Sources** : [cours](../modules/11-initiation-scripting-bash/index.md) · [révisions](../revision/11-initiation-scripting-bash/index.md) · dossier Drive « TSSR / Initiation au Scripting Bash ».

*Synthèse IA, à vérifier sur le cours original.*
