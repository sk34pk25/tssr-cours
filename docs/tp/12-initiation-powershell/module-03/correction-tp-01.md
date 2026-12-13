# Correction expliquée — TP — Manipuler des objets

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

Depuis `CLI01`. `Get-Help Get-ADUser -ShowWindow` explique pourquoi `Department` et `City` sont vides : il faut `-Properties`.

## Sélectionner et trier

```powershell
Get-ADUser -Filter * -Properties City,Department | Select-Object GivenName,Name,Enabled,Department,City
Get-ADUser -Filter * | Select-Object -First 5
$u = Get-ADUser -Filter * -Properties City,Department | Select-Object Name,Enabled,Department,City
$u | Sort-Object City
$u | Sort-Object Department -Descending
$u | Sort-Object City,Department
$u | Where-Object Name -like "*r*" | Sort-Object Department,City
```

## Filtrer et mesurer

```powershell
Get-ADUser -Filter * | Where-Object Enabled -eq $true
Get-ADUser -Filter * | Where-Object { $_.Enabled -and $_.Name -match "^[AF]" }
Get-ADUser -Filter * | Group-Object Enabled          # actifs / inactifs
Get-ChildItem \\CD01\Partage -File -Recurse | Measure-Object Length -Average -Minimum -Maximum
Get-ChildItem \\CD01\Partage -File -Recurse |
  Where-Object { $_.Length -gt 10MB -and $_.Length -lt 100MB } |
  Select-Object Name,Length,Mode | Sort-Object Name -Descending
```

Bonus (labo) :

```powershell
Get-ADUser -Filter 'Name -like "d*"' | Disable-ADAccount
```

## Présenter

```powershell
Get-ADUser -Filter * | Format-Wide -Column 5
Get-ADUser -Filter * -Properties Department,City | Where-Object Enabled | Format-Table Name,Enabled,Department,City
Get-ADGroup -Filter * -Properties Description,Created | Sort-Object GroupScope | Format-Table Name,Description,Created -GroupBy GroupScope
Get-ADComputer -Filter * -Properties OperatingSystem,IPv4Address | Sort-Object OperatingSystem |
  Format-List Name,DNSHostName,DistinguishedName,IPv4Address -GroupBy OperatingSystem
Get-EventLog System | Format-List TimeWritten,Index,Message    # message entier
```

## Exporter et importer

!!! info "Complément IA · correction vérifiée sur des objets fictifs"
    Exporter les utilisateurs et les ordinateurs dans deux fichiers différents. Avec `-Append -Force`, PowerShell conserve les colonnes du premier CSV et perd celles propres aux ordinateurs. Un export d'inventaire ne doit pas servir de fichier de création de comptes.

```powershell
Get-ADUser -Filter * | Export-Csv \\CD01\Partage\Exports\CSV\Users.csv -Delimiter ";" -NoTypeInformation
Get-ADUser -Filter * | ConvertTo-Html | Set-Content \\CD01\Partage\Exports\CSV\Users.html
Get-ADComputer -Filter * -Properties DNSHostName,IPv4Address |
  Select-Object Name,DNSHostName,IPv4Address |
  Export-Csv \\CD01\Partage\Exports\CSV\Computers.csv -Delimiter ";" -NoTypeInformation

# Prévisualisation en lecture seule d'un CSV préparé à part pour la maquette.
# En-tête attendu : Nom;SamAccountName
Import-Csv .\Utilisateurs-a-creer-labo.csv -Delimiter ";" |
  Select-Object Nom,SamAccountName | Format-Table
Get-ChildItem \\CD01\Partage -File -Recurse |
  Select-Object @{n="Nom";e={$_.Name}}, @{n="Taille (Ko)";e={'{0:N2}' -f ($_.Length/1KB)}} | Format-List
```

!!! danger "Commande destructrice du support"
    En cas d’erreur « already exists », le support supprime **tous** les utilisateurs AD (`Get-ADUser -Filter * | Remove-ADUser`). Jamais hors maquette jetable, instantané obligatoire.

!!! warning "Écarts de la source — commandes ci-dessus proposées, à vérifier"
    Filtre `-like "R"` sans jokers, `Disabled-ADAccount`, seuils 10000/100000 au lieu de 10MB/100MB, export « HTML » fait en CSV, délimiteur `.`, chemins d’export différents, unité demandée en Go mais calculée en Ko.

## Liens

- [Retour à l’énoncé](tp-01-manipuler-des-objets.md)
- [Cours du module](../../../modules/12-initiation-powershell/module-03.md)
