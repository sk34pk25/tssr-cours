# Module 01 — Étudier les flux de sorties vers Internet

Semaine **1/2**.

[Énoncé](../../tp/17-reseau-et-securite/module-01/enonces.md) · [Correction](../../tp/17-reseau-et-securite/module-01/corrections.md) · [Révision](../../revision/17-reseau-et-securite/module-01.md) · [Kahoot — 20 questions](../../kahoot/17-reseau-et-securite-module-01.md)

[Travaux pratiques](../../tp/17-reseau-et-securite/module-01/index.md)

=== "Cours Original"
    **Support de cours original : Inexistant.** Il n’existe pas de support de cours distinct pour ce module : le cours se fait en travaux pratiques. L’énoncé et la correction sont dans les TP ci-dessus.

    [Travaux pratiques](../../tp/17-reseau-et-securite/module-01/index.md)

=== "Cours Optimisé IA"
    Fiche de synthèse tirée des corrections des travaux pratiques, sans ajout extérieur.

    ## Objectif

    Analyser le schéma réseau de l’entreprise, découper l’adressage et déterminer les règles de pare-feu : séparer les réseaux internes et ne contrôler vers Internet que les flux nécessaires.

    ## Notions clés des corrections

    | Notion | Ce que le TP met en place |
    | --- | --- |
    | Segmentation | LAN Client, LAN SRV et LAN DMZ découpés depuis la plage globale `/24` du TP (exemple : Client `/25`, SRV `/26`, DMZ `/26`) |
    | Adressage | Choisir sa colonne dans le fichier d’attribution des plages ; l’IP du routeur est l’avant-dernière de chaque plage |
    | Matrice de flux | Identifier les segments, leurs besoins de communication et les flux entre eux et vers l’extérieur |
    | Moindre ouverture | N’ouvrir que les ports strictement nécessaires aux services, bloquer le trafic non autorisé |
    | Justification | Chaque règle proposée est justifiée par son rôle dans la sécurité globale |

    ## Pièges relevés dans les corrections

    - Les adresses d’exemple de la correction dépendent de la plage attribuée : recalculer avec sa propre colonne.
    - Énoncé et correction ne placent pas les machines aux mêmes rangs : l’énoncé place SRV-WEB, CLT-WIN et CLT-DEB aux 8e, 10e et 12e adresses, la correction aux 7e, 9e et 11e.
