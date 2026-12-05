# Proposition de correction · Utilisation du RAID

> **Proposition pédagogique non officielle.** L’ENI fournit l’énoncé, mais aucun corrigé source n’a été retrouvé dans le dossier du module. Ce pas-à-pas n’a pas été exécuté sur la maquette. Les schémas sont explicatifs, pas des captures de test.

[Énoncé](enonces.md) · [Cours](../../../modules/16-sauvegarde-et-restauration/module-04-redondance-de-donnees-raid.md)

## Schéma de repérage

![Comparaison du miroir et du RAID 5 : environ 5 ou 20 Go utiles, et maintien de l’accès avec un seul membre perdu.](../../../assets/images/tp/sauvegarde-corriges/05-raid-miroir-parite.svg)

## Correction expliquée

1. Créer `SRV-FIC2` sous Windows Server 2019 avec **40 Go** de disque système et **2 Gio** de RAM selon l’énoncé. Le disque système ne participe à aucun test. Repérer chaque VHDX de test par son chemin et son numéro Windows. Ne supprimer d’anciennes VM que si elles sont jetables et leur récupération n’est plus nécessaire.
2. **Miroir :** ajouter les disques de **5 et 10 Go**, les initialiser en **GPT** et créer un **volume en miroir** dans Gestion des disques, en acceptant si nécessaire la conversion des seuls disques de test en disques dynamiques. Réponse : environ **5 Go utiles**, limités par le plus petit membre, hors métadonnées et différences d’unités. Créer un volume simple d’environ 5 Go sur le reste du disque de 10 Go. Copier un fichier témoin différent sur chaque volume.
3. Attendre la fin de la synchronisation, puis détacher **seulement le disque de 5 Go** de la VM sans effacer le VHDX. Un détachement à chaud n’est acceptable que si le contrôleur et la configuration le permettent. Le miroir dégradé doit rester lisible. Le volume simple reste aussi lisible dans *ce* scénario parce qu’il est sur le disque de 10 Go encore connecté ; il n’a pas de redondance. Pour simuler un remplacement définitif, retirer seulement le membre **manquant** du miroir, jamais la copie saine ; ajouter le miroir au volume sain avec un nouveau disque assez grand, attendre la synchronisation et vérifier les fichiers.
4. **RAID 5 :** ajouter cinq disques de **5 Go**, les initialiser et créer un volume RAID-5 dans Gestion des disques. Réponse : environ **20 Go utiles**, soit `(5 − 1) × 5 Go`, hors métadonnées et différences d’unités. La parité est répartie. Copier un témoin, attendre l’état sain, détacher un seul disque de test et constater l’état dégradé avec données accessibles. Ajouter un disque de remplacement et utiliser **Réparer le volume** ; ne pas supprimer le volume. Ne retirer l’entrée du disque manquant que si cela ne compromet pas le volume. Attendre l’état sain et comparer le témoin.
5. **Bonus Espaces de stockage :** utiliser des disques de labo neufs et vides, visibles dans le pool primordial et éligibles (`CanPool=True`). Ne pas réutiliser directement des membres dynamiques contenant des données. Dans **Gestionnaire de serveur → Services de fichiers et de stockage → Pools de stockage**, créer le pool, puis un disque virtuel **miroir** ou **parité**, puis un volume. Gestion des disques expose normalement le disque virtuel comme cible de partitionnement ; les membres du pool ne sont plus des volumes indépendants à partitionner. Contrôler leur présence avec `Get-PhysicalDisk` ou le Gestionnaire de serveur. L’affichage dépend de l’état et du pilote ; relever la capacité du disque virtuel au lieu de supposer qu’elle est identique à celle du volume dynamique.

**Résultat à vérifier :** tailles attendues, fichiers toujours lisibles après panne unique, état sain retrouvé après remplacement et reconstruction. Le RAID ne remplace jamais une sauvegarde.  
**Preuves :** capacités relevées, états avant/panne/après et empreintes des fichiers témoins.  
[Gestion des disques (Microsoft)](https://learn.microsoft.com/en-us/troubleshoot/windows-server/backup-and-storage/troubleshoot-disk-management) · [Réparation d’un RAID-5 (Microsoft)](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/repair) · [Espaces de stockage (Microsoft)](https://learn.microsoft.com/windows-server/storage/storage-spaces/deploy-standalone-storage-spaces)

[Énoncé](enonces.md) · [Cours](../../../modules/16-sauvegarde-et-restauration/module-04-redondance-de-donnees-raid.md)
