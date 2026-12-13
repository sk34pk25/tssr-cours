# Correction expliquée — TP — Calcul des sous-réseaux

À ouvrir après une tentative. La transcription du corrigé reste dans **Cours Original**.

## Méthode

1. Hôtes par sous-réseau = 2^(bits d’hôte) − 2.
2. Sous-réseaux = 2^(bits empruntés au masque de classe).
3. Une adresse de réseau ou de diffusion n’est pas une adresse d’hôte.

## A — Validité des adresses

| Adresse | Hôte ? | Réseau | Diffusion | Masque |
|---|---|---|---|---|
| `12.1.1.1/8` | ✅ | `12.0.0.0` | `12.255.255.255` | `255.0.0.0` |
| `209.207.177.100/30` | ❌ réseau | `209.207.177.100` | `209.207.177.103` | `255.255.255.252` |
| `192.0.35.12/26` | ✅ | `192.0.35.0` | `192.0.35.63` | `255.255.255.192` |
| `120.146.80.1/20` | ✅ | `120.146.80.0` | `120.146.95.255` | `255.255.240.0` |
| `120.80.1.0/11` | ✅ | `120.64.0.0` | `120.95.255.255` | `255.224.0.0` |
| `211.104.16.17/29` | ✅ | `211.104.16.16` | `211.104.16.23` | `255.255.255.248` |
| `172.168.0.1/24` | ✅ | `172.168.0.0` | `172.168.0.255` | `255.255.255.0` |
| `109.168.248.32/21` | ✅ | `109.168.248.0` | `109.168.255.255` | `255.255.248.0` |
| `96.139.84.12/21` | ✅ | `96.139.80.0` | `96.139.87.255` | `255.255.248.0` |
| `172.16.32.0/25` | ❌ réseau | `172.16.32.0` | `172.16.32.127` | `255.255.255.128` |
| `172.16.0.127/25` | ❌ diffusion | `172.16.0.0` | `172.16.0.127` | `255.255.255.128` |
| `192.168.19.87/29` | ❌ diffusion | `192.168.19.80` | `192.168.19.87` | `255.255.255.248` |
| `172.16.32.1/18` | ✅ | `172.16.0.0` | `172.16.63.255` | `255.255.192.0` |
| `210.71.10.128/28` | ❌ réseau | `210.71.10.128` | `210.71.10.143` | `255.255.255.240` |

## B — Masques

| Besoin | Réponse |
|---|---|
| Au moins 120 sous-réseaux | `172.16.0.0/23` |
| 2 adresses par sous-réseau | `192.168.1.0/30` |
| Au moins 31 sous-réseaux | `185.221.0.0/21` |
| Au moins 15 sous-réseaux | `131.107.0.0/20` |
| À peu près 500 sous-réseaux | `140.10.0.0/25` |
| Exactement 8 sous-réseaux | `192.168.10.0/27` |
| 10 sous-réseaux d’au moins 17 hôtes | Impossible dans `214.12.33.0/24` (le support imprime X) |
| Environ 2020 sous-réseaux | `10.0.0.0/19` |
| 127 sous-réseaux | `188.23.0.0/23` |

## C — Scénarios

!!! warning "Écart du corrigé source — proposé, à vérifier"
    Avec les valeurs de l’énoncé, le masque imprimé par le corrigé donne **moins d’hôtes que demandé dans les 7 scénarios**. Les deux réponses sont montrées. La colonne « Proposé » est un calcul externe au cours : à confirmer avec le formateur.

| N° | Besoin (segments / hôtes) | Corrigé source | Proposé, à vérifier |
|---|---|---|---|
| 1 | 5 / 25 | /28 : 16 réseaux, 14 hôtes | /27 : 8 réseaux, 30 hôtes |
| 2 | 100 / 88 000 | /16 : 256, 65 534 | /15 : 128, 131 070 |
| 3 | 100 / 350 | /24 : 256, 254 | /23 : 128, 510 |
| 4 | 16 / 1 500 | /22 : 64, 1 022 | /21 : 32, 2 046 |
| 5 | 250 / 100 | /26 : 1 024, 62 | /25 : 512, 126 |
| 6 | 12 / 12 | /29 : 32, 6 | /28 : 16, 14 |
| 7 | 50 / 600 | /23 : 128, 510 | /22 : 64, 1 022 |

