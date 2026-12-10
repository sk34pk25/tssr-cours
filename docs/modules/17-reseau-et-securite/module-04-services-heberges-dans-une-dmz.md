# Module 04 — Services hébergés dans une DMZ

Semaine **1/2**.

[Énoncé](../../tp/17-reseau-et-securite/module-04/enonces.md) · [Correction](../../tp/17-reseau-et-securite/module-04/corrections.md) · [Révision](../../revision/17-reseau-et-securite/module-04.md) · [Kahoot — 20 questions](../../kahoot/17-reseau-et-securite-module-04.md)

[Travaux pratiques](../../tp/17-reseau-et-securite/module-04/index.md)

=== "Cours Original"
    **Support de cours original : Inexistant.** Il n’existe pas de support de cours distinct pour ce module : le cours se fait en travaux pratiques. L’énoncé et la correction sont dans les TP ci-dessus.

    [Travaux pratiques](../../tp/17-reseau-et-securite/module-04/index.md)

=== "Cours Optimisé IA"
    Fiche de synthèse tirée des corrections des travaux pratiques, sans ajout extérieur.

    ## Objectif

    Héberger un service web dans la DMZ et le rendre accessible depuis l’intérieur comme depuis l’extérieur.

    **Illustration IA / externe au cours — schéma pédagogique de synthèse.**

    **Schéma — les deux chemins d'accès au serveur web en DMZ**

    ```mermaid
    flowchart TD
        D1["Depuis l'extérieur — accès avec l'IP du WAN"]
        D2["Redirection NAT depuis le WAN"]
        D3["Depuis l'intérieur — URL avec le FQDN extra.votrenom.lab"]
        D4["Serveur web Apache hébergé dans la DMZ"]
        D1 --> D2 --> D4
        D3 --> D4
    ```

    ## Notions clés des corrections

    | Notion | Ce que le TP met en place |
    | --- | --- |
    | Serveur web en DMZ | Déployer le serveur Apache du TP et adapter `/etc/hosts` et `/etc/resolv.conf` |
    | DNS | Enregistrement pour `extra.votrenom.lab` et alias d’URL correspondant |
    | Publication | Redirection NAT depuis le WAN pour accéder au site web depuis l’extérieur |
    | Tests | URL en interne avec le FQDN, accès depuis l’extérieur avec l’IP du WAN |

    ## Pièges relevés dans les corrections

    - Attention aux règles de pare-feu.
    - Le TP teste les deux chemins : interne avec le FQDN, externe avec l’IP du WAN.
