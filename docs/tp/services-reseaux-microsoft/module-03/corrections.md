# Correction expliquée — Module 03 — Stratégies de groupe

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

## Méthode

1. Choisir le paramètre : **ordinateur** ou **utilisateur**.
2. Regrouper les paramètres du même type dans une GPO.
3. Lier la GPO à la bonne UO (ou au domaine).
4. Tester avec un compte concerné.

## Attendus

| Cible | Réglage |
|---|---|
| Tout le domaine | EFS désactivé ; pare-feu désactivé (labo) ; proxy IE `172.28.10.248:8080` |
| Tout le domaine | mot de passe : 5 caractères min., changement tous les 5 jours, sans complexité |
| Commercial | partage Prospects monté à l’ouverture de session |
| Production | imprimante HP installée automatiquement |
| Secrétaires | fond d’écran commun |

## Exemple montré par le support : fond d’écran

`GPO_Secretaire` → *Configuration utilisateur → Stratégies → Modèles d’administration → Bureau → Bureau → Papier peint du Bureau* → **Activé**, chemin du fichier, style *Center*. Lien sur l’UO `SECRETAIRE`, filtrage *Utilisateurs authentifiés*, pas de filtre WMI.

**Vérifier (complément) :** `gpupdate /force` puis `gpresult /r` sur le client.

!!! note "Lecture de la source"
    Le support détaille seulement le fond d’écran. Il cite une imprimante M477 alors que le module 2 parle de M274 : à vérifier.

## Liens

- [Activités du module](index.md)
- [Cours](../../../modules/09-services-reseaux-en-environnement-microsoft/module-03-module-03.md)
