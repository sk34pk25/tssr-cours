# Correction expliquée — TP 02 — SharePoint et OneDrive

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

## OneDrive

Se connecter et parcourir les options.

## Créer le site

*Centre d’administration SharePoint → Sites actifs → Créer → Autres options* → modèle **Centre de documents** ; nom, propriétaire, langue, fuseau ; aucun membre pour l’instant.

## Droits (AGDLP)

| Groupe | Membre | Niveau |
|---|---|---|
| `GDL_SP_Fichiers_RW` | `GG_ServiceIT` | Collaboration |
| `GDL_SP_Fichiers_RO` | selon le besoin | Visiteurs (lecture) |

*Roue dentée → Paramètres du site → Autorisations → Accorder des autorisations.* Puis retirer les autorisations par défaut (ex. *All company* dans *Visiteurs*).

## Bonnes pratiques

1. Masquer le menu inutile (*Modifier*).
2. *Paramètres → Disponibilité hors connexion* → **Non**.
3. *Autorisations → Paramètres de demande d’accès* → décocher les 3 cases.

**Vérifier :** un membre de `GG_ServiceIT` peut modifier ; un lecteur ne peut que lire.

## Liens

[Revenir à l’énoncé](tp-02.md) · [Tous les ateliers](index.md)
