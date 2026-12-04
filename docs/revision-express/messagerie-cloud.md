# ✉️ Messagerie Cloud — express

## 📌 L’essentiel

```mermaid
flowchart LR
  A["MUA"] --> B["MSA"] --> C["MTA"] --> D["MTA / relais destinataire"] --> E["MDA"] --> F["📬 Boîte"]
```

| 🧩 Thème | À retenir |
|---|---|
| ☁️ Modèles | SaaS = application · PaaS = plateforme · IaaS = infrastructure |
| 🔤 DNS | TXT = vérification · MX = courrier entrant · CNAME = découverte |
| 👤 Comptes | Identité ≠ licence ≠ rôle |
| 🔄 Synchronisation | Vérifier UPN, OU, attribut, connecteur, erreur d’export |
| 📨 Délégations | Lecture · Envoyer en tant que · Envoyer de la part de |
| 📦 Office | Déploiement avec un XML (ODT) : `/download` puis `/configure` |
| 🔗 Partage externe | Politique organisation **et** site |

## ⚠️ Les pièges

- Ouvrir une boîte partagée ne donne pas le droit d’y envoyer.
- Un alias se vérifie côté AD (`proxyAddresses`), après synchronisation, puis par une vraie réception.
- Avant une bascule MX : prévoir le retour arrière.
- Le dossier « Module 3 » contient des copies du module 2.
- Les offres et outils du support sont datés.

## ❓ 5 questions flash

??? question "1. Quel enregistrement route le courrier entrant ?"
    MX
??? question "2. Quel modèle fournit une application prête ?"
    SaaS
??? question "3. Que prouve une bascule réussie ?"
    DNS public, état du domaine, envoi et réception.
??? question "4. Quel attribut AD porte les alias ?"
    `proxyAddresses`
??? question "5. Deux phases de l’outil de déploiement Office ?"
    Télécharger puis configurer.

## ⌨️ Commandes et repères clés

| Besoin | Repère |
|---|---|
| Vérifier le DNS | `nslookup` |
| Office | `/download` · `/configure` |
| Alias | `proxyAddresses` |
| Identifiant de connexion | **UPN** |

---

**Sources** : [cours](../modules/14-messagerie-cloud/index.md) · [révisions](../revision/14-messagerie-cloud/index.md) · dossier Drive « TSSR / Messagerie Cloud ».

*Synthèse IA, à vérifier sur le cours original.*
