# Correction expliquée — Module 08 — Disques et LVM

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

!!! danger "Vérifier la cible"
    Confirmer avec `lsblk` que `/dev/sdb` est bien le disque neuf avant `fdisk`.

## 1. Ajouter un disque de 40 Go et le détecter

```bash
ls -l /dev/sd*
udevadm info --query=path --name=sda        # repérer hostN (ici host2)
echo "- - -" > /sys/class/scsi_host/host2/scan
ls /dev/sd*                                  # sdb apparaît
```

## 2. Partitionner pour LVM

`fdisk /dev/sdb` : `n` (choix par défaut), `t` → `8e` (Linux LVM), `w`.

## 3. Étendre le groupe de volumes

```bash
pvcreate /dev/sdb1
vgextend vgsystem /dev/sdb1
lvcreate -n lvvar -L 20G vgsystem
lvextend -l +100%FREE /dev/vgsystem/lvhome
lvs
```

!!! note "Complément externe au cours, à vérifier"
    `lvextend` agrandit le volume, pas le système de fichiers : en ext4, `resize2fs /dev/vgsystem/lvhome` (ou l’option `-r`), puis contrôler avec `df -h`.

## Liens

[Retour au TP](index.md) · [Énoncés](enonces.md) · [Corrigés](corrections.md).
