# Module 03 — Configuration du NAT

Semaine **1/2**.

[Énoncé](../../tp/17-reseau-et-securite/module-03/enonces.md) · [Correction](../../tp/17-reseau-et-securite/module-03/corrections.md) · [Révision](../../revision/17-reseau-et-securite/module-03.md) · [Kahoot — 20 questions](../../kahoot/17-reseau-et-securite-module-03.md)

[Travaux pratiques](../../tp/17-reseau-et-securite/module-03/index.md)

=== "Cours Original"
    **Support de cours original : Inexistant.** Il n’existe pas de support de cours distinct pour ce module : le cours se fait en travaux pratiques. L’énoncé et la correction sont dans les TP ci-dessus.

    [Travaux pratiques](../../tp/17-reseau-et-securite/module-03/index.md)

=== "Cours Optimisé IA"
    Fiche de synthèse tirée des corrections des travaux pratiques, sans ajout extérieur.

    ## Objectif

    Comprendre la redirection NAT dans pfSense : publier un service interne vers l’extérieur de façon contrôlée, ici le bureau à distance vers SRV-MBR.

    ## Notions clés des corrections

    | Notion | Ce que le TP met en place |
    | --- | --- |
    | Règles WAN | Mettre sur la carte WAN les règles de pare-feu prévues au TP1 |
    | Redirection NAT | Rediriger le protocole RDP vers l’alias du serveur SRV-MBR |
    | Bureau à distance | Activer le RDP avec le groupe GG-IT |
    | Test | Depuis le client de test (binôme ou VM CLT-NAT), se connecter en bureau à distance avec un utilisateur du groupe GG-IT ; tester aussi la connexion Internet depuis les réseaux internes |

    ## Pièges relevés dans les corrections

    - Tester avec un utilisateur du groupe autorisé, pas avec un compte quelconque.
    - Pour le client de test CLT-NAT, changer l’adresse IP comme indiqué dans le fichier du TP.
