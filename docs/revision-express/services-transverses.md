# 🧩 Services transverses Microsoft (RDS/WDS) — express

## 📌 L’essentiel

```mermaid
flowchart LR
  C["💻 Poste sans système"] -->|"PXE"| D["📡 DHCP"] --> W["📦 WDS : amorçage et images"] --> M["⚙️ MDT : séquence de tâches"]
```

| 🧩 Thème | À retenir |
|---|---|
| 🧱 Socle | AD DS, DHCP, DNS |
| 🖥️ RDS | Bureaux ou applications mis à disposition, multisession (RDP) |
| 🪟 RemoteApp | L’application distante apparaît comme locale |
| 🌐 Accès web | Rôle RDS-Web-Access, portail `RDweb` |
| 📦 WDS | Rôle Windows Server, avec PXE et TFTP |
| ⚙️ MDT | Automatise : partage, images WIM, séquences de tâches |
| 🚀 Déploiement RDS | Standard = plusieurs serveurs · rapide = serveur unique |

## ⚠️ Les pièges

- WDS a besoin d’un **DHCP** pour les postes à déployer.
- MDT **complète** WDS et demande des composants supplémentaires.
- Les valeurs du TP (`192.168.1.x`) sont propres à la maquette.
- Ne jamais recopier les mots de passe d’exemple.
- Les fiches de révision du site n’ont que les titres : s’appuyer sur le cours.

## ❓ 5 questions flash

??? question "1. Que fournit WDS au démarrage réseau ?"
    L’amorçage PXE (avec TFTP).
??? question "2. Quel type d’image est déployé ?"
    WIM.
??? question "3. Où publier un programme RemoteApp ?"
    Gestionnaire de serveur, rôle RDS, Collections.
??? question "4. Que fournit le DHCP au client ?"
    Une configuration IP par un bail.
??? question "5. Plage DHCP du TP1 ?"
    192.168.1.100 à 192.168.1.199.

## ⌨️ Commandes et repères clés

| Besoin | Repère |
|---|---|
| Commandes WDS | `Get-Command -module WDS` |
| Dossiers du TP | `D:\WDS` · `D:\MDT` |
| Portail | `https://rds.prenom.lab/RDweb` |
| Séquence d’exemple | `DEP-W10-PRO` |

---

**Sources** : [cours](../modules/18-services-transverses-microsoft/index.md) · [révisions](../revision/18-services-transverses-microsoft/index.md) · dossier Drive « TSSR / Services transverses Microsoft (RDS:WDS) ».

*Synthèse IA, à vérifier sur le cours original.*
