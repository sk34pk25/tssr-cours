# 🪟 Systèmes clients Microsoft — express

## 📌 L’essentiel

```mermaid
flowchart LR
  U["👤 Utilisateur + groupes (SID)"] --> J["🎫 Jeton d’accès"]
  J --> P["📂 Droits du partage"] --> N["🔐 Droits NTFS"] --> R["📄 Ressource"]
```

| 🧩 Thème | À retenir |
|---|---|
| 🧠 OS | Noyau, shell, système de fichiers, pilotes |
| 💽 Disques | MBR : 4 partitions · GPT : jusqu’à 128, lu par l’UEFI |
| 👥 Comptes | Local = base **SAM** · domaine = Active Directory |
| 🔐 NTFS | ACE réunies dans la DACL ; privilégier les groupes |
| 🌐 Réseau | IP, masque, passerelle, DNS |
| 🖨️ Impression | Périphérique = matériel · imprimante = logiciel · spouleur = service |
| 🧬 Master | Sysprep généralise avant clonage |

## ⚠️ Les pièges

- Sans autorisation applicable, l’accès est **refusé** implicitement.
- Déplacer sur le **même volume** conserve les droits ; copier ou changer de volume : héritage.
- Sur le réseau, partage **et** NTFS sont contrôlés.
- Un point de restauration ne sauvegarde **pas** les données utilisateur.
- `169.254.0.0/16` (APIPA) : DHCP non joignable.
- Après Sysprep : ne pas redémarrer le master avant la capture.

## ❓ 5 questions flash

??? question "1. Configuration mini de Windows 10 en 64 bits ?"
    1 GHz, 2 Go de RAM, 32 Go de disque.
??? question "2. Rôle de boot.wim ?"
    Démarrer l’environnement d’installation ou de réparation.
??? question "3. Où se créent les profils ?"
    Dans `C:\Users`.
??? question "4. Après un changement de groupe, que faire ?"
    Fermer puis rouvrir la session (nouveau jeton).
??? question "5. Quel port utilise RDP ?"
    3389.

## ⌨️ Commandes et repères clés

| Besoin | Repère |
|---|---|
| Utilisateurs locaux | `lusrmgr.msc` · `net user` · `net localgroup` |
| Mes SID | `whoami /user` · `whoami /groups` |
| Disques | `diskpart` · `Get-Disk` · `Get-Volume` |
| Réseau | `ipconfig /all` · `ping` · `tracert` · `nslookup` |
| Partages | `net share` · `net use` · `Get-SmbShare` |
| Pilotes | `devmgmt.msc` · `driverquery` · `pnputil` |
| Généraliser | `sysprep.exe /oobe /generalize /shutdown` |
| Stratégies | `secpol.msc` · `regedit` |

---

**Sources** : [cours](../modules/02-systemes-clients-microsoft/index.md) · [révisions](../revision/systemes-clients/index.md) · dossier Drive « TSSR / Systèmes clients Microsoft ».

*Synthèse IA, à vérifier sur le cours original.*
