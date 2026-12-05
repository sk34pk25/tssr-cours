# Proposition de correction · Sauvegarde et restauration avec Veeam

> **Proposition pédagogique non officielle.** L’ENI fournit l’énoncé, mais aucun corrigé source n’a été retrouvé dans le dossier du module. Ce pas-à-pas n’a pas été exécuté sur la maquette. Les schémas sont explicatifs, pas des captures de test.

[Énoncé](enonces.md) · [Cours](../../../modules/16-sauvegarde-et-restauration/module-03-gestion-du-stockage.md)

## Schéma de repérage

![Chronologie Veeam : sauvegarder, vérifier le point, simuler la panne, restaurer, puis ouvrir le partage depuis un client.](../../../assets/images/tp/sauvegarde-corriges/04-restauration-veeam.svg)

## Correction expliquée

1. Dans la maquette, préserver les jeux Backup Exec et prévoir un retour arrière avant de désinstaller Backup Exec sur `Srv-backup`. Installer Veeam Backup & Replication **12** comme prévu. Sur `SRV-HyperV`, limiter l’accès TCP 445 demandé à la machine de sauvegarde sur le réseau de labo. Tester depuis `Srv-backup` avec `Test-NetConnection SRV-HyperV -Port 445` ; cela ne valide pas à lui seul tous les flux nécessaires à Veeam.
2. Dans **Inventory → Add Server**, ajouter `SRV-HyperV` comme hôte Microsoft Hyper-V autonome, avec le compte local de labo prévu et la limite de quatre tâches de la maquette. Vérifier la présence de `SRV-AD1` et `SRV-FIC1`. Repérer où se trouve réellement le **Default Backup Repository** et contrôler son espace libre. Il ne doit pas dépendre du disque virtuel qui sera mis hors service.
3. Dans **Home → Backup Job → Virtual Machine**, nommer le job `SVGD-FIC1`, sélectionner seulement `SRV-FIC1` et le dépôt prévu, puis lancer la complète immédiatement. Pour tester la restauration de données, créer un fichier témoin avant la sauvegarde et relever son empreinte ou son contenu. Confirmer le succès du job et la présence du point de restauration. Noter aussi l’hôte, les volumes, le commutateur, l’IP et le service attendu.
4. Après validation du point, de la cible et du retour arrière, retirer **seulement** la VM jetable `SRV-FIC1` de la maquette Hyper-V. Ne pas supprimer `SRV-AD1` ni le dépôt. Si tu ne peux pas isoler le labo ou garantir un retour arrière, garder l’original et effectuer une restauration sous un autre nom et sur un réseau isolé ; c’est une variante, pas exactement le scénario de l’énoncé.
5. Dans Veeam, utiliser **Entire VM Restore → Microsoft Hyper-V**, choisir le bon point puis l’emplacement d’origine si la maquette le permet. Contrôler l’hôte, les chemins, l’espace libre et le réseau virtuel. Une restauration au même emplacement peut remplacer une VM existante ; ne pas démarrer deux copies de même nom ou de même IP sur le même réseau.
6. Vérifier le succès dans Veeam et la présence de la VM dans Hyper-V. Démarrer si nécessaire, contrôler la session, les volumes, le commutateur, l’IP et le DNS. Depuis un autre poste de labo, ouvrir le partage et vérifier la présence et l’intégrité du fichier témoin.

**Résultat à vérifier :** VM restaurée et service de fichiers opérationnel depuis un client, pas seulement VM démarrée ou ping réussi.  
**Preuves :** point utilisé, historique de la sauvegarde et de la restauration, contrôle réel du partage et du témoin.  
[Restauration complète Hyper-V (Veeam)](https://helpcenter.veeam.com/docs/vbr/userguide/full_recovery_hv.html)

[Énoncé](enonces.md) · [Cours](../../../modules/16-sauvegarde-et-restauration/module-03-gestion-du-stockage.md)
