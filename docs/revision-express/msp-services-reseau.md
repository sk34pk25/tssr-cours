# 🧪 MSP — Services réseau — express

## 📌 L’essentiel

```mermaid
flowchart LR
  A["🌐 Adressage /22"] --> D["📡 DHCP + relais"] --> N["🔤 DNS"] --> AD["🏢 Domaine"] --> S["💽 Stockage"] --> G["📜 GPO"] --> C["🔁 Continuité"]
```

| 🧩 Thème | À retenir |
|---|---|
| 🌐 Adressage | `/22` aligné, passerelles des LAN en `.254` |
| 📡 DHCP | D pair : Windows d’abord · D impair : Debian |
| 🔤 DNS | DNS initial à l’opposé du DHCP initial |
| 🏢 Domaine | Enregistrements SRV, jonction, groupes, réplication |
| 💽 Stockage | 3 disques, F: supporte la perte d’un disque |
| 🛠️ Administration | SSH, RDP, RSAT, WAC |

## ⚠️ Les pièges

- Plages des deux DHCP **sans recouvrement**.
- Distinguer `infra.tld`, les zones inverses et le domaine AD.
- Tester chaque GPO dans une session du bon périmètre.
- Un port ouvert ne prouve pas l’authentification ni les droits.
- Tester les pannes **une par une**.

## ❓ 5 questions flash

??? question "1. Combien de /24 dans un /22 ?"
    4.
??? question "2. Qui sert le DHCP quand D est pair ?"
    Windows (serveur 2 du sujet).
??? question "3. Quel stockage à 3 disques tolère une panne ?"
    RAID 5.
??? question "4. Quels enregistrements vérifier pour le domaine ?"
    Les SRV.
??? question "5. Comment prouver la continuité ?"
    Couper un DHCP, le DNS initial, puis chaque contrôleur, et tester.

## ⌨️ Commandes et repères clés

| Besoin | Repère |
|---|---|
| Poste | `ipconfig /all` · `nslookup` |
| Linux | `ip a` · `dig` · `systemctl status` |
| Domaine | `gpresult` |
| Prise en main | **SSH** · **RDP** · **RSAT** · **WAC** |

---

**Sources** : [cours](../modules/10-msp-services-reseau/index.md) · [révisions](../revision/10-msp-services-reseau/module-01-mise-en-situation-professionnelle-services-reseau.md) · dossier Drive « TSSR / Mise en Situation Professionnelle - Services Réseau ».

*Synthèse IA, à vérifier sur le cours original.*
