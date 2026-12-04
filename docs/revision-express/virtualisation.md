# 🖥️ Virtualisation de serveurs — express

## 📌 L’essentiel

```mermaid
flowchart TB
  V["vCenter"] --> H1["ESXi 1"] & H2["ESXi 2"]
  H1 & H2 --> D[("Banque de données partagée : iSCSI / NFS")]
```

| 🧩 Thème | À retenir |
|---|---|
| 🧱 Hyperviseur | Type 1 : serveurs · type 2 : sur un système hôte |
| 🌐 Réseaux Workstation | Host-only (VMnet1) · NAT (VMnet8) · Bridged · LAN segment |
| 🔌 vSwitch | VSS = par hôte · VDS = commun, géré par vCenter |
| 💾 Stockage | SAN = blocs · NAS = fichiers · iSCSI, LUN, datastore |
| 📏 Disques | Thick = réservé à la création · thin = à la demande |
| 🚚 Mobilité | vMotion = calcul · Storage vMotion = fichiers |
| 🛟 Disponibilité | HA = redémarrage ailleurs · FT = protection continue (selon le support) |

## ⚠️ Les pièges

- Thin : risque de **surallocation**.
- Un seul outil de gestion ne veut pas dire stockage partagé.
- Un LUN VMFS partagé se formate **une seule fois**.
- Clone ≠ conversion en modèle : le clone garde l’original.
- Le support décrit vSphere 6.x, l’atelier utilise ESXi 7.
- TP : 6 Go de RAM dans le texte, 8 Go dans les schémas pour les hyperviseurs.

## ❓ 5 questions flash

??? question "1. Extensions processeur nécessaires ?"
    VT-x (Intel) ou AMD-V (AMD).
??? question "2. Quel hyperviseur pour la production ?"
    Type 1.
??? question "3. Combien d’octets pour le tag 802.1Q ?"
    4.
??? question "4. Que fait HA après la panne d’un hôte ?"
    Redémarre les VM sur un autre hôte.
??? question "5. Que contient un fichier OVA ?"
    Les éléments d’un paquet OVF réunis.

## ⌨️ Commandes et repères clés

| Besoin | Repère |
|---|---|
| Généraliser avant copie | **Sysprep** : Generalize + Shutdown |
| Échanger une VM | `.ovf` · `.vmdk` · `.mf` |
| Modèle de VM | **VMTX** |
| Gestion VCSA dans l’atelier | port **5480**, puis **443** |
| Tester la liaison | `ipconfig` · `ping` |

---

**Sources** : [cours](../modules/13-virtualisation-serveurs/index.md) · [révisions](../revision/13-virtualisation-serveurs/index.md) · dossier Drive « TSSR / Virtualisation de serveurs ».

*Synthèse IA, à vérifier sur le cours original.*
