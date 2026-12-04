# 🧪 MSP — Systèmes clients — express

## 📌 L’essentiel

```mermaid
flowchart LR
  A["📋 Lire le cahier"] --> B["🌐 Réseau"] --> C["💽 Disques"] --> D["👥 Comptes et droits"] --> E["📂 Partage et impression"] --> F["✅ Tester et prouver"]
```

| 🧩 Thème | À retenir |
|---|---|
| 🖥️ Maquette | Windows 10 Pro et Debian 10, 2 VM par participant |
| 🌐 Réseau | `172.16.0.128/26` · hôtes `.129` à `.190` · diffusion `.191` |
| 🔑 Mots de passe Windows | 12 caractères mini, complexité, 25 jours |
| 💽 Debian | ext4 pour PROFILS et DATA, xfs pour LOGS |
| 📌 Montages | PROFILS→`/home` · DATA→`/services` · LOGS→`/var/log` |
| 📂 Partage | `Support_Info$` (partage masqué), lecteur U: persistant |
| 🖨️ Impression | Pool, horaires, droits et priorité |

## ⚠️ Les pièges

- Passerelle `.190` et DNS : **hypothèses** de la correction, à confirmer.
- Les valeurs sont celles du sujet : relire la consigne du jour.
- Les adresses des imprimantes du sujet (`172.16.168.x`, `172.16.169.x`) sont **fictives**, hors du `/26` du poste.
- Identifier le bon disque avant tout partitionnement.
- Tester les droits avec le compte concerné, pas en administrateur.

## ❓ 5 questions flash

??? question "1. Masque d’un /26 ?"
    255.255.255.192
??? question "2. Diffusion de 172.16.0.128/26 ?"
    172.16.0.191
??? question "3. Quel système de fichiers pour les journaux ?"
    xfs
??? question "4. Que signifie le $ à la fin d’un partage ?"
    Partage masqué dans la liste du réseau.
??? question "5. Quel type de table pour le second disque Windows ?"
    MBR

## ⌨️ Commandes et repères clés

| Besoin | Repère |
|---|---|
| Windows : réseau | `ipconfig /all` · `ping` |
| Windows : comptes | `lusrmgr.msc` · `net user` |
| Windows : disques | `diskpart` |
| Linux : réseau | `ip address` · `ip route` |
| Linux : disques | `lsblk` · `mount` |
| Linux : comptes | `useradd` · `usermod` |

---

**Sources** : [cours](../modules/08-msp-systemes-clients/index.md) · [révisions](../revision/msp/index.md) · dossier Drive « TSSR / Mise en Situation Professionnelle - Systèmes Clients ».

*Synthèse IA, à vérifier sur le cours original.*
