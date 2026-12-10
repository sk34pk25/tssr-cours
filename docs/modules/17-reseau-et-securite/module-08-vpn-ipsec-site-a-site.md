# Module 08 — Connecter les collaborateurs site à site

Semaine **2/2**.

[Énoncé](../../tp/17-reseau-et-securite/module-08/enonces.md) · [Correction](../../tp/17-reseau-et-securite/module-08/corrections.md) · [Révision](../../revision/17-reseau-et-securite/module-08.md) · [Kahoot — 20 questions](../../kahoot/17-reseau-et-securite-module-08.md)

[Travaux pratiques](../../tp/17-reseau-et-securite/module-08/index.md)

=== "Cours Original"
    **Support de cours original : Inexistant.** Il n’existe pas de support de cours distinct pour ce module : le cours se fait en travaux pratiques. L’énoncé et la correction sont dans les TP ci-dessus.

    [Travaux pratiques](../../tp/17-reseau-et-securite/module-08/index.md)

=== "Cours Optimisé IA"
    Fiche de synthèse tirée des corrections des travaux pratiques, sans ajout extérieur.

    ## Objectif

    Relier deux sites distants par un tunnel VPN IPsec entre deux pfSense, et valider la connectivité entre leurs réseaux locaux.

    ## Notions clés des corrections

    | Notion | Ce que le TP met en place |
    | --- | --- |
    | Phase 1 (IKE) | Créée sur les deux pfSense |
    | Phase 2 (ESP) | Configurée sur les deux pfSense, avec les réseaux locaux et distants définis |
    | Règles de pare-feu | Autoriser le trafic entre les réseaux locaux des deux sites |
    | Validation | État du tunnel IPsec, test de connectivité entre les réseaux, analyse des journaux |

    ## Pièges relevés dans les corrections

    - Créer la Phase 1 (IKE) et configurer la Phase 2 (ESP) sur les deux pfSense, avec les réseaux locaux et distants définis.
    - Valider par l’état du tunnel IPsec, le test de connectivité entre les réseaux et l’analyse des journaux.
