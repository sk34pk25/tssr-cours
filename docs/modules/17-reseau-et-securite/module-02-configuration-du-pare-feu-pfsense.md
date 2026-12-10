# Module 02 — Configuration du pare-feu pfSense

Semaine **1/2**.

[Énoncé](../../tp/17-reseau-et-securite/module-02/enonces.md) · [Correction](../../tp/17-reseau-et-securite/module-02/corrections.md) · [Révision](../../revision/17-reseau-et-securite/module-02.md) · [Kahoot — 20 questions](../../kahoot/17-reseau-et-securite-module-02.md)

[Travaux pratiques](../../tp/17-reseau-et-securite/module-02/index.md)

=== "Cours Original"
    Il n’existe pas de support de cours distinct pour ce module : le cours se fait en travaux pratiques. L’énoncé et la correction sont dans les TP ci-dessus.

    [Travaux pratiques](../../tp/17-reseau-et-securite/module-02/index.md)

=== "Cours Optimisé IA"
    Fiche de synthèse tirée des corrections des travaux pratiques, sans ajout extérieur.

    ## Objectif

    Construire l’infrastructure du TP1 (serveurs, domaine, DHCP, routeur pfSense) et transcrire dans pfSense la politique de la matrice de flux.

    ## Notions clés des corrections

    | Notion | Ce que le TP met en place |
    | --- | --- |
    | SRV-CD | Contrôleur de domaine : AD DS et DNS, redirecteur DNS vers le DNS de la salle |
    | SRV-MBR | Serveur membre joint au domaine, rôle DHCP avec une étendue pour le LAN client |
    | pfSense | Interfaces sur les bons VMnet du schéma, IP et passerelles du plan d’adressage, domaine et DNS renseignés |
    | Règles de pare-feu | Règles du TP1 mises en place côté LAN client et LAN serveur, puis test du bon fonctionnement |

    ## Pièges relevés dans les corrections

    - Modifier les fichiers `Users.csv` et `Groups.csv` avec son nom de domaine avant d’exécuter les scripts d’utilisateurs et de groupes.
    - Vérifier que chaque carte réseau est sur le bon VMnet avant de tester les flux.
    - Les autres règles de la matrice sont effectuées dans les TP suivants : ne pas tout ouvrir dès ce module.
