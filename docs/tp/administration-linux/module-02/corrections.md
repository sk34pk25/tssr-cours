# Correction expliquée — Module 02 — Installer Debian

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

## TP 1 — Debian 11 avec interface graphique

**VM :** « installer le système plus tard », disque 40 Go dynamique, RAM 4096 Mo, réseau *bridge*, ISO `netinst`.

1. Installation graphique ; français, France ; nom de machine ; domaine `laboratoire.example` ; mot de passe root ; un utilisateur.
2. Partitionnement **manuel avec LVM** : groupe de volumes, puis :

| Volume | Taille | Format | Montage |
|---|---|---|---|
| swap | 2048 Mo | swap | — |
| racine | 20 Go | ext4 | `/` |
| windows | 5 Go | FAT32 | `/windows` |
| home | le reste | ext4 | `/home` |

3. Pas d’autre CD ; miroir France `ftp.fr.debian.org` ; pas de proxy ; *popularity-contest* : non.
4. Logiciels : environnement de bureau Debian + utilitaires usuels.
5. GRUB sur `/dev/sda`, redémarrer.

## TP 2 — Debian 11 sans interface graphique

**VM :** disque 10 Go dynamique, RAM 2048 Mo, *bridge*, ISO **DVD**.

1. Mêmes choix de langue, nom, domaine et comptes.
2. Partitionnement **assisté, disque entier avec LVM**, partitions `/home`, `/var`, `/tmp` séparées.
3. Pas d’autre CD, **pas de miroir**, *popularity-contest* : non.
4. Logiciels : serveur SSH + utilitaires usuels.
5. GRUB sur `/dev/sda`, redémarrer.

**Vérifier (complément) :** `lsblk` et `df -h` montrent les volumes attendus.

## Liens

[Retour au TP](index.md) · [Énoncés](enonces.md) · [Corrigés](corrections.md).
