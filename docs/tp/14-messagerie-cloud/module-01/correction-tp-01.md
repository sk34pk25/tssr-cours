# Correction expliquée — TP 01 — Adapter une réponse à des contraintes

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

Pas de réponse unique : présenter les scénarios, le client choisit.

| Contexte | Besoins clés | Pistes du support | Points de vigilance |
|---|---|---|---|
| 1 · Infogérance, client à l’étranger | très haute disponibilité, intervention rapide, ligne garantie, confidentialité | **Cloud privé** ; ou On-Premise avec hybridation pour la haute disponibilité et le PRA | maintenance du matériel sur place |
| 2 · Magasins sur 25 sites, ADSL | centraliser les données, métier, bureautique, simulations 3D | Cloud public ; **RDS / Citrix** pour le métier | débit faible : Microsoft 365 et SharePoint lourds, 3D difficile ; redonder les liens |
| 3 · 2 hyperviseurs, baie, 40 VM, 5 To | applications très performantes, fichiers volumineux | Cloud privé ou public ; ou **renouveler l’On-Premise** | coût qui monte avec la volumétrie ; compétences de l’équipe |

Pour la 3D du contexte 2 : logiciel SaaS, stations graphiques locales (penser aux sauvegardes) ou VDI avec cartes graphiques (lien stable nécessaire).

**Méthode :** besoin → contrainte (débit, confidentialité, coût, compétences) → scénario → risque.

## Liens

[Revenir à l’énoncé](tp-01.md) · [Tous les ateliers](index.md)
