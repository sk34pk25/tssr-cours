# 🧰 Administration GLPI — express

## 📌 L’essentiel

```mermaid
flowchart LR
  P["💻 Poste client"] -->|"web"| A["Apache + PHP"] --> G["GLPI"] --> DB[("MariaDB")]
  G <-->|"LDAP"| AD["👥 Active Directory"]
```

| 🧩 Thème | À retenir |
|---|---|
| 🏗️ Installation | Réseau et DNS, puis web (Apache, PHP), puis MariaDB |
| 🔑 LDAP | Identité de liaison, DN de base, filtre |
| 👤 Profils | Observer, Super-Admin, Technician, Hotliner, Self-Service |
| 📦 Parc | Gabarits → exemplaires → affectations |
| 🎫 Tickets | Formulaires, règles, délais, escalades |
| 📥 Import | Plug-in DataInjection avec un modèle CSV |
| 🔎 SQL | Vérifier la base active avant de sélectionner |

## ⚠️ Les pièges

- Garder un **accès local de secours** avant de tester LDAP.
- Ne jamais noter le secret de liaison dans un compte rendu.
- Voir un menu dépend des habilitations.
- Tester chaque règle avec un cas attendu **et** un cas d’exclusion.
- En SQL : `NULL` n’est pas une chaîne vide.
- Après un import : lire les rejets et chercher les doublons.

## ❓ 5 questions flash

??? question "1. Quels services sous GLPI ?"
    Serveur web avec PHP, et MariaDB.
??? question "2. Quel critère relie un groupe AD à un profil dans les règles ?"
    `MemberOf`
??? question "3. Que vérifier côté client avant d’accuser GLPI ?"
    Adresse, passerelle, DNS et résolution du nom.
??? question "4. À quoi sert l’interface simplifiée ?"
    Tickets, réservations et FAQ selon les droits.
??? question "5. Que contrôler dans un rapport d’import ?"
    Créations, mises à jour, rejets.

## ⌨️ Commandes et repères clés

| Besoin | Repère |
|---|---|
| Chaîne web | `Apache` · `PHP` · `VirtualHost` |
| Base | `MariaDB` |
| Annuaire | `LDAP` · `MemberOf` |
| Lire des données | `SELECT` · `WHERE` · `ORDER BY` · `COUNT` |
| Recherche dans le parc | critères **ET** / **OU** |

---

**Sources** : [cours](../modules/07-administration-glpi/index.md) · [révisions](../revision/glpi/index.md) · dossier Drive « TSSR / GLPI ».

*Synthèse IA, à vérifier sur le cours original.*
