# Correction expliquée — TP 02 — Créer un tenant Microsoft 365

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

!!! warning "Dépense réelle"
    Un nom de domaine est payant et un essai Microsoft 365 peut se convertir en abonnement. Vérifier les prix, passer le domaine en **renouvellement manuel**. Les écrans ont pu changer depuis le support.

1. OVH : *Web Cloud → Commander → Noms de domaine*, sans option supplémentaire.
2. Ouvrir un **essai Microsoft 365** : e-mail, téléphone, code, nom du tenant, compte `admin`.
3. OVH : domaine → *renouvellement manuel*.
4. Zone DNS : supprimer les entrées inutiles.
5. Preuve de propriété : coller le **TXT** `MS=…` (TTL 3600), puis *Vérifier*.
6. Créer les enregistrements proposés par Microsoft :

| Type | Hôte | Cible | Rôle |
|---|---|---|---|
| MX (priorité 0) | racine | `<domaine>.mail.protection.outlook.com.` | recevoir les mails |
| CNAME | `autodiscover` | `autodiscover.outlook.com.` | configurer Outlook |
| TXT (SPF) | racine | valeur donnée par Microsoft | expéditeurs autorisés |

7. *Paramètres → Domaines → Vérifier l’intégrité*.
8. *Utilisateurs actifs → Gérer le nom d’utilisateur* : passer sur le domaine ; se reconnecter.

**Vérifier :** s’envoyer un mail depuis Outlook vers une adresse personnelle.

Une erreur sur le MX peut faire perdre des e-mails.

## Liens

[Revenir à l’énoncé](tp-02.md) · [Tous les ateliers](index.md)
