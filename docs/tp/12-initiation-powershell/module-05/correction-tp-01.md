# Correction expliquée — TP — Outils pour le scripting

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

## Tester un service sans afficher d’erreur

```powershell
function Test-Service {
    param($Service)
    try   { Get-Service -Name $Service -ErrorAction Stop -ErrorVariable erreur }
    catch { Write-Host "Ce service n'existe pas" }
    finally { $erreur }
}
Test-Service wsearch
```

L’erreur est conservée dans `$erreur` (`-ErrorVariable`).

## Sessions distantes

```powershell
Enter-PSSession -ComputerName CD01      # interactif ; Exit-PSSession
$session = New-PSSession -ComputerName CD01
$session
```

## Éteindre les machines qui ne sont pas contrôleurs de domaine

```powershell
function Stop-DomainComputer {
    param($Domain)
    Get-ADComputer -Filter * -SearchBase "CN=Computers,DC=$Domain,DC=lcl" |
      ForEach-Object { Invoke-Command -ComputerName $_.DNSHostName { Stop-Computer -Force } }
}
Stop-DomainComputer ad01
```

!!! danger "Extinction réelle"
    Maquette seulement. Tester d’abord avec `Stop-Computer -Force -WhatIf` dans le bloc.

Le conteneur `Computers` exclut les contrôleurs (rangés dans `Domain Controllers`).

## Préférence d’erreur durable

```powershell
$ErrorActionPreference = "SilentlyContinue"
$ErrorActionPreference
```

!!! note "Complément externe au cours, à vérifier"
    Pour que ce soit durable, écrire la ligne dans le profil (`$PROFILE`) d’ISE et de la console. Pour ranger les erreurs d’ISE dans une variable : `$PSDefaultParameterValues['*:ErrorVariable']='mesErreurs'`.

## Liens

- [Retour à l’énoncé](tp-01-outils-pour-le-scripting.md)
- [Cours du module](../../../modules/12-initiation-powershell/module-05.md)
