# 🏢 Services réseau — environnement Microsoft — express

## 📌 L’essentiel

```mermaid
sequenceDiagram
  participant C as Client
  participant S as Serveur DHCP
  C->>S: Discover
  S->>C: Offer
  C->>S: Request
  S->>C: Ack
```

| 🧩 Thème | À retenir |
|---|---|
| 💽 Stockage | RAID 5 : capacité de n−1 disques, perte de 1 disque |
| 📂 Partage | SMB : partage **et** NTFS, le plus restrictif des deux gagne |
| 📜 GPO | Ordre : Local → Site → Domaine → UO |
| 🧭 Routage | La passerelle doit être dans le réseau du client |
| 📡 DHCP | Étendue, exclusion, réservation, options, relais |
| 🔤 DNS | Zones, transfert, délégation, redirection conditionnelle |

## ⚠️ Les pièges

- Un lien **forcé** du parent passe malgré une UO qui bloque l’héritage.
- La diffusion DHCP ne franchit pas un routeur : il faut un **relais**.
- Modification en NTFS + Lecture au partage = **Lecture** par le réseau.
- Lier la GPO au conteneur de l’objet réellement visé.
- Distinguer cache client, cache serveur et résolution récursive.

## ❓ 5 questions flash

??? question "1. RAID 5 avec 3 portions de 3 Go ?"
    6 Go utiles, 1 disque peut tomber.
??? question "2. 192.168.2.140/26 peut-il utiliser la passerelle .254 ?"
    Non : son réseau va de .128 à .191.
??? question "3. Que signifie DORA ?"
    Discover, Offer, Request, Ack.
??? question "4. Primaire au numéro 123, secondaire à 120 ?"
    Le secondaire doit demander le transfert de zone.
??? question "5. Dans quel ordre s’appliquent les GPO ?"
    Local, Site, Domaine, UO.

## ⌨️ Commandes et repères clés

| Besoin | Repère |
|---|---|
| Configuration du poste | `ipconfig /all` |
| Test de résolution | `nslookup` |
| Stratégies appliquées | `gpresult` |
| Rafraîchir les stratégies | `gpupdate` |

---

**Sources** : [cours](../modules/09-services-reseaux-en-environnement-microsoft/index.md) · [révisions](../revision/services-reseaux-microsoft/index.md) · dossier Drive « TSSR / Services réseau en environnement Microsoft ».

*Synthèse IA, à vérifier sur le cours original.*
