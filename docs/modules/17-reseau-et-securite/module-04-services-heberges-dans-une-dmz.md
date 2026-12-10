# Module 04 — Services hébergés dans une DMZ

Semaine **1/2**.

[Énoncé](../../tp/17-reseau-et-securite/module-04/enonces.md) · [Correction](../../tp/17-reseau-et-securite/module-04/corrections.md) · [Révision](../../revision/17-reseau-et-securite/module-04.md) · [Kahoot — 20 questions](../../kahoot/17-reseau-et-securite-module-04.md)

[Travaux pratiques](../../tp/17-reseau-et-securite/module-04/index.md)

=== "Cours Original"
    Il n’existe pas de support de cours distinct pour ce module : le cours se fait en travaux pratiques. L’énoncé et la correction sont dans les TP ci-dessus.

    [Travaux pratiques](../../tp/17-reseau-et-securite/module-04/index.md)

=== "Cours Optimisé IA"
    Fiche de synthèse tirée des corrections des travaux pratiques, sans ajout extérieur.

    ## Objectif

    Héberger un service web dans la DMZ et le rendre accessible depuis l’intérieur comme depuis l’extérieur, sans exposer les réseaux internes.

    ## Notions clés des corrections

    | Notion | Ce que le TP met en place |
    | --- | --- |
    | Serveur web en DMZ | Déployer le serveur Apache du TP et adapter `/etc/hosts` et `/etc/resolv.conf` |
    | DNS | Enregistrement pour `extra.votrenom.lab` et alias d’URL correspondant |
    | Publication | Redirection NAT depuis le WAN pour accéder au site web depuis l’extérieur |
    | Tests | URL en interne avec le FQDN, accès depuis l’extérieur avec l’IP du WAN |

    ## Pièges relevés dans les corrections

    - Attention aux règles de pare-feu : la DMZ ne doit pas ouvrir les réseaux internes.
    - Tester les deux chemins, interne (FQDN) et externe (IP WAN), avant de conclure.
