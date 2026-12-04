# 🐧 Utilisation de GNU/Linux — express

## 📌 L’essentiel

```mermaid
flowchart LR
  F["📄 edition1.txt"] --> I[("inode : le contenu")]
  F --> I
  H["🔗 lien physique"] --> I
  S["↪️ lien symbolique"] -->|"chemin"| F
```

| 🧩 Thème | À retenir |
|---|---|
| 🔵 Motif du shell | Choisit des **noms** de fichiers |
| 🟢 `grep` | Cherche dans le **contenu** |
| 🟣 `find` | Parcourt une **arborescence** |
| Redirection `>` | **Remplace** le fichier |
| Pipe | Envoie la sortie à la commande suivante |
| `export` | La variable est héritée par le sous-shell |
| Sticky bit | `t` ou `T` à la fin des droits de `/tmp` |

## ⚠️ Les pièges

- Linux respecte la casse : `cat`, pas `Cat`.
- Cible supprimée : le lien symbolique casse, le lien physique reste lisible.
- `rmdir` ne retire qu’un répertoire **vide** ; `rm -r` retire tout : vérifier le chemin.
- Avec `find -name`, mettre le motif entre apostrophes : `'ho*'`.
- Vi : revenir en mode normal avec **Échap** avant une commande.

## ❓ 5 questions flash

??? question "1. Quelle commande affiche tes groupes ?"
    `id`
??? question "2. Comment terminer une saisie avec cat > fichier ?"
    `Ctrl` + `D` sur une nouvelle ligne.
??? question "3. Comment comparer les inodes ?"
    `ls -li`
??? question "4. Dans :%s/a/b/g, que font % et g ?"
    `%` : toutes les lignes. `g` : toutes les occurrences de chaque ligne.
??? question "5. Que fait tee ?"
    Il écrit dans un fichier **et** affiche à l’écran.

## ⌨️ Commandes clés

| Besoin | Commande |
|---|---|
| Où suis-je | `pwd` |
| Fichiers cachés compris | `ls -A` |
| Compter les lignes | `wc -l /etc/passwd` |
| Début d’un fichier | `head -n 2 /etc/hosts` |
| Liens | `ln source lien` · `ln -s cible lien` |
| Sans les lignes vides | `grep -v '^$' Edition` |
| Chercher des fichiers | `find /etc -type f -name 'ho*'` |
| Archiver | `tar -c` créer · `-t` lister · `-x` extraire |
| Vi | `i` insérer · `dd` couper · `yy` copier · `p` coller · `:wq` quitter |

---

**Sources** : [cours](../modules/04-utilisation-gnu-linux/index.md) · [révisions](../revision/utilisation-linux/index.md) · dossier Drive « TSSR / Utilisation d’une distribution GNU / Linux » (énoncés et solutions des TP, pas de support de cours).

*Synthèse IA, à vérifier sur le cours original.*
