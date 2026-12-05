# Correction expliquée — Module 02 — Active Directory

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

## TP 1 — Créer le domaine

1. Sur `W19-CD1` : ajouter le rôle **AD DS**, puis **Promouvoir ce serveur en contrôleur de domaine**.
2. **Nouvelle forêt** `monprenom.local` ; DNS et catalogue global ; saisir le mot de passe DSRM fourni ; nom NetBIOS `MONPRENOM`.
3. Sur `W19-SRV1` et `W10-CLI1` : DNS préféré = `172.28.10.1`, puis joindre le domaine.

| Question | Réponse |
|---|---|
| Compte local sur `W10-CLI1` ? | ✅ Oui |
| Compte du domaine sur `W10-CLI1` ? | ✅ Oui (administrateur ou compte AD) |
| Session sur `W19-CD1` ? | ✅ le support cite l’administrateur du domaine ou un compte AD |
| Où voir les machines ? | *Utilisateurs et ordinateurs AD* ou *Centre d’administration AD* : `Computers` et `Domain Controllers` |

!!! warning "Proposé, à vérifier"
    Par défaut, Windows Server réserve l’ouverture de session locale sur un contrôleur de domaine aux comptes d’administration. « Tout compte AD » est à vérifier (complément externe au cours).

## TP 2 — Utilisateurs et groupes

- `W19-CD1` se trouve dans `Domain Controllers`.
- Unités d’organisation (une solution parmi d’autres) : agences Nantes, Vertou, Rennes ; fonctions Intérimaire, Secrétaire ; ordinateurs Serveurs membres, Postes clients.
- Créer un **modèle d’utilisateur** par service, puis copier :

| Service | Agence | Contrainte |
|---|---|---|
| Production | Vertou | une tranche : 6 h–12 h **ou** 13 h–21 h ; groupe Production |
| Informatique | Nantes | privilèges sur tout le domaine, sauf la secrétaire |
| Commercial | Rennes | connexion uniquement sur les postes Windows 10 |

**DNS arrêté, après redémarrage du client :** utilisateur déjà connecté une fois → ✅ ; jamais connecté → ❌ (pas d’identifiants en cache).

**Netlogon arrêté :** ce service intervient dans l’authentification auprès d’AD. Pour rétablir, relancer les services AD DS.

## TP 3 — Accès aux ressources

1. Sur `W19-SRV1` : deux disques de 10 Go, miroir NTFS de 5 Go (`C:\datasafe`), reste en `D:`.
2. Profil itinérant : sur le modèle Commercial, chemin vers le partage `Profils` (`C:\datasafe\users`). Les comptes existants **ne changent pas** : les modifier aussi.
3. Méthode **AGDLP** : comptes → groupes globaux → groupes de domaine local → droits. Quatre DL par ressource : `_L` lecture, `_M` modification, `_CT` contrôle total, `_R` refus.

| Partage | Dossier | Qui |
|---|---|---|
| Applications | `C:\datasafe\appli` | admins : M ; Utilisateurs du domaine : L ; secrétaires : refus |
| Production | `C:\datasafe\prod` | `GG_Production` : M ; admins : CT |
| Prospects | `C:\datasafe\en_cours` | `GG_Commercial` : M |
| Public | `D:\` | lecture pour tous, même schéma de DL |

4. Partage : **Contrôle total** pour *Utilisateurs authentifiés*.
5. NTFS : *Avancé* → désactiver l’héritage (convertir), retirer les groupes d’utilisateurs, ajouter les DL (`_R` = Contrôle total en **Refuser**).

**Vérifier :** tester chaque chemin UNC depuis le client avec un compte de chaque service.

!!! warning "Écart de la source, à vérifier"
    Sous le partage Production, le support met `GG_Informatique_Admin` dans `DL_Applications_CT` ; la logique voudrait `DL_Production_CT`.

## TP 4 — Impressions

1. `W19-SRV1` : rôle **Services d’impression**, console *Gestion de l’impression*.
2. Extraire le pilote universel HP (x64), l’ajouter (`hpzipa23.inf` sur la capture).
3. Créer trois ports **TCP/IP standard** : `172.28.10.46`, `.90`, `.91`.

| Imprimante | Port(s) | Réglage | Qui imprime |
|---|---|---|---|
| `Imp-Commercial-35RDC` | `.46` | recto verso | Commercial |
| `Imp-BL44-Usine` | `.90` + `.91` (**pool**) | — | Production |

4. Droits AGDLP par imprimante : DL `Imprimer`, `GestDocuments` (file d’attente), `GestImprimante`. Retirer *Tout le monde*. `GG_Informatique_Admin` gère.
5. Onglet *Partage* : publier dans l’annuaire. Onglet *Ports* : activer le pool pour l’usine.
6. Sur le client, installer par chemin UNC (clic droit → *Connecter*) ou *Paramètres → Ajouter une imprimante*.

**Vérifier :** avec un compte Commercial, le travail apparaît dans la file d’attente.

!!! note "Lecture de la source"
    Le support écrit « 4 ports » mais liste trois adresses.

## Liens

- [Activités du module](index.md)
- [Cours](../../../modules/09-services-reseaux-en-environnement-microsoft/module-02-module-02.md)
