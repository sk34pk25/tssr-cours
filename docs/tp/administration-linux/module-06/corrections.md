# Correction expliquée — Module 06 — Paquets logiciels

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

## I — Avec interface graphique

1. *Software & Updates* : dépôt `main` (cases `contrib`, `non-free`), mises à jour et sécurité ; décocher le dépôt CD-ROM.
2. Lire `/etc/apt/sources.list` : `deb` = binaires ; `…-updates` = mises à jour ; `deb-src` = sources.
3. Désactiver les sources (en root, dans `vi`) :

```text
:g/^deb-src/s/^/# /
```

4. `apt update`, puis mise à jour : très peu de paquets (installation *netinst* déjà à jour).
5. Outil *Logiciels* : installer **GParted**, le lancer, ne rien modifier.

```bash
apt install vim
apt search ssh-server
apt install openssh-server     # le paquet « ssh » installe serveur + client
apt show openssh-server        # version, taille, dépendances
dpkg -L openssh-server         # fichiers installés
```

6. Installer aussi Terminator, puis se connecter à la VM avec PuTTY.

## II — Sans interface graphique

`/etc/apt/sources.list` :

```text
deb http://ftp.fr.debian.org/debian/ bookworm main
deb http://ftp.fr.debian.org/debian/ bookworm-updates main
deb http://security.debian.org/debian-security bookworm-security main
```

```bash
apt update
apt list --upgradable          # le nombre dépend de l'âge du DVD
apt full-upgrade
apt install vim cifs-utils
```

## Confort de Vim (les deux postes)

`/etc/vim/vimrc` : décommenter `syntax on`. Créer `/etc/vim/vimrc.local` :

```vim
source /usr/share/vim/vim90/defaults.vim
let skip_defaults_vim = 1
if has('mouse')
  set mouse=r
endif
set paste
```

Le dossier `vim90` / `vim82` change selon la version : vérifier dans `/usr/share/vim`.

!!! warning "Écart de la source, à vérifier"
    Les captures montrent des dépôts **bullseye** (Debian 11), le texte demande **bookworm** (Debian 12). Utiliser la version prévue par le formateur ; `apt update` et `apt list --upgradable` sont des compléments externes au cours.

## Liens

[Retour au TP](index.md) · [Énoncés](enonces.md) · [Corrigés](corrections.md).
