# Correction expliquée — TP — L’objet

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

```powershell
Get-Service | Get-Member
```

| Demande | Réponse |
|---|---|
| Deux propriétés `string` | `DisplayName`, `MachineName` |
| Méthode `bool` / `int` | `Equals` / `GetHashCode` |

```powershell
Get-Service -Name Spooler | Get-Member -MemberType Property
Get-Service -Name Spooler                # Running, Spooler, Print Spooler
Get-LocalUser -Name "Adara Mcintyre"     # activé, description Technician
Set-LocalUser -Name "Adara Mcintyre" -Description "Administrateur"
(Get-Service -Name Spooler).Stop()
Get-Service -Name Spooler                # vérifier l'état
```

## Bonus — expiration dans au moins 48 h

```powershell
Set-LocalUser -Name "Axel Rios" -AccountExpires (Get-Date).AddDays(2)
Get-LocalUser -Name "Axel Rios" | Select-Object *
```

!!! warning "Écart de la source, à vérifier"
    L’énoncé du bonus vise **Axel Rios**, la solution agit sur Adara Mcintyre et vérifie avec `Set-LocalUser` au lieu de `Get-LocalUser`. Les commandes ci-dessus sont adaptées.

## Liens

- [Retour à l’énoncé](tp-01-objet.md)
- [Cours du module](../../../modules/12-initiation-powershell/module-02.md)
