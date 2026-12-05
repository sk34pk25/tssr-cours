# Correction expliquée — Module 03 — Gestion de parc

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

**Méthode pour chaque matériel :** créer le **gabarit** (statut « En stock », fabricant, type, modèle, composants, ports) → générer les exemplaires → placer, mettre « En place », câbler. Valeurs détaillées : [énoncé](enonces.md).

## 1. Salle

Datacenter `Olympus datacenter` (Salle des trésors) ; `Salle serveur 1` : 1 ligne × 1 colonne, deux emplacements.

## 2. Gabarits et exemplaires

| Gabarit | Points clés | Exemplaires |
|---|---|---|
| `GAB-Proliant-DL380-GEN` | HP, rack, 2 U, 2 alim. ; ports 0 (10 Gbit/s) et 1–8 (1 Gbit/s) ; HPE iLO 64 bits ; 2 CPU Intel 3,9 GHz 28 cœurs ; 12 × 512 Go DDR4 | 2 |
| `GAB-Baie-HPE` | 42 U, porte au nord, 1361 kg max | 1 (A1) |
| `GAB-PDU-HPE-G2-3.6kva` | 1 U, 8 connexions | 2 |
| `GAB-JL356A-ARUBA-2540-48P` | ports 0–3 à 100 Gbit/s, 4–47 à 10 Gbit/s, 459 W | 4 |
| `GAB-JL356A-ARUBA-2540-24P` | ports 0–3 à 10 Gbit/s, 4–23 à 1 Gbit/s, 370 W ; manuel en document | 6 |
| `GAB-Alienware-M17` | CPU, 2 cartes réseau, GPU, 2 SSD (C:, D:), 2 × 8 Go, ports Ethernet et Wi-Fi, Windows 10 Pro 20H2, Office | 12 + 2 |

## 3. Placement

- Serveurs : 0001 en U41–42, 0002 en U16–17. Commutateurs 48P : 0001 U40, 0002 U29, 0003 U14. PDU : U30 et U15.
- 24P : 0001–0002 Temple de Zeus ; 0003 Salle des trésors ; 0004 Temple d’Héra ; 0005 Hôtellerie.
- Liaisons : port 1 des 24P 0001/0002 → ports 1/2 du 48P 0001 ; 0003/0004 → ports 1/2 du 48P 0002 ; 0005 → port 1 du 48P 0003.
- Prises : Salle des trésors 4, Temple d’Héra 4, Hôtellerie 2, Temple de Zeus 2.

## 4. Parc utilisateur

- 12 portables affectés et raccordés par les prises de leur lieu ; 60 licences `Office365-ProPlus` sans dépassement.
- 2 portables réservables ; en réserver 1 pendant un mois pour Zeus.
- 2 écrans E1913S (1 lié à un Optiplex, 1 en stock) ; 5 imprimantes Aficio MP C5502AD avec consommables et rechange ; BlackBerry Z30 au directeur ; webcam C920 au hall.

**Vérifier :** vue de la baie sans chevauchement, connexions visibles sur les ports, réservation au calendrier.

!!! warning "Valeurs à vérifier"
    Le support écrit un CPU à « 2.6 MHz » (probablement GHz), une carte graphique de 8096 Mio (8 Go = 8192 Mio) et le PDU 2 « en U15-42 ».

## Liens

- [Énoncé](enonces.md)
- [Cours du module](../../../modules/07-administration-glpi/module-03-gestion-de-parc-inventaire-informatique.md)
- [Fiche de révision](../../../revision/glpi/module-03-gestion-de-parc-inventaire-informatique.md)
