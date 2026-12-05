# Correction expliquée — TP 02 — Synchroniser l’annuaire (Azure AD Connect)

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

## 1. Préparer l’Active Directory

1. *Domaines et approbations AD* → propriétés → ajouter le **suffixe UPN** = domaine public.
2. Appliquer ce suffixe aux utilisateurs à synchroniser (change l’identifiant de connexion).
3. Renseigner leur adresse mail.
4. OU *Comptes de services* + compte de synchronisation, membre des *Administrateurs de l’entreprise* (selon le TP).
5. Dans Microsoft 365 : compte **administrateur général**, sans licence.

## 2. Installer

1. *Paramètres de l’organisation → Synchronisation d’annuaires* → télécharger.
2. **Personnaliser** ; compte de service existant.
3. **Synchronisation du hachage de mot de passe** ; compte cloud puis forêt AD.
4. UPN comme identifiant ; cocher « continuer sans faire correspondre tous les suffixes ».
5. Filtrer : seulement les OU *Utilisateurs* et *Groupes*. Installer.

**Vérifier :** `user1` et `user2` apparaissent ; leur donner une licence et se connecter.

## 3. Forcer une synchronisation

```powershell
Import-Module "C:\Program Files\Microsoft Azure AD Sync\Bin\ADSync\ADSync"
Start-ADSyncSyncCycle -PolicyType Delta
Install-Module AzureAD
```

- Créer `GG_ServiceIT`, synchroniser, puis y ajouter `user1` et resynchroniser.
- Alias : éditeur d’attributs → `proxyAddresses` : `SMTP:` = principale, `smtp:` = secondaires.

En production : activer la corbeille Active Directory.

!!! warning "Évolution des produits (externe au cours), à vérifier"
    Azure AD est devenu **Microsoft Entra ID**, l’outil **Entra Connect**, et le module `AzureAD` est retiré au profit de Microsoft Graph PowerShell.

## Liens

[Revenir à l’énoncé](tp-02.md) · [Tous les ateliers](index.md)
