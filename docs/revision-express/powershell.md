# 💠 Initiation à PowerShell — express

## 📌 L’essentiel

```mermaid
flowchart LR
  A["Get-… : objets"] -->|pipe| B["Where-Object : filtrer"] -->|pipe| C["Sort-Object : trier"] -->|pipe| D["Select-Object : choisir"] -->|pipe| E["Format-… : afficher EN DERNIER"]
```

| 🧩 Thème | À retenir |
|---|---|
| Cmdlet | **Verbe-Nom**, paramètre avec `-` |
| Objet | Propriétés (données) et méthodes (actions) |
| Objet courant | `$PSItem` ou `$_` |
| Variable | `$nom = valeur` |
| Comparer | 🟢 `-eq` 🔴 `-ne` 🔵 `-gt` `-lt` `-ge` `-le` · `-like` · `-match` |
| Boucles | `While` teste avant · `Do` teste après |
| Erreurs | `Try` / `Catch` / `Finally` avec `-ErrorAction Stop` |
| Distant | `Enable-PSRemoting`, puis session ou `Invoke-Command` |

## ⚠️ Les pièges

- Ne pas formater avant de filtrer ou d’exporter.
- `Do … While` répète tant que c’est vrai ; `Do … Until` jusqu’à ce que ce soit vrai.
- `Array` : taille fixe. Taille variable : `ArrayList`.
- Pas de « rebond » par défaut d’une session distante vers une autre machine.
- Jamais de mot de passe écrit dans un script : `Get-Credential`.
- Le support dit que `Get-Member` suit **uniquement** un verbe `Get` : formulation du support, pas une règle générale.

## ❓ 5 questions flash

??? question "1. Quelle commande montre les propriétés et méthodes ?"
    `Get-Member`
??? question "2. Où placer Format-Table ?"
    À la fin de la chaîne.
??? question "3. Quelle boucle exécute le bloc au moins une fois ?"
    `Do … While` ou `Do … Until`.
??? question "4. Où retrouver la dernière erreur ?"
    `$Error[0]`
??? question "5. Quelle commande demande des identifiants ?"
    `Get-Credential`

## ⌨️ Commandes clés

```powershell
Get-Command -Name *-Service
Get-Help -Name Get-Service -Examples
Get-Service | Get-Member
Get-Process | Where-Object { $PSItem.Id -gt 1500 }
Get-Module
$Cred = Get-Credential
```

---

**Sources** : [cours](../modules/12-initiation-powershell/index.md) · [révisions](../revision/12-initiation-powershell/index.md) · dossier Drive « TSSR / Initiation à PowerShell » (supports des modules 1 à 6, démonstrations, TP).

*Synthèse IA, à vérifier sur le cours original.*
