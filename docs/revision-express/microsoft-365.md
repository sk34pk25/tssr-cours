# ☁️ Microsoft 365 — Outils collaboratifs — express

## 📌 L’essentiel

```mermaid
flowchart TB
  T["🏢 Tenant"] --> X["✉️ Exchange Online"]
  T --> O["📁 OneDrive : fichiers de l’utilisateur"]
  T --> S["🗂️ SharePoint : sites et bibliothèques"]
  T --> M["💬 Teams : équipes et canaux"]
  M -->|"fichiers du canal"| S
```

| 🧩 Thème | À retenir |
|---|---|
| ☁️ SaaS | Logiciel en ligne par abonnement |
| 🎟️ Licence | Droit d’accès attribué à un utilisateur |
| 👑 Administrateur global | Privilèges les plus élevés du tenant |
| 📝 Word | Styles de titres → sommaire automatique |
| 📊 Excel | `$A$1` = absolu (touche F4) |
| 📧 Outlook | Tester, comparer en mode sans échec, vérifier le profil |
| 🕓 Versions | Restaurer une version précédente, puis vérifier |

## ⚠️ Les pièges

- Le nom du tenant est présenté comme **non modifiable**.
- Un titre qui « ressemble » à un titre sans style n’entre pas dans le sommaire.
- Pas de paragraphes vides pour créer de l’espace.
- Tester la formule sur une ligne avant de la recopier.
- **Erratum externe vérifié par IA :** une feuille d’Excel moderne contient 1 048 576 lignes et 16 384 colonnes. La dernière cellule est `XFD1048576`. [Spécifications et limites Microsoft Excel](https://support.microsoft.com/fr-fr/excel/excel-specifications-and-limits).

## ❓ 5 questions flash

??? question "1. Où sont stockés les fichiers d’un canal Teams ?"
    Dans une bibliothèque SharePoint.
??? question "2. Quelle fonction masque une erreur de recherche ?"
    `SIERREUR`
??? question "3. Quelle fonction additionne selon des critères ?"
    `SOMME.SI.ENS`
??? question "4. Quel outil vérifie un fichier de données Outlook ?"
    `scanpst.exe`
??? question "5. OneDrive : que signifie la croix rouge ?"
    Un fichier ou dossier ne peut pas être synchronisé.

## ⌨️ Commandes et repères clés

| Besoin | Repère |
|---|---|
| Chercher une valeur | `RECHERCHEV` |
| Gérer l’erreur | `SIERREUR` |
| Compter selon des critères | `NB.SI.ENS` |
| Assembler du texte | `CONCAT` ou `&` |
| Extraire du texte | `GAUCHE` · `DROITE` · `MAJUSCULE` |
| Co-édition | `.docx` · `.pptx` · `.xlsx` |

---

**Sources** : [cours](../modules/03-microsoft-365-outils-collaboratifs/index.md) · [révisions](../revision/microsoft-365/index.md) · dossier Drive « TSSR / Microsoft 365 - Outils collaboratifs ».

*Synthèse IA, à vérifier sur le cours original.*
