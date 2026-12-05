# Proposition de correction · Restauration et duplication avec Backup Exec

> **Proposition pédagogique non officielle.** L’ENI fournit l’énoncé, mais aucun corrigé source n’a été retrouvé dans le dossier du module. Ce pas-à-pas n’a pas été exécuté sur la maquette. Les schémas sont explicatifs, pas des captures de test.

[Énoncé](restauration.md) · [Cours](../../../modules/16-sauvegarde-et-restauration/module-02-types-de-sauvegarde.md)

## Schéma de repérage

![La restauration granulaire remet un utilisateur AD ; la duplication conserve la sauvegarde primaire et crée une seconde copie.](../../../assets/images/tp/sauvegarde-corriges/03-restauration-duplication.svg)

## Correction expliquée

1. Avant suppression, confirmer que la complète de `SRV-AD1` s’est terminée sans erreur et que l’objet de test est sélectionnable en restauration granulaire sur un point antérieur. Noter son OU et confirmer le retour arrière. Si l’objet n’est pas sélectionnable, ne rien supprimer : corriger la sélection AD ou le GRT et refaire une complète.
2. Supprimer **uniquement** l’utilisateur de test sur le DC de labo. Depuis la console de restauration, dans le set complet GRT de `SRV-AD1`, parcourir l’AD jusqu’à son OU et choisir l’utilisateur seul. Restaurer à l’emplacement d’origine sur un contrôleur de domaine inscriptible du labo, sans choisir la restauration de toute l’OU ni du DC entier.
3. Vérifier le journal de restauration, l’objet, son statut et les groupes attendus, puis tester une ouverture de session depuis un poste membre autorisé. Ne pas supposer que le mot de passe ou toutes les appartenances ont été rétablis sans les vérifier. Noter séparément tout rétablissement manuel nécessaire.
4. Sur `SRV-FIC1`, ajouter et identifier le nouveau disque de **45 Go**. Créer un volume NTFS et un partage `backup-fic1`. Autoriser la lecture et l’écriture à l’identité utilisée par Backup Exec, à la fois sur le partage et dans NTFS. Depuis `Srv-backup`, tester l’accès avec cette identité puis ajouter le chemin UNC `\\SRV-FIC1\backup-fic1` en stockage secondaire. Éviter les lettres mappées dans une session utilisateur, que le service peut ne pas voir.
5. Conserver la destination primaire `backup`. Dans `srv-ad1 job`, ajouter une étape **Dupliquer** vers `backup-fic1` après la complète, et une autre après l’incrémentale. Contrôler sources et cibles, puis lancer une nouvelle **complète**.

**Résultat à vérifier :** utilisateur restauré et connexion réussie ; complète visible sur les deux stockages. La duplication d’incrémentale est configurée, mais ne doit être déclarée testée qu’après exécution et vérification. Un partage dans le même labo n’est ni une copie hors site ni une copie immuable.  
**Preuves :** événement de restauration, contrôle de connexion sans identifiants, étapes du job et deux copies au catalogue.  
[Guide administrateur de Backup Exec (Veritas)](https://www.veritas.com/content/support/en_US/doc/59226269-166235826-1)

[Énoncé](restauration.md) · [Cours](../../../modules/16-sauvegarde-et-restauration/module-02-types-de-sauvegarde.md)
