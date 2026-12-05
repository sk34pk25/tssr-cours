# Proposition de correction · Création de l’infrastructure

> **Proposition pédagogique non officielle.** L’ENI fournit l’énoncé, mais aucun corrigé source n’a été retrouvé dans le dossier du module. Ce pas-à-pas n’a pas été exécuté sur la maquette. Les schémas sont explicatifs, pas des captures de test.

[Énoncé](enonces.md) · [Cours](../../../modules/16-sauvegarde-et-restauration/module-01-concept-enjeux-et-definition.md)

## Schéma de repérage

![Schéma de la maquette : le serveur de sauvegarde teste les deux VM imbriquées dans Hyper-V et le NAS.](../../../assets/images/tp/sauvegarde-corriges/01-maquette.svg)

## Correction expliquée

1. Vérifier la disponibilité d’Hyper-V et l’accès au partage de distribution ENI. Activer le rôle si nécessaire et créer sur `D:` un dossier par VM. Importer le routeur, `Srv-backup`, `SRV-Nas` et `SRV-HyperV`. `SRV-AD1` et `SRV-FIC1` font partie de la maquette imbriquée : ne pas les importer une seconde fois. Dans l’assistant Hyper-V, choisir **Copier la machine virtuelle** pour créer une copie indépendante ; contrôler les emplacements et associer chaque carte au commutateur prévu par le schéma ENI.
2. Démarrer le routeur et `SRV-HyperV`, puis sur celui-ci `SRV-AD1` avant les machines qui utilisent le domaine. Démarrer le NAS, `SRV-FIC1` et `Srv-backup`. Ouvrir les sessions de labo prévues. Depuis `Srv-backup`, contrôler l’adressage avec `ipconfig /all`, les noms avec `Resolve-DnsName` et la connectivité vers `SRV-AD1`, `SRV-FIC1` et le NAS. Si un ping échoue, distinguer DNS, routage et filtrage ; si nécessaire, autoriser seulement le trafic de test sur le réseau de labo, sans couper les pare-feu.
3. Depuis `Srv-backup`, accéder au portail HTTPS du NAS de la maquette. Dans la console TrueNAS/Samba, lancer `sudo wbinfo -t`. Le succès confirme le secret de confiance AD ; sinon vérifier le DNS du domaine, la disponibilité du contrôleur et l’heure. Activer le service iSCSI et confirmer qu’il est actif. Si une cible est configurée, `Test-NetConnection 192.168.30.1 -Port 3260` vérifie l’accès au portail, pas l’existence d’un LUN utilisable.
4. Depuis `SRV-FIC1`, vérifier les pings demandés vers `SRV-AD1`, `Srv-backup` et `truenas`. Si l’IP répond mais pas le nom, traiter d’abord la résolution DNS.

**Résultat à vérifier :** 4 VM importées, 2 VM imbriquées disponibles, sessions ouvertes, tests réseau réalisés dans les deux sens demandés, portail du NAS accessible, test de confiance AD positif et iSCSI actif. Un ping seul ne prouve ni l’intégration AD ni l’accès au stockage.  
**Preuves :** tableau source/destination/résultat des tests et captures des états Hyper-V, NAS et iSCSI.  
[Import de VM Hyper-V (Microsoft)](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/deploy/export-and-import-virtual-machines)

[Énoncé](enonces.md) · [Cours](../../../modules/16-sauvegarde-et-restauration/module-01-concept-enjeux-et-definition.md)
