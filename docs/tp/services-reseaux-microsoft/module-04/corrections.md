# Correction expliquée — Module 04 — Le routage

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

## TP 1 — Le routeur pfSense

1. Client `CLI-00` : VMnet10, `192.168.0.10/24`.
2. Routeur `RTR-00` : carte 1 en *bridge* (DHCP), carte 2 en *bridge* `172.16.0.1/16`, carte 3 en VMnet10 avec la **dernière adresse d’hôte** du réseau.
3. Fixer l’IP WAN (celle reçue en DHCP) puis l’IP LAN.
4. Ouvrir l’interface web depuis le client (identifiants fournis par le formateur).
5. Décocher le blocage des réseaux privés et loopback sur les interfaces indiquées.
6. Supprimer les règles inutiles, créer la **passerelle**, puis la **route** vers le réseau distant par cette passerelle.

**Vérifier :** `CLI-00` → `RTR-00` ; `RTR-01` → `RTR-00` ; `CLI-00` → `CLI-01`.

## TP 2 — Le réseau global

Trois routeurs, deux clients (deuxième adresse disponible de chaque réseau). Table avec le **moins de routes possible** :

| Routeur | Destination | Masque | Prochain saut |
|---|---|---|---|
| `RTR-01` | `0.0.0.0` | `0.0.0.0` | `4.4.4.5` |
| `RTR-00` | `172.16.200.96` | `255.255.255.248` | `4.4.4.6` |
| `RTR-00` | `192.168.0.96` | `255.255.255.248` | `8.8.8.10` |
| `RTR-02` | `0.0.0.0` | `0.0.0.0` | `8.8.8.9` |

Les routeurs d’extrémité n’ont qu’une sortie : une **route par défaut** suffit.

**Vérifier :** tous les routeurs et clients communiquent.

## Liens

- [Activités du module](index.md)
- [Cours](../../../modules/09-services-reseaux-en-environnement-microsoft/module-04-module-04.md)
