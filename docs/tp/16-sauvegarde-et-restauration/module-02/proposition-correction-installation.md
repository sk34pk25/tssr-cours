# Proposition de correction · Installation et configuration de Backup Exec

> **Proposition pédagogique non officielle.** L’ENI fournit l’énoncé, mais aucun corrigé source n’a été retrouvé dans le dossier du module. Ce pas-à-pas n’a pas été exécuté sur la maquette. Les schémas sont explicatifs, pas des captures de test.

[Énoncé](installation.md) · [Cours](../../../modules/16-sauvegarde-et-restauration/module-02-types-de-sauvegarde.md)

## Schéma de repérage

![Flux Backup Exec : serveurs Windows, serveur de sauvegarde, puis stockage iSCSI du NAS.](../../../assets/images/tp/sauvegarde-corriges/02-installation-backup-exec.svg)

## Correction expliquée

1. Dans l’AD sur `SRV-AD1`, créer un utilisateur de test non privilégié et vérifier son ouverture de session sur un poste membre où il a le droit de le faire. Noter son nom, son OU et ses groupes de test pour le TP suivant.
2. Sur `Srv-backup`, lancer l’installateur fourni. Choisir l’installation locale personnalisée, sélectionner les options de l’énoncé **Advanced Disk-based backup** et **NDMP** si elles sont proposées par l’édition de la maquette, puis créer l’instance locale SQL Express. Employer la licence et le compte de service prévus. Lire les avertissements : ne continuer que si le prérequis est satisfait ou l’avertissement identifié comme non bloquant. Contrôler que les services Backup Exec démarrent et que la console s’ouvre.
3. Dans l’initiateur iSCSI de `Srv-backup`, découvrir `192.168.30.1:3260`, sélectionner la cible et contrôler l’état **Connecté**. Dans Gestion des disques, identifier le LUN neuf de **80 Go** par sa taille *et* son identité ou son chemin. Mettre en ligne, initialiser au besoin et formater **ce seul disque neuf**, puis lui affecter une lettre et vérifier l’accès. Si le port répond mais qu’aucune cible n’apparaît, vérifier les associations portail/cible/LUN et les autorisations de l’initiateur.
4. Dans **Stockage → Configurer le stockage**, créer un stockage disque nommé `backup` vers ce volume, avec la description `backup sur nas` et la concurrence de **4** demandée. Confirmer que le stockage est en ligne et que son espace libre est celui du LUN, pas de `C:`.
5. Ajouter `SRV-AD1` et `SRV-FIC1` comme serveurs Windows avec agent. En cas d’erreur `0xe00086ce`, contrôler droits et accès réseau, puis appliquer le repli de l’énoncé : copier le dossier `Agents` de la version installée sur le serveur de labo concerné, y lancer `RAWSX64\setup.exe`, puis retenter l’ajout. Ne pas prendre un agent d’une autre version.
6. Créer `srv-ad1 job` vers `backup`, avec complète initiale et chaîne incrémentale pour les sélections compatibles. Inclure l’AD et vérifier que sa **sauvegarde complète** est exploitable en restauration granulaire **GRT**. Créer `srv-fic1 job` en complète vers `backup`, avec exécution initiale ; vérifier les sélections avant de lancer.

**Résultat à vérifier :** stockage iSCSI en ligne, deux agents reconnus, deux complètes lancées puis terminées sans erreur bloquante, points visibles et utilisateur de test sélectionnable dans le point AD. Un job simplement « démarré » ne suffit pas.  
**Preuves :** cible iSCSI, destination du stockage, historique des deux jobs et écran du catalogue AD.  
[Options AD et GRT (Veritas)](https://www.veritas.com/content/support/en_US/doc/59226269-167329222-0/v53930710-167329222)

[Énoncé](installation.md) · [Cours](../../../modules/16-sauvegarde-et-restauration/module-02-types-de-sauvegarde.md)
