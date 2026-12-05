# Correction expliquée — Module 09 — Systèmes de fichiers

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

!!! danger "Avant de migrer `/var`"
    Prendre un **instantané** de la VM.

## I — Systèmes de fichiers

```bash
mkfs.ext4 -L VAR /dev/vgsystem/lvvar
resize2fs /dev/vgsystem/lvhome     # « Nothing to do » si déjà agrandi
blkid | grep VAR
```

## II — Migrer `/var`

```bash
lsof | grep /var                   # fichiers en cours d'utilisation
systemctl isolate rescue.target
systemctl stop systemd-j*          # si le journal écrit encore
mkdir /mnt/var
mount -t ext4 /dev/vgsystem/lvvar /mnt/var
cp -rpv /var/* /mnt/var/.
umount /mnt/var
mount -t ext4 /dev/vgsystem/lvvar /var
findmnt                            # /var sur vgsystem-lvvar
systemctl isolate graphical
tail -n 4 /var/log/auth.log
```

!!! note "Complément externe au cours, à vérifier"
    `cp -a /var/. /mnt/var/` conserve aussi les liens symboliques et les fichiers cachés.

## III — Montage au démarrage

Dernière ligne de `/etc/fstab` (appel par étiquette ; ligne proposée, à vérifier) :

```text
LABEL=VAR  /var  ext4  defaults  0  2
```

Tester **avant** de redémarrer :

```bash
systemctl isolate rescue.target
lsof | grep /var
umount /var
mount /var                         # lit /etc/fstab
findmnt /var
```

Puis redémarrer. En cas d’erreur : revenir à l’instantané.

## Liens

[Retour au TP](index.md) · [Énoncés](enonces.md) · [Corrigés](corrections.md).
