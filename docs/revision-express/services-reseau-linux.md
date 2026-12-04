# 🐧 Services réseau — environnement Linux — express

## 📌 L’essentiel

```mermaid
flowchart LR
  C["💻 Clients"] --- R["RouTux : routeur + relais DHCP"]
  R --- P["pfSense : filtrage + SNAT"]
  R --- S["Serveurs : DEB-S1 DHCP · DEB-S2 DNS"]
```

| 🧩 Thème | À retenir |
|---|---|
| 🌐 Adressage | `ip` = tout de suite · fichiers = au démarrage |
| 🧭 Routage | `net.ipv4.ip_forward=1`, chemin aller **et** retour |
| 🔑 SSH | Clé privée gardée ; clé publique distribuée |
| 🔤 DNS | Résolveur, autorité, redirecteur |
| 📡 DHCP | 4 jours = `345600` s · 8 jours = `691200` s |
| 📒 Enregistrements | SOA, NS, A, AAAA, CNAME, MX, SRV, PTR |

## ⚠️ Les pièges

- Une commande `ip` ne survit pas au redémarrage.
- Écrire le préfixe `/24` demandé.
- Phrase secrète de la clé ≠ mot de passe du compte.
- Limiter la récursion DNS avec une ACL.
- Copier la zone directe ne copie pas les zones inverses.

## ❓ 5 questions flash

??? question "1. Zone inverse de 192.168.30.0/24 ?"
    `30.168.192.in-addr.arpa`
??? question "2. Quel enregistrement porte le numéro de série ?"
    SOA
??? question "3. Que modifie le SNAT ?"
    L’adresse source.
??? question "4. Quel fichier envoie ssh-copy-id ?"
    La clé publique.
??? question "5. Comment interroger un serveur DNS précis ?"
    `dig @adresse`

## ⌨️ Commandes et repères clés

| Besoin | Repère |
|---|---|
| Réseau durable | `systemctl restart networking` |
| SSH | `ssh-keygen` · `ssh-copy-id` · `scp` |
| DNS : vérifier | `named-checkconf` · `named-checkzone` |
| DHCP : fichier | `/etc/dhcp/dhcpd.conf` |
| Service | `systemctl status` · `systemctl restart` |

---

**Sources** : [cours](../modules/15-services-reseau-en-environnement-linux/index.md) · [révisions](../revision/services-reseau-linux/index.md) · dossier Drive « TSSR / Services réseau en environnement Linux ».

*Synthèse IA, à vérifier sur le cours original.*
