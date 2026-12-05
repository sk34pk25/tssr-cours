# Correction expliquée — Module 04 — Mode maintenance

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

!!! danger "Laboratoire uniquement"
    Ces méthodes donnent un shell root sans mot de passe. Faire un instantané avant.

## I — Serveur sans graphique, par GRUB

1. Menu GRUB : touche **E**.
2. Ligne commençant par `linux` : remplacer `quiet` par `init=/bin/bash`. Clavier en **QWERTY**. **F10**.

```bash
mount -o remount,rw /        # le message affiché est une information
touch /root/essai-ecriture
ls /root/
ls /home                     # vide
sync
```

- Écrire dans `/root` : ✅.
- Dossier de l’utilisateur : ❌ `/home` est sur un **autre volume logique**, non monté.
- Finir : `sync`, puis extinction forcée depuis VMware.

## II — Serveur graphique, par l’ISO (*Rescue mode*)

1. ISO connectée au démarrage ; au logo VMware, **Échap** puis démarrer sur le CD.
2. *Advanced options → Rescue mode* ; langue, clavier, nom d’hôte.
3. Choisir le volume logique **racine**, puis ouvrir un shell dessus (l’option de réinstallation de GRUB sert au dépannage).

```bash
vi /etc/passwd
```

4. Dans `vi` : **Maj+G**, `o`, écrire une ligne, **Échap**, `:w` → écriture réussie. Supprimer **uniquement cette ligne** avec `dd`, puis `:wq`.

```bash
echo $USER                   # root
```

Utilisateur : **root**, sans mot de passe saisi (`logname` ne renvoie rien ici).

## Liens

[Retour au TP](index.md) · [Énoncés](enonces.md) · [Corrigés](corrections.md).
