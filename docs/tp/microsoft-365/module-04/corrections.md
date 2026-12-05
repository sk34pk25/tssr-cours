# Correction expliquée — Module 04 — Outlook

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

Plusieurs solutions possibles. Les menus dépendent de la version.

## TP 1 — Utiliser Outlook

| Tâche | Chemin ou geste | Contrôle |
|---|---|---|
| Connexion (autodiscover) | ouvrir Outlook, adresse, code | compte configuré |
| Nom de l’appareil | portail → *Mon compte → Appareils* ; `hostname` | comparer |
| Dernière connexion | *Mon compte* | lieu et IP |
| Test autodiscover | **Ctrl** + clic droit sur l’icône → configuration automatique | MAPI HTTP ; **401** puis **200** (normal) |
| Ruban | personnaliser, *Autres commandes* | 4 boutons |
| Réponse automatique externe | *Fichier → Réponses automatiques* | mail de test |
| Règle « mon mail perso » | mot « réponse automatique » → dossier *réponse congés* + catégorie verte *réponse auto* ; exécuter sur l’existant | mail rangé |
| Complément Emojis | *Fichier → Gérer les compléments* | visible après redémarrage |
| Signature | *Fichier → Options → Courrier* ; aussi sur le web | nouveaux et réponses |
| 3 volets | *Affichage → Barre des tâches* | calendrier, contacts, tâches |
| Conversations | *Affichage → Afficher en tant que conversation* | toutes les boîtes |
| Réunion Teams | *Calendrier → Nouvelle réunion Teams* | accès possible |
| Rappel | message envoyé → *Actions → Rappeler* | — |
| Jours fériés | afficher puis fusionner | un seul calendrier |
| Tâche « cours Office 365 » | lundi → vendredi, haute, en cours, 70 % | fiche tâche |
| Mail → rendez-vous | glisser sur *Calendrier* | rendez-vous créé |
| Bonus sondage | *Options → Boutons de vote* | réponses reçues |

## TP 2 — Dépanner

1. `https://testconnectivity.microsoft.com` → Office 365 → connectivité Outlook : réussi.
2. *Options → Options avancées* → journalisation ; redémarrer ; lire le journal dans `%TEMP%`.
3. `outlook.exe /safe` : **plus d’émojis** (compléments désactivés).
4. **Ctrl** + clic droit → état de la connexion : *MailboxId* dans « Nom du serveur ».
5. Outlook fermé : *Panneau de configuration → Courrier → Profils* → supprimer, recréer : mails, calendrier, tâches et émojis reviennent.
6. *Fichier → Paramètres du compte → Fichiers de données* : emplacement.
7. `SCANPST.EXE` (`…\root\Office16`) sur le fichier de données.
8. Propriétés de la boîte de réception → taille du dossier : nombre d’éléments.

!!! warning "Avant de supprimer un profil"
    Vérifier qu’aucune donnée n’existe seulement en local (fichier `.pst`).

## Liens

- [Énoncé](enonces.md)
- [Ateliers du module](index.md)
