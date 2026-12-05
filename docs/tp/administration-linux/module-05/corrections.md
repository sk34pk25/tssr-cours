# Correction expliquée — Module 05 — Configuration réseau

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

Exemple du support : salle `X=49`, stagiaire `Y=222`. Adapter à son poste (`ipconfig` sur l’hôte).

## I — Serveur sans graphique (root)

```bash
echo "set nocompatible" >> ~/.vimrc
vi /etc/network/interfaces
```

```text
auto ens33
iface ens33 inet static
    address 10.49.222.1
    netmask 255.255.0.0
    gateway 10.49.255.254
```

```bash
systemctl stop networking && systemctl start networking
systemctl status networking
```

`/etc/resolv.conf` : une seule ligne `search`, une ligne `nameserver` par serveur.

```text
search laboratoire.example formation.example
nameserver 10.0.0.3
nameserver 10.100.0.3
```

**Vérifier :** `ping -c 2 dc44-far`, `ping -c 2 dc35-cdb1`, `ping -c 2 repos` (0 % de perte dans le support).

### Nom de machine `deb-<prénom>-01`

- `/etc/hostname` : le nom seul.
- `/etc/hosts`, 2e ligne : `127.0.1.1 deb-prenom-01.laboratoire.example deb-prenom-01`.
- `hostname deb-prenom-01`, puis ouvrir un nouveau shell.

### Seconde carte (Host-only)

`ip a` montre `ens35`. Ajouter, **sans passerelle** :

```text
auto ens35
iface ens35 inet static
    address 192.168.100.1
    netmask 255.255.255.0
```

```bash
systemctl restart networking
ip a show ens35        # 192.168.100.1/24
```

## II — Machine graphique

1. `systemctl isolate graphical.target`.
2. Paramètres réseau → roue dentée → IPv4 **Manuel** : `10.49.222.100/16`, DNS `10.0.0.3, 10.100.0.3`, domaines de recherche (au besoin avec `nmtui`).
3. Désactiver puis réactiver la carte.

**Vérifier :** ping de l’autre VM (`10.49.222.1`) et des serveurs du centre.

!!! warning "Écart de la source, à vérifier"
    Le texte dit « pas de passerelle » pour la carte graphique, mais la transcription de la capture montre `10.49.255.254`. Elle écrit aussi le réseau `10.49.222.0/16` : avec /16, le réseau est `10.49.0.0/16`.

## Liens

[Retour au TP](index.md) · [Énoncés](enonces.md) · [Corrigés](corrections.md).
