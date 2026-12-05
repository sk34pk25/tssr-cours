# Correction expliquée — Module 05 — Le service DHCP

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

## TP 1 — Étendue et réservation

1. Serveur 2019 et client sur VMnet10 ; adresses des serveurs **statiques**.
2. Étendue de **100 adresses** avec tous les paramètres IP ; les adresses des serveurs n’y sont pas distribuées.
3. Client en adressage automatique.
4. Réservation : 2e client → 1re adresse de la plage.
5. Sur le client : `ipconfig /renew` (garder l’adresse) ; `ipconfig /release` puis `ipconfig /renew` (en redemander une).

**Vérifier :** `ipconfig /all` montre bail, serveur DHCP et options.

## TP 2 — DHCP et plusieurs réseaux

1. Sur `SRV-2K19-0` : une étendue pour son réseau, une pour le réseau derrière `RTR-01`.
2. Installer un **relais DHCP** sur le routeur (la diffusion ne traverse pas un routeur).
3. Refaire avec un serveur dans le second réseau ; les relais pallient la panne d’un serveur.

**Vérifier :** bail obtenu dans chaque réseau, clients qui communiquent, puis même test avec un serveur arrêté.

## TP 3 — Disponibilité (basculement)

1. Sur l’étendue `VNET10` (`192.168.0.0`) : **Configure Failover**.
2. Ajouter le serveur partenaire `192.168.1.67`.
3. Valeurs de la capture : délai maximal client **1 h**, mode **Load balance 50/50**. Le *Shared Secret* y est vide.
4. Adapter les plages et le relais : serveur du réseau 1 arrêté → le relais VNET10 vise le serveur VNET11 ; même logique dans l’autre sens.

**Vérifier :** arrêter un serveur, renouveler un bail dans les deux réseaux, tester la connectivité entre eux.

## Liens

- [Activités du module](index.md)
- [Cours](../../../modules/09-services-reseaux-en-environnement-microsoft/module-05-module-05.md)
