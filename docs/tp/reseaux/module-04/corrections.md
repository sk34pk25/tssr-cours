# Correction expliquée — TP — La communication dans un réseau

À ouvrir après une tentative. La transcription du corrigé reste dans **Cours Original**.

## Méthode

1. Appliquer le masque de **l’émetteur** : la destination est-elle dans son réseau ?
2. Oui : envoi direct. Non : passerelle, qui doit être joignable et connaître le chemin.
3. Pour dialoguer, la réponse doit aussi arriver.

**V** direct · **P** par le routeur · **F** impossible.

## A — Même segment, sans routeur

| Poste | Dialogue avec |
|---|---|
| A | B, C, F |
| B | A, C, D |
| C | A, B, E |
| D | B |
| E | C |
| F | A |

## B — Deux réseaux

| De \ vers | A | B | C | D | E |
|---|---|---|---|---|---|
| A | V | F | V | P | F |
| B | F | V | F | F | F |
| C | P | F | V | P | F |
| D | P | F | P | V | F |
| E | P | F | P | V | V |

B est isolé : sa passerelle `10.0.0.254` n’est pas dans son réseau `192.0.0.0/8`.

## C — Trois réseaux (valeurs du corrigé source)

| De \ vers | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| A | V | F | F | F | F | F |
| B | F | V | F | F | F | F |
| C | F | F | V | F | F | F |
| D | F | F | F | V | F | F |
| E | F | P | F | V | V | P |
| F | F | P | F | F | F | V |

!!! warning "Écart possible — proposé, à vérifier"
    Avec les adresses imprimées (C `172.20.1.4/16`, D `172.20.1.123/24`, E `172.20.0.7/16`, sur le même réseau), un calcul externe au cours donne aussi **V** pour C→D, C→E, D→C et E→C. Vérifier sur le schéma et avec le formateur.

## D — Routes statiques (réseaux `13.107`)

| Routeur | Routes ajoutées (préfixe → routeur) |
|---|---|
| R1 | 32.0/19, 64.0/18, 128.0/17 → R2 |
| R2 | 0.0/20 → R1 · 64.0/18, 128.0/17 → R3 |
| R3 | 0.0/19 → R2 · 96.0/19, 128.0/17 → R4 |
| R4 | 0.0/18 → R3 · 128.0/17 → R5 |
| R5 | 0.0/18, 64.0/19 → R4 · 160.0/19, 192.0/18 → R6 |
| R6 | 0.0/17 → R5 · 192.0/18 → R7 |
| R7 | 0.0/17, 128.0/19 → R6 · 224.0/19 → R8 |
| R8 | 0.0/17, 128.0/18 → R7 |

Chaque préfixe s’écrit en entier avec `13.107.` devant. La phrase d’introduction de l’énoncé écrit `131.107`, le schéma `13.107`.

## E — Résumés CIDR

| Demande | Résumé |
|---|---|
| 212.56.132.0 à 135.0 | `212.56.132.0/22` |
| 212.56.146.0 à 149.0 | `212.56.144.0/21` |
| 212.1.96.0 à 159.0 | `212.1.0.0/16` (couvre plus que les 64 réseaux) |
| Toute la classe A | `0.0.0.0/1` |
| Toute la classe B | `128.0.0.0/2` |
| Toute la classe C | `192.0.0.0/3` |

Le TP Packet Tracer n’a pas de correction PDF.

[Énoncé](enonces.md) · [Cours du module](../../../modules/01-bases-reseaux/module-04-la-communication-dans-un-reseau.md)
