# Correction expliquée — TP — Variables et structures

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

## Variables

```powershell
$event = Get-EventLog -LogName System
$event[10].Index
$index = $event[10].Index + $event[20].Index
$index
```

`$event[10]` est le **11e** élément (on compte depuis 0).

## Deviner une date (`If` + `Do While`)

```powershell
[int]$n = Read-Host "Veuillez saisir votre date de naissance"
$compteur = 0
do {
    [int]$date = Read-Host "Indiquez une date"
    $compteur++
    if     ($date -gt $n) { Write-Host "La valeur saisie est trop grande" }
    elseif ($date -lt $n) { Write-Host "La valeur saisie est trop petite" }
    else                  { Write-Host "Félicitations, nombre de tentatives : $compteur" }
} while ($date -ne $n)
```

## Utilisateurs actifs et inactifs (`ForEach`)

```powershell
$UserActif = @(); $UserInactif = @()
foreach ($u in Get-ADUser -Filter *) {
    if ($u.Enabled) { $UserActif += $u } else { $UserInactif += $u }
}
"Actifs : $($UserActif.Count) ; inactifs : $($UserInactif.Count)"
```

## Menu (`Do While` + `Switch`)

```powershell
do {
    Write-Host "1) Ordinateurs  2) Groupes de domaine local  3) Import CSV  4) Quitter"
    $choix = Read-Host "Votre choix"
    switch ($choix) {
        "1" { (Get-ADComputer -Filter *).Name }
        "2" { (Get-ADGroup -Filter 'GroupScope -eq "DomainLocal"').Name }
        "3" { $p = Read-Host "Chemin du CSV"; Import-Csv $p -Delimiter ";" | New-ADUser }
        "4" { "Sortie du programme" }
        default { Write-Host "Choix incorrect" }
    }
} while ($choix -ne "4")
```

## Réinitialiser les mots de passe puis activer (maquette)

```powershell
$p = Read-Host "Mot de passe fourni par le formateur" -AsSecureString
foreach ($u in Get-ADUser -Filter *) {
    Set-ADAccountPassword -Identity $u -Reset -NewPassword $p
    if (-not $u.Enabled) { Enable-ADAccount -Identity $u }
}
```

!!! danger "Maquette uniquement"
    La boucle touche **tous** les comptes, administrateur compris.

!!! warning "Adaptations proposées, à vérifier"
    Le support affiche le compteur avant de l’incrémenter (un essai de moins), utilise des `ArrayList` et n’écrit pas `-Reset`.

## Liens

- [Retour à l’énoncé](tp-01-variables-et-structures.md)
- [Cours du module](../../../modules/12-initiation-powershell/module-04.md)
