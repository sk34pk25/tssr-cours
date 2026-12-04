# 💾 Sauvegarde et Restauration — express

## 📌 L’essentiel

```mermaid
flowchart LR
  O["📄 Original"] --> C1["💽 Copie sur un autre type de support"] --> C2["🏢 Copie hors site"]
```

| 🧩 Thème | À retenir |
|---|---|
| 3️⃣2️⃣1️⃣ Règle | 3 copies (original compris), 2 supports, 1 hors site |
| 🚨 Plans | PCA = toute l’entreprise · PRA = volet informatique |
| 🟢 Complète | Bit d’archive à 0 · restaurer cette complète |
| 🔵 Différentielle | Bit reste à 1 · complète + **dernière** différentielle |
| 🟣 Incrémentale | Bit à 0 · complète + **chaque** incrémentale |
| 💽 Stockage | DAS = branché · SAN = blocs · NAS = fichiers |
| 🧮 RAID | 0 : aucune tolérance · 1 et 5 : 1 disque · 10 : 1 par miroir |

## ⚠️ Les pièges

- Le RAID **ne remplace pas** la copie hors site.
- Une sauvegarde se prouve par une restauration.
- Un réplica Veeam ne se démarre pas à la main.
- RAID 0 = performance, aucune protection.
- Maquette : ne pas réimporter SRV-AD1 ni SRV-FIC1.

## ❓ 5 questions flash

??? question "1. Disques minimum d’un RAID 5 ?"
    3.
??? question "2. Quelle méthode laisse le bit d’archive à 1 ?"
    La différentielle.
??? question "3. Combien de bandes pour un GFS sur 5 jours ?"
    Environ 21.
??? question "4. Capacité d’un RAID 10 ?"
    50 %.
??? question "5. LTO 9 : capacité native ?"
    18 To (45 To compressés).

## ⌨️ Commandes et repères clés

| Besoin | Repère |
|---|---|
| Outils des TP | **Backup Exec** · **Veeam** |
| NAS en iSCSI | port `3260` |
| Rotation | **GFS** : fils (jour), père (semaine), grand-père (mois) |

---

**Sources** : [cours](../modules/16-sauvegarde-et-restauration/index.md) · [révisions](../revision/16-sauvegarde-et-restauration/index.md) · dossier Drive « TSSR / Sauvegarde et Restauration ».

*Synthèse IA, à vérifier sur le cours original.*
