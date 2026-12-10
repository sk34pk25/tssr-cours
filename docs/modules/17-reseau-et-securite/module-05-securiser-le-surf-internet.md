# Module 05 — Sécuriser le surf Internet

Semaine **1/2**.

[Énoncé](../../tp/17-reseau-et-securite/module-05/enonces.md) · [Correction](../../tp/17-reseau-et-securite/module-05/corrections.md) · [Révision](../../revision/17-reseau-et-securite/module-05.md) · [Kahoot — 20 questions](../../kahoot/17-reseau-et-securite-module-05.md)

[Travaux pratiques](../../tp/17-reseau-et-securite/module-05/index.md)

=== "Cours Original"
    **Support de cours original : Inexistant.** Il n’existe pas de support de cours distinct pour ce module : le cours se fait en travaux pratiques. L’énoncé et la correction sont dans les TP ci-dessus.

    [Travaux pratiques](../../tp/17-reseau-et-securite/module-05/index.md)

=== "Cours Optimisé IA"
    Fiche de synthèse tirée des corrections des travaux pratiques, sans ajout extérieur.

    ## Objectif

    Mettre en place sur pfSense un proxy avec filtrage web pour contrôler le trafic Internet du réseau client ; le portail captif est le bonus du TP.

    ## Notions clés des corrections

    | Notion | Ce que le TP met en place |
    | --- | --- |
    | Proxy Squid | `Services > Squid Proxy Server`, interface LAN client, cache disque, sauvegarde de chaque onglet |
    | Filtrage | Autoriser le réseau client, interdire le domaine interdit du TP, liste noire et règle bloquant les catégories visées (adulte, jeux, astrologie dans le TP) |
    | Certificat | Télécharger le certificat CA du TP et l’installer sur les clients, puis déclarer le proxy pfSense sur les postes |
    | Portail captif (bonus) | Désactiver Squid Proxy et mettre en place le portail captif pour les clients |
    | Contrôle | Tester un site normal et un site bloqué depuis le client Windows ; vérifier les journaux dans `Status > Proxy Filter` |

    ## Pièges relevés dans les corrections

    - Attention aux règles de pare-feu.
    - Installer le certificat CA du TP sur les clients et déclarer le proxy pfSense sur les postes avant les tests.
