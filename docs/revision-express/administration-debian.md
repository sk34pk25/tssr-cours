# 🐧 Administration Debian GNU/Linux — express

## 📌 L’essentiel

```mermaid
flowchart LR
  D["💽 Disque"] --> PV["PV"] --> VG["VG"] --> LV["LV"] --> FS["Système de fichiers"] --> M["📁 Point de montage"]
```

| 🧩 Thème | À retenir |
|---|---|
| 📦 Branches | Stable · Testing · Unstable (Sid) |
| 🚀 Démarrage | GRUB → `vmlinuz` + `initrd` → cible systemd |
| 🎯 Cibles | `rescue.target` · `multi-user.target` · `graphical.target` |
| 👤 Comptes | `/etc/passwd` · `/etc/shadow` · `/etc/group` ; root = UID 0 |
| 🔐 Droits | 🔵 r=4 🟢 w=2 🔴 x=1 |
| 🕓 Dates | `atime` accès · `mtime` contenu · `ctime` métadonnées |
| 📜 Journaux | `journalctl` |

## ⚠️ Les pièges

- `ctime` n’est **pas** la date de création.
- `set-default` règle la cible des prochains démarrages, pas la cible en cours.
- Ajouter un groupe : `usermod -aG` (le `-a` évite de remplacer les groupes).
- Après avoir agrandi un LV, contrôler le système de fichiers.
- Vérifier taille et identité du disque avant de partitionner, pas seulement `/dev/sdb`.
- Monter un volume sur `/var` ne copie pas l’ancien contenu.

## ❓ 5 questions flash

??? question "1. Quel est le droit x sur un répertoire ?"
    Le traverser et accéder à un nom connu.
??? question "2. Quelle commande montre l’espace libre d’un groupe de volumes ?"
    `vgs` ou `vgdisplay`.
??? question "3. Quel est l’UID de root ?"
    0.
??? question "4. Comment suivre les journaux en direct ?"
    `journalctl -f`
??? question "5. Quelle méthode d’installation utilise un petit média puis un dépôt ?"
    Netinstall.

## ⌨️ Commandes et repères clés

| Besoin | Repère |
|---|---|
| Réseau | `ip address` · `ip route` · `cat /etc/resolv.conf` |
| LVM : créer | `pvcreate` · `vgcreate` · `lvcreate` |
| LVM : agrandir | `vgextend` · `lvextend` |
| LVM : observer | `pvs` · `vgs` · `lvs` |
| Journaux | `journalctl -u cron.service` · `journalctl -p err` · `journalctl -k` |
| Groupes | `usermod -aG` |

---

**Sources** : [cours](../modules/05-administration-debian-gnu-linux/index.md) · [révisions](../revision/administration-linux/index.md) · dossier Drive « TSSR / Administration d’une distribution GNU / Linux ».

*Synthèse IA, à vérifier sur le cours original.*
