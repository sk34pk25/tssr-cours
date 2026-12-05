# Correction expliquée — Module 10 — Groupes et utilisateurs

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

Les mots de passe sont ceux de l’énoncé (labo) : les saisir avec `passwd`.

## 1. Les groupes d’abord

```bash
groupadd admin
groupadd stagiaires
groupadd documentation
groupadd vip
```

## 2. Les comptes

| Compte | Shell | Principal | Secondaires | Particularité |
|---|---|---|---|---|
| francois | `sh` | admin | stagiaires, documentation | — |
| frederic | `bash` | (par défaut) | documentation, stagiaires | mot de passe à changer |
| fabrice | `bash` | (par défaut) | vip | compte désactivé |

```bash
useradd -m -s /bin/sh -g admin -G stagiaires,documentation francois
passwd francois
id francois

useradd -m -d /home/fred -s /bin/bash -G documentation,stagiaires frederic
passwd frederic
passwd -e frederic          # expiration immédiate du mot de passe
id frederic

useradd -m -s /bin/bash -G vip fabrice
passwd fabrice
usermod -L -e 1 fabrice     # verrouille et expire le compte
```

**Vérifier :** `su - frederic` demande un nouveau mot de passe (annuler avec **Ctrl+C**) ; `su - fabrice` est refusé (compte expiré).

`-m` crée le répertoire, `-g` groupe principal, `-G` secondaires.

!!! warning "Écart de la source, à vérifier"
    Le tableau de la solution annonce `/home/frederic`, la commande crée `/home/fred`.

## Liens

[Retour au TP](index.md) · [Énoncés](enonces.md) · [Corrigés](corrections.md).
