# Correction expliquée — TP — Activités pour aller plus loin

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

Deux scripts fournis (`TP6.7z`), complets dans **Cours Original**. Adapter noms, adresses et chemins avant tout lancement ; lire le script bloc par bloc.

## Q1 — Objets AD, droits, partages

| Étape | Commandes clés | Contrôle |
|---|---|---|
| UO | `New-ADOrganizationalUnit` | `Get-ADOrganizationalUnit -Filter *` |
| Modèles et comptes | `New-ADUser`, `-Instance`, `Set-ADUser` | propriétés héritées |
| Horaires | `Set-ADUser -Replace @{logonhours=…}` | onglet Compte |
| Activation | `Set-ADAccountPassword`, `Enable-ADAccount` | ouverture de session |
| Groupes `G_*`, `DL_*` | `New-ADGroup`, `Add-ADGroupMember` | `Get-ADGroupMember` |
| NTFS (module NTFSSecurity) | `Disable-NTFSAccessInheritance`, `Clear-NTFSAccess`, `Add-NTFSAccess` | `Get-NTFSAccess` |
| Partage | `New-SmbShare -FullAccess "Utilisateurs authentifiés"` | chemin UNC |

Logique : comptes → groupes globaux → groupes de domaine local → droits (**AGDLP**).

## Q2 — DNS

| Étape | Commandes clés |
|---|---|
| Rôle | `Install-WindowsFeature dns -IncludeManagementTools` |
| Client DNS | `Set-DnsClientServerAddress` (vérifier l’index avec `Get-NetAdapter`) |
| Redirecteurs | `Add-DnsServerConditionalForwarderZone`, `Set-DnsServerForwarder` |
| Zone enfant et glue | `Add-DnsServerPrimaryZone`, `Add-DnsServerResourceRecord -A` / `-NS` |
| Zone inverse | `-NetworkId 172.20.0.0/16`, `Add-DnsServerResourceRecordPtr` |

**Vérifier :** `Get-DnsServerResourceRecord -ZoneName <zone>`.

!!! warning "Points à vérifier"
    Le script active les mises à jour dynamiques `NonsecureAndSecure` (labo seulement) et fixe une expiration de compte en 2021, déjà passée.

## Liens

- [Retour à l’énoncé](tp-01-activites-pour-aller-plus-loin.md)
- [Cours du module](../../../modules/12-initiation-powershell/module-06.md)
