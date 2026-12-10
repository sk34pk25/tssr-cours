# Module 06 — Certificats autosignés et PKI privée ADCS

Semaine **2/2**.

[TP6 · Énoncé](../../tp/17-reseau-et-securite/module-06/tp6/enonces.md) · [TP6 · Correction](../../tp/17-reseau-et-securite/module-06/tp6/corrections.md) · [TP7 · Énoncé](../../tp/17-reseau-et-securite/module-06/tp7/enonces.md) · [TP7 · Correction](../../tp/17-reseau-et-securite/module-06/tp7/corrections.md) · [Révision](../../revision/17-reseau-et-securite/module-06.md) · [Kahoot — 20 questions](../../kahoot/17-reseau-et-securite-module-06.md)

[Travaux pratiques](../../tp/17-reseau-et-securite/module-06/index.md)

=== "Cours Original"
    **Support de cours original : Inexistant.** Il n’existe pas de support de cours distinct pour ce module : le cours se fait en travaux pratiques. L’énoncé et la correction sont dans les TP ci-dessus.

    [Travaux pratiques](../../tp/17-reseau-et-securite/module-06/index.md)

=== "Cours Optimisé IA"
    Fiche de synthèse tirée des corrections des travaux pratiques, sans ajout extérieur.

    ## Objectif

    Sécuriser les sites web en HTTPS : d’abord avec des certificats autosignés (TP6, Apache, IIS et pfSense), puis avec une PKI privée ADCS qui centralise les certificats (TP7).

    ## Notions clés des corrections

    | Notion | Ce que le TP met en place |
    | --- | --- |
    | TP6 · Sites | Publier deux sites sur IIS et deux sites sur SRV-WEB (Apache), tester depuis les postes clients |
    | TP6 · Autosigné | Côté IIS, créer un certificat autosigné pour les deux sites ; côté SRV-WEB (Apache), créer des certificats autosignés pour les deux sites ; modifier la configuration des sites et retester en HTTPS depuis les clients |
    | TP6 · OpenSSL | Exemple du TP : `openssl genrsa -out internet.votrenom.lab.key 2048` |
    | TP7 · PKI ADCS | Infrastructure à clés publiques sur le serveur Windows : autorité de certification du domaine, certificats signés par le CA de SRV-CD pour les sites et le routeur |

    ## Pièges relevés dans les corrections

    - Dans le TP7, l’objectif est un certificat de confiance émis par le CA de SRV-CD, avec un site fiable (le cadenas).
    - Tester l’accès aux sites depuis les postes clients après chaque changement de certificat.
