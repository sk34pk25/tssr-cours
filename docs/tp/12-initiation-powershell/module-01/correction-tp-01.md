# Correction expliquée — TP — Premières commandes

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

Maquette : `CLI01` et `CD01` (identifiants fournis par le formateur). Les nombres dépendent de la machine.

## Découvrir

```powershell
Get-Command | Measure-Object            # support : 2855 (Windows PowerShell) ; Core : 2825 admin, 2796 user
Get-Verb | Measure-Object               # 98 et 100 ; verbes classés par groupe
Get-Command -Verb New
Get-Command -Noun *User*
Get-Command -Noun *LocalUser*           # New-LocalUser crée un compte local
Get-LocalUser | Select-Object -First 5  # sur CD01 puis CLI01
Set-LocalUser -Name "AxelRios" -Description "Operateur"
Get-LocalUser -Name "AxelRios"
```

## Aide

```powershell
Get-Help Get-Service
Get-Help Get-Service -ShowWindow
Get-Help Get-Service -Full
Get-Help Get-LocalGroupMember -Online   # aide à jour, avec exemples
Update-Help -SourcePath \\CD01\Partage\Depot\CLI01\ -UICulture en-US
Update-Help -SourcePath \\CD01\Partage\Depot\CLI01\ -UICulture fr-FR
```

Certains modules n’ont pas d’aide ; très peu sont traduits en français.

## Modules

```powershell
Get-Module                              # chargés
Get-Module -ListAvailable | Measure-Object
Get-Command Get-LocalUser | Select-Object Module   # Microsoft.PowerShell.LocalAccounts
$env:PSModulePath                       # emplacements (voir about_Modules)
Import-Module AWSPowerShell             # après copie depuis \\CD01\Partage\Modules
Get-Command -Module AWSPowerShell | Select-Object -First 3
```

## Profil

Éditer `Microsoft.PowerShell_profile.ps1` (`notepad $PROFILE`) dans chaque console ; y mettre `Get-Help Get-Help`. Bonus : invite avec heure et dossier, d’après `Prompt.ps1`.

!!! warning "Écarts de la source — proposés, à vérifier"
    - Le support répond `Get-Command -Noun *localuser*` à « créer un utilisateur » : la commande de création est `New-LocalUser`.
    - Il écrit `Get-LocalGroupMember -Online` et `AWSPowserShell` (fautes).
    - Pour compter les modules disponibles il utilise `Get-Module | measure`, qui compte les modules chargés.
    - Erreur d’importation : le support ne donne pas la commande ; probablement la stratégie d’exécution (`Set-ExecutionPolicy RemoteSigned`).

## Liens

- [Retour à l’énoncé](tp-01-premieres-commandes.md)
- [Cours du module](../../../modules/12-initiation-powershell/module-01.md)
