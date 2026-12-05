# Correction expliquée — Module 12 — TP1 Journalisation

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

## I — Chercher dans les journaux

```bash
cd /var/log
ls -lrt                                  # derniers fichiers modifiés
mkdir -p /adm
grep opened auth.log | grep -v CRON > /adm/sessions.txt
journalctl | grep sda                    # nombre de secteurs et taille
journalctl --dmesg | grep sda            # journal du noyau seul
```

## II — rsyslog

Dans `/etc/rsyslog.conf` : activer la ligne `cron`, la diriger vers le nouveau fichier, ajouter les avertissements.

```text
cron.*    /adm/logs/cron.log
*.warn    /adm/logs/warning.log
```

```bash
mkdir /adm/logs
systemctl restart rsyslog
```

## III — Tester

```bash
logger -p kern.warn "TEST Message Noyau niveau Avertissement"
logger -p cron.warn "TEST Message Cron niveau Avertissement"
logger -p cron.info "TEST Message Cron niveau Info"
cat /adm/logs/warning.log
cat /adm/logs/cron.log
```

| Message | `warning.log` | `cron.log` |
|---|---|---|
| cron.warn | ✅ | ✅ |
| cron.info | ❌ | ✅ |

!!! warning "Écart de la source, à vérifier"
    Le support écrit le fichier tantôt `warnings.log`, tantôt `warning.log`.

## Liens

[Retour au TP](index.md) · [Énoncés](enonces.md) · [Corrigés](corrections.md).
