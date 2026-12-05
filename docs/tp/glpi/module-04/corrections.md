# Correction expliquée — Module 04 — Assistance et tickets

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

## 1. Gabarits de ticket

| Gabarit | Obligatoires | Masqués |
|---|---|---|
| Incident serveur | titre, catégorie, type, lieu, description | — |
| Incident bureautique | idem + éléments associés | urgence, impact |
| Demande bureautique | titre, catégorie, type, lieu, description | urgence, impact |

## 2. Catégories

- Logiciel → Bureautique (Word, Excel, Outlook) ; Infographiste.
- Serveur → Virtualisation, Active Directory.
- Matériel → Souris/clavier, Écran.

Lier (modification en masse) : Bureautique, Word, Excel → gabarits bureautiques ; Serveur et enfants → Incident serveur.

## 3. Calendriers et SLA

`cal serveur` : lundi–jeudi 8 h–18 h, vendredi 8 h–17 h 30. `cal utilisateurs` : lundi–vendredi 9 h–17 h 30.

| SLA | Prise en charge | Résolution |
|---|---|---|
| Incident serveur | < 1 h | < 8 h |
| Incident bureautique | 4 h | 2 jours |
| Demande bureautique | à définir | 10 jours |

| Escalade (serveur, critères en **OU**) | Action |
|---|---|
| non pris en charge après 10 min | observateur : vous ; groupe : GG_GLPI_Super_Admin |
| résolution − 4 h | priorité haute ; technicien : vous |
| résolution − 3 h | priorité très haute ; technicien : Zeus |

## 4. Règles métier

| Règle | Critères | Priorité | Groupe |
|---|---|---|---|
| SLA serveur | Serveur et enfants + incident | moyenne | GG_GLPI_Technician |
| SLA incident bureautique | Bureautique, Word, Excel + incident | basse | GG_GLPI_Hotliner |
| SLA demande bureautique | type demande | très basse | — |

Chaque règle affecte aussi ses SLA.

**Vérifier :** créer un ticket de chaque cas ; contrôler gabarit, SLA, priorité, groupe.

!!! warning "Écarts de la source, à vérifier"
    Le temps de prise en charge de la demande bureautique n’est pas donné ; une étape de la solution crée tous les jours de 8 h à 18 h alors que le vendredi finit à 17 h 30.

## Liens

- [Énoncé](enonces.md)
- [Cours du module](../../../modules/07-administration-glpi/module-04-assistance-traitements-automatises-des-tickets.md)
- [Fiche de révision](../../../revision/glpi/module-04-assistance-traitements-automatises-des-tickets.md)