## D — Découpage de `199.210.15.0/24`

| Segment | Adresse |
|---|---|
| 1 | `199.210.15.0/25` |
| 2 | `199.210.15.128/26` |
| 3 | `199.210.15.192/27` |
| 4 | `199.210.15.224/29` |
| 5 | `199.210.15.232/29` |
| 6 | `199.210.15.240/29` |
| 7 | `199.210.15.248/29` |

## E — Découpages successifs (plus grand besoin d’abord)

| Bloc de départ | Sous-réseaux retenus |
|---|---|
| `195.220.12.0/24` | `.0/25`, `.128/26`, `.192/27`, `.224/28`, `.240/29`, `.248/29` |
| `192.168.10.0/24` | `.0/26`, `.64/26`, `.128/26`, `.192/27`, `.224/28`, `.240/28` |
| `222.8.15.0/24` | `.0/25`, `.128/27`, `.160/27`, `.192/27`, `.224/27` |

!!! note "Lecture de la source"
    Deux cases de la première grille impriment `195.22.12.144` et `195.22.12.152` au lieu de `195.220.12`.

## F — Segments libres

| Réseau | Libre |
|---|---|
| `112.19.0.0/16` | `112.19.192.0/19` |
| `192.168.10.0/24` | `.192/27`, `.240/28` |
| `199.1.1.0/24` | `.64/26`, `.208/28` |
| 4e (classe C) | un /27 |
| 5e (classe C) | un /28, un /27, un /26 |
| 6e (classe C) | un /28, un /27, deux /26 |

[Énoncé](enonces.md) · [Cours du module](../../../modules/01-bases-reseaux/module-03-l-adressage-ipv4.md)

## Complément IA — tableau de travail du deuxième réseau

Reconstitution accessible d’après le corrigé du TP de sous-réseaux, p. 9, et vérification par calcul CIDR. Les cellules « partiel » indiquent qu’un bloc recouvre des zones libres et occupées ; un tiret signifie que l’adresse de début n’est pas alignée sur ce préfixe. La ligne des hôtes correspond aux adresses utilisables hors adresse de réseau et de diffusion.

| Début du bloc | /24 | /25 | /26 | /27 | /28 |
|---|---|---|---|---|---|
| `192.168.10.0` | partiel | occupé | occupé | occupé | occupé |
| `192.168.10.16` | — | — | — | — | occupé |
| `192.168.10.32` | — | — | — | occupé | occupé |
| `192.168.10.48` | — | — | — | — | occupé |
| `192.168.10.64` | — | — | occupé | occupé | occupé |
| `192.168.10.80` | — | — | — | — | occupé |
| `192.168.10.96` | — | — | — | occupé | occupé |
| `192.168.10.112` | — | — | — | — | occupé |
| `192.168.10.128` | — | partiel | partiel | occupé | occupé |
| `192.168.10.144` | — | — | — | — | occupé |
| `192.168.10.160` | — | — | — | occupé | occupé |
| `192.168.10.176` | — | — | — | — | occupé |
| `192.168.10.192` | — | — | partiel | libre | libre |
| `192.168.10.208` | — | — | — | — | libre |
| `192.168.10.224` | — | — | — | partiel | occupé |
| `192.168.10.240` | — | — | — | — | libre |
| Hôtes utilisables | 254 | 126 | 62 | 30 | 14 |

Les blocs libres maximaux sont `192.168.10.192/27` et `192.168.10.240/28`. Un `/28` libre à l’intérieur du premier est déjà inclus dans le `/27` : ne pas le compter deux fois.
