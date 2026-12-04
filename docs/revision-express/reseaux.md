# 🌐 Bases des réseaux — express

## 📌 L’essentiel

```mermaid
flowchart TB
  L7["7 Application"] --> L6["6 Présentation"] --> L5["5 Session"] --> L4["4 Transport : segment, ports"] --> L3["3 Réseau : paquet, IP"] --> L2["2 Liaison : trame, MAC"] --> L1["1 Physique : bits"]
```

| 🧩 Thème | À retenir |
|---|---|
| Octet | 8 bits · `11000000` = 192 · `1010 1111` = AF |
| IPv4 | 32 bits · réseau = adresse **AND** masque · diffusion = bits hôte à 1 |
| Exemple | `172.25.192.0/20` → diffusion `172.25.207.255` |
| Passerelle | Sortie vers un autre réseau |
| Routeur | Relie des réseaux, limite la diffusion |
| IPv6 | 128 bits · 8 groupes · une seule fois `::` |

| 🎨 IPv6 | Sens |
|---|---|
| 🟢 `2000::/3` | Globale, routable |
| 🔵 `FE80::/10` | Lien local |
| 🟣 `FF00::/8` | Multidiffusion |
| ⚪ `::1` | Boucle locale |

## ⚠️ Les pièges

- **MAC** = lien local · **IP** = hôte et réseau · **port** = service.
- Pas de réponse au `ping` : peut-être un filtrage ICMP, pas forcément une panne.
- `169.254.x.x` (APIPA) : indice d’un problème DHCP.
- TP M03, scénario 1 : 25 hôtes demandés, mais la correction donne `/28` (14 hôtes). À signaler.

## ❓ 5 questions flash

??? question "1. Quelle PDU à la couche Réseau ?"
    Le paquet.
??? question "2. Réseau et diffusion de 192.168.10.100/24 ?"
    `192.168.10.0` et `192.168.10.255`.
??? question "3. Réduire 2001:0db8:0000:0000:0000:ff00:0042:8329"
    `2001:db8::ff00:42:8329`
??? question "4. Quel équipement limite les domaines de diffusion ?"
    Le routeur (les VLAN peuvent aussi les séparer).
??? question "5. À quoi sert une adresse 169.254.x.x comme indice ?"
    À suspecter que le DHCP n’a pas attribué d’adresse.

## ⌨️ Commandes clés

| Besoin | Windows | Linux |
|---|---|---|
| Configuration | `ipconfig /all` | `ip addr` |
| Voisins IP/MAC | `arp -a` | `ip neigh` |
| Joignabilité | `ping` | `ping` |
| Chemin | `tracert` | `traceroute` |
| Connexions | `netstat -a` | `netstat` |

---

**Sources** : [cours](../modules/01-bases-reseaux/index.md) · [révisions](../revision/reseaux/index.md) · dossier Drive « TSSR / Base des réseaux » (notes de quiz et TP, pas de support de cours PDF).

*Synthèse IA, à vérifier sur le cours original.*
