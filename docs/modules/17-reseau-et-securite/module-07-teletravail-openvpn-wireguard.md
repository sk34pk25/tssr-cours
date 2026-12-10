# Module 07 — Connecter les collaborateurs pour le télétravail

Semaine **2/2**.

[Énoncé](../../tp/17-reseau-et-securite/module-07/enonces.md) · [Correction](../../tp/17-reseau-et-securite/module-07/corrections.md) · [Révision](../../revision/17-reseau-et-securite/module-07.md) · [Kahoot — 20 questions](../../kahoot/17-reseau-et-securite-module-07.md)

[Travaux pratiques](../../tp/17-reseau-et-securite/module-07/index.md)

=== "Cours Original"
    **Support de cours original : Inexistant.** Il n’existe pas de support de cours distinct pour ce module : le cours se fait en travaux pratiques. L’énoncé et la correction sont dans les TP ci-dessus.

    [Travaux pratiques](../../tp/17-reseau-et-securite/module-07/index.md)

=== "Cours Optimisé IA"
    Fiche de synthèse tirée des corrections des travaux pratiques, sans ajout extérieur.

    ## Objectif

    Sécuriser les connexions à distance des collaborateurs avec deux VPN sur pfSense : OpenVPN, puis WireGuard.

    ## Notions clés des corrections

    | Notion | Ce que le TP met en place |
    | --- | --- |
    | OpenVPN | Si l’authentification LDAP d’un TP précédent n’existe plus : ajouter et paramétrer une autorité de certification, créer un certificat serveur et mettre en place l’authentification LDAP |
    | Client OpenVPN | Fichier d’installation et de configuration échangé entre binômes, installé sur le client Windows, connexion testée chacun son tour |
    | WireGuard | Paramétrer WireGuard et le pair pour le client de test, renouveler les clés privée et publique, adapter le fichier de configuration |
    | Test | Activer WireGuard et se connecter au serveur web en SSH |

    ## Pièges relevés dans les corrections

    - Si l’authentification LDAP d’un TP précédent n’existe plus, remettre en place l’autorité de certification, le certificat serveur et l’authentification LDAP.
    - Après renouvellement des clés WireGuard, adapter le fichier de configuration sur CLT-NAT.
