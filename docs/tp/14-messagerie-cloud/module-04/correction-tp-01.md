# Correction expliquée — TP 01 — Déployer Office

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

1. Paramètres des logiciels Office : **interdire** l’installation par les utilisateurs.
2. Télécharger l’*outil de déploiement Office* ; le placer dans un partage (de préférence sur `D:`).
3. Adapter le XML (ou `https://config.office.com/`).
4. Télécharger les sources puis installer :

```powershell
.\setup.exe /download  \\cd01\Office_365\Configuration.xml
.\setup.exe /configure \\cd01\Office_365\Configuration.xml
```

5. Créer un fichier `.cmd` contenant :

```bat
\\cd01\Office_365\setup.exe /configure \\cd01\Office_365\Configuration.xml
```

6. GPO : *Configuration ordinateur → Paramètres Windows → Scripts → Démarrage* → ajouter le script.
7. Sur le poste : `gpupdate /force`, redémarrer.

**Vérifier :** Office est installé.

!!! note "Complément externe au cours, à vérifier"
    Un script de démarrage s’exécute avec le compte de l’ordinateur : le partage doit être lisible par *Ordinateurs du domaine* (le support parle des utilisateurs).

## Liens

[Revenir à l’énoncé](tp-01.md) · [Tous les ateliers](index.md)
