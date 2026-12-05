# Correction expliquée — Module 03 — Démarrage et services

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

## TP 1 — Cibles systemd

```bash
systemctl get-default                  # graphical.target
man systemd                            # chercher /graphical.target
su -
systemctl set-default multi-user.target
```

Après redémarrage : **console, pas de bureau**. C’est normal, `multi-user.target` est le mode sans graphique.

```bash
systemctl isolate graphical.target     # charge le bureau sans redémarrer
```

## TP 2 — Services SSH et cron

```bash
systemctl status sshd                  # unité /lib/systemd/system/ssh.service, binaire /usr/sbin/sshd
find /etc/ -type f -name "*sshd*conf*" 2>/dev/null   # /etc/ssh/sshd_config
systemctl list-units | grep cron
systemctl stop cron.service
systemctl status cron.service
```

Après redémarrage, cron est **de nouveau actif** : `stop` est temporaire.

```bash
systemctl stop cron.service
systemctl disable cron.service         # plus de lancement au démarrage
systemctl enable cron.service          # retour à l'état par défaut
systemctl start cron
systemctl status cron
```

| Commande | Effet |
|---|---|
| `start` / `stop` | maintenant |
| `enable` / `disable` | aux prochains démarrages |

## Liens

[Retour au TP](index.md) · [Énoncés](enonces.md) · [Corrigés](corrections.md).
