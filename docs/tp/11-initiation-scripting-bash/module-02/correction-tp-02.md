# Correction — TP 02 — Script à partir d’un algorithme

La correction restitue le script shell fourni dans Drive comme texte source. Il n’est pas exécuté par cette documentation.

```bash
#!/bin/bash

echo "Bonjour, cette machine est fin prête pour scripter ..."

echo "Scripts shells présents ici :"

ls -l *.sh
ls -l *.bash

echo ""

echo "Informations relatives à l’interpréteur Bash : "

bash --version

whereis bash

echo "Mise à jour disponible ?"

apt list --upgradable | grep bash
```

## Observations à conserver

- `whereis bash` est la commande fournie, sans garantie que le bashrc global demandé apparaisse à lui seul ;
- `ls -l *.sh` et `ls -l *.bash` peuvent rencontrer l’absence de correspondance ;
- « Scripts Shell » et « Scripts shells » coexistent dans les sources ;
- `apt list --upgradable | grep bash` est une étape du scénario, non une méthode universelle.

## Complément IA — distinguer absence de mise à jour et erreur

Le script original reste visible. Une absence de résultat ne doit pas faire échouer le contrôle ; une erreur APT doit au contraire remonter. Dans une liste de paquets, rechercher le nom exact évite de confondre `bash` et `bash-completion`. Ce bloc **ne met rien à jour**.

```bash
if ! liste=$(LC_ALL=C apt list --upgradable 2>/dev/null); then
    printf '%s\n' "Impossible de consulter la liste APT." >&2
    exit 1
fi

if grep -q '^bash/' <<< "$liste"; then
    printf '%s\n' "Une mise à jour de Bash est disponible."
else
    printf '%s\n' "Aucune mise à jour de Bash n’est proposée par le cache APT."
fi
```
