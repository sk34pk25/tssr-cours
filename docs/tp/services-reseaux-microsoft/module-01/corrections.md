# Correction expliquée — Module 01 — Administration Windows

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

## TP 1 — Installation et configuration initiale

1. Créer `VM_Modele_2019` et `VM_Modele_W10` (disque 32 Go, RAM 2 Go, réseau *bridge*), sous `D:\Machines_Virtuelles\Modeles\`.
2. Installer les VMware Tools, passer **sysprep**, éteindre, ranger les modèles dans un dossier à ne pas démarrer.
3. Cloner puis nommer et adresser :

| VM | Modèle | IP statique |
|---|---|---|
| `W19-CD1` | 2019 | `172.28.10.1` |
| `W19-SRV1` | 2019 | `172.28.10.2` |
| `W10-CLI1` | W10 | `172.28.10.11` |

4. Installer IIS et Sauvegarde Windows Server. Autoriser le Bureau à distance.

**Vérifier :** `http://localhost` affiche la page IIS ; depuis `W10-CLI1`, la connexion fonctionne avec l’outil graphique et avec `mstsc` (`mstsc /?` pour l’aide).

!!! note "Lecture de la source"
    Le support écrit `172.28.10.0/16` ; avec un masque /16, le préfixe réseau est `172.28.0.0/16`.

## TP 2 — Gestion du stockage

Lecteur CD en `L:`, puis trois disques SCSI de 10 Go sur `W19-SRV1`.

| Volume | Type | Taille | Accès | Un disque perdu |
|---|---|---|---|---|
| Données | RAID-5 | environ 6 Go utiles | `D:` | ✅ accessible |
| INFO-TOOLS | miroir, disques 1 et 3 | 4 Go | `C:\INFO-TOOLS` | ✅ accessible |
| Database | bandes (performances) | 8 Go | `E:` | ❌ aucune redondance |

1. Créer les volumes dans **Gestion des disques** et y copier des fichiers témoins.
2. Retirer le disque 3 dans VMware, observer l’état des volumes.
3. Ajouter un disque et réparer. Pour INFO-TOOLS, la capture montre **Ajouter un disque miroir**.

**Vérifier :** volumes redondants sains et fichiers témoins lisibles. Le comportement dépend du disque retiré.

## Liens

- [Activités du module](index.md)
- [Cours](../../../modules/09-services-reseaux-en-environnement-microsoft/module-01-module-01.md)
