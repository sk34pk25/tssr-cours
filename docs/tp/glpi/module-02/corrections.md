# Correction expliquée — Module 02 — LDAP et habilitations

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

Les mots de passe du labo sont fournis par le formateur.

## 1. Active Directory

| Utilisateur (login) | Profil GLPI | Groupes | Lieu |
|---|---|---|---|
| zeus | Observer | GG_dir, GG_GLPI_Observer | Temple de Zeus |
| hephaistos | Self-service | GG_secretaires_dir | Temple de Zeus |
| artemis | Self-service | GG_secretaires | Temple d’Héra |
| hera | Observer | GG_experts-compta, GG_compta, GG_GLPI_Observer | Temple d’Héra |
| hermes | Self-service | GG_compta | Temple d’Héra |
| apollon | Self-service | GG_stag_compta | Temple d’Héra |
| aphrodite | Self-service | GG_dir_comm, GG_comm | Hôtellerie |
| ares | Self-service | GG_comm | Hôtellerie |
| athena | Super-Admin | GG_admin, GG_GLPI_Super_Admin | Salle des trésors |
| vous | Super-Admin | GG_admin, GG_admin_ad, GG_GLPI_Super_Admin | Salle des trésors |
| poseidon | Technician | GG_techniciens, GG_GLPI_Technician | Salle des trésors |
| dionysos | Hotliner | GG_stagiaires_info, GG_GLPI_Hotliner | Salle des trésors |

Créer des modèles d’utilisateurs. OU sous `_Olympus` : `Les_utilisateurs` (par service), `Les_materiels` (ordinateurs par service, imprimantes), `Les_groupes` (GLPI, GG, DL).

## 2. GLPI

1. Compte local à son nom, **profil le plus haut** ; tout faire avec lui.
2. Créer les lieux.
3. Source **LDAP** = contrôleur de domaine ; compte de liaison Administrateur (relever son DN). Tester la connexion.
4. **Règles d’habilitation** : une par groupe `GG_GLPI_*` (Observer, Super-Admin, Technician, Hotliner) → profil et entité.
5. Importer utilisateurs et groupes ; affecter les lieux.
6. Désactiver `normal`, `post-only` et `tech`, compte par compte.

**Vérifier :** se connecter avec un compte de chaque profil.

!!! note "Complément externe au cours"
    En production, utiliser un compte de liaison dédié en lecture, pas Administrateur.

## Liens

- [Énoncé](enonces.md)
- [Cours du module](../../../modules/07-administration-glpi/module-02-authentification-ad-habilitations.md)
- [Fiche de révision](../../../revision/glpi/module-02-authentification-ad-habilitations.md)
