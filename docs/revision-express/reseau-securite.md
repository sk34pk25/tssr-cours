# 🛡️ Réseau et Sécurité — express

## 📌 L’essentiel

```mermaid
flowchart TB
  I["🌍 Internet / WAN"] --> F["🔥 pfSense"]
  F --> C["💻 LAN Client /25 (VMnet10)"]
  F --> S["🖥️ LAN SRV /26 (VMnet11)"]
  F --> D["🌐 DMZ /26 (VMnet12)"]
```

| 🧩 Thème | À retenir |
|---|---|
| 🔥 Filtrage | 🟢 permit · 🔴 deny ; n’ouvrir que le nécessaire |
| 🔁 NAT | Redirection depuis le WAN vers un serveur |
| 🌐 DMZ | Services publiés, séparés des LAN |
| 🧱 Proxy | Squid port `3128` + liste noire (squidGuard) |
| 📜 Certificats | Autorité (PKI) qui signe les certificats des sites |
| 🏠 Télétravail | OpenVPN · WireGuard |
| 🔗 Site à site | IPsec : phase 1 IKE, phase 2 ESP |

## ⚠️ Les pièges

- Chaque règle de pare-feu a une justification.
- Une redirection NAT sans règle adaptée ne suffit pas : vérifier les deux.
- TP1 : « SRV-CD = 21e adresse » donne `.149` en comptant depuis `.129`, la correction écrit `.150` : à confirmer.
- Squid : interface LAN (énoncé) ou LANCLIENT (correction) ; cache 100 ou 1024.
- Pas de support de cours : seuls énoncés et corrections font foi.

## ❓ 5 questions flash

??? question "1. Masques du TP1 pour Client, SRV, DMZ ?"
    /25, /26, /26.
??? question "2. Ports ouverts dans l’exemple WAN ?"
    TCP 80 et 443.
??? question "3. Port de Squid ?"
    3128.
??? question "4. Les deux phases IPsec ?"
    Phase 1 IKE, phase 2 ESP.
??? question "5. Que contrôler après montage d’un tunnel ?"
    État du tunnel, connectivité, journaux.

## ⌨️ Commandes et repères clés

| Besoin | Repère |
|---|---|
| Réseaux VMware | **VMnet10** clients · **VMnet11** serveurs · **VMnet12** DMZ |
| Proxy | `3128` · `/usr/local/bin/squidGuard` |
| Journaux du filtre | Status > Proxy Filter |
| Sites HTTPS | `certsrv` doit être fiable |

---

**Sources** : [cours](../modules/17-reseau-et-securite/index.md) · [révisions](../revision/17-reseau-et-securite/index.md) · dossier Drive « TSSR / Réseau et Sécurité ».

*Synthèse IA, à vérifier sur le cours original.*
