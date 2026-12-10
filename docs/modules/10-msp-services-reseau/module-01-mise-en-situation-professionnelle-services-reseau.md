# Mise en situation professionnelle : services réseau

!!! info "Ce n’est pas un cours, c’est une mise en situation"
    **Support de cours original : Inexistant.** Une MSP (mise en situation professionnelle) ne s’accompagne pas d’un support de cours : elle réunit plusieurs cours déjà vus dans un seul cas complet, pour tester la capacité à les combiner. Les deux cours principaux sont les services réseau en environnement Microsoft et en environnement Linux ; les autres cours liés sont branchés par étape ci-dessous. Il n’y a donc pas de « cours MSP » à apprendre, mais un énoncé à traiter en mobilisant les cours concernés.

## Ce que la mise en situation mobilise

D’après l’énoncé et la fiche de révision du site :

| Étape | Vérification à préparer |
|---|---|
| Infrastructure | Schéma avec réseaux VMware attendus, interfaces, adresses et tests de connectivité |
| DHCP, DNS et domaine | Baux, options, résolutions directe et inverse, enregistrements AD, ouverture de session |
| Stockage et accès | Tolérance à la perte d’un disque, droits positifs et négatifs, documentation de F: et de Comptabilité |
| GPO | Un contrôle du résultat pour chacun des huit paramètres |
| Redondance | Nouveau bail, résolution via le secondaire, réplication AD et ouverture de session après arrêt successif de chacun des contrôleurs |
| Administration | SSH, RDP, outils RSAT et Windows Admin Center |

Repères déjà notés sur le site : installer AD DS et DNS sur Windows Server 1, tester SSH vers Debian. La durée source indiquée dans l’énoncé est d’environ 4,5 jours ; relever les paramètres fournis (`D`, `XY`, WAN) puis traiter les étapes dans l’ordre.

## Les cours liés à cette MSP

Les deux cours principaux réunis par la mise en situation :

- [Services réseau en environnement Microsoft](../09-services-reseaux-en-environnement-microsoft/index.md) — administration Windows, Active Directory, stratégies de groupe, routage, DHCP, DNS
- [Services réseau en environnement Linux](../15-services-reseau-en-environnement-linux/index.md) — adressage, routage et traduction d’adresses, administration à distance, DNS, DHCP

Branchement par étape de l’énoncé, vers les modules précis à rouvrir :

| Étape de la MSP | Cours liés |
|---|---|
| Infrastructure, adressage, connectivité | [Bases des réseaux — adressage IPv4](../01-bases-reseaux/module-03-l-adressage-ipv4.md) · [Bases des réseaux — premières commandes réseau](../01-bases-reseaux/module-05-les-premieres-commandes-reseau.md) · [Adressage réseau Linux](../15-services-reseau-en-environnement-linux/module-02-adressage-reseau.md) · [Routage et traduction d’adresses](../15-services-reseau-en-environnement-linux/module-03-routage-et-traduction-d-adresses.md) · [Administration Debian — gestion du réseau](../05-administration-debian-gnu-linux/module-05-gestion-du-reseau.md) |
| DHCP, DNS et domaine côté Microsoft | [Active Directory](../09-services-reseaux-en-environnement-microsoft/module-02-module-02.md) · [DHCP Microsoft](../09-services-reseaux-en-environnement-microsoft/module-05-module-05.md) · [DNS Microsoft](../09-services-reseaux-en-environnement-microsoft/module-06-module-06.md) |
| DHCP et DNS côté Linux | [DHCP Linux](../15-services-reseau-en-environnement-linux/module-06-dhcp.md) · [DNS résolveur](../15-services-reseau-en-environnement-linux/module-05-dns-resolveur.md) · [DNS autoritaire sur zone](../15-services-reseau-en-environnement-linux/module-07-dns-autoritaire-sur-zone.md) |
| Stockage et accès | [Systèmes clients — gestion du stockage](../02-systemes-clients-microsoft/module-04-la-gestion-du-stockage.md) · [Sécurité NTFS et ACL](../02-systemes-clients-microsoft/module-06-la-securite-ntfs-et-les-acl.md) · [Partage de ressources](../02-systemes-clients-microsoft/module-08-le-partage-de-ressources.md) · [Administration Windows — stockage du serveur et RAID](../09-services-reseaux-en-environnement-microsoft/module-01-module-01.md) |
| GPO | [Stratégies de groupe](../09-services-reseaux-en-environnement-microsoft/module-03-module-03.md) |
| Redondance | [DHCP Microsoft](../09-services-reseaux-en-environnement-microsoft/module-05-module-05.md) · [DHCP Linux](../15-services-reseau-en-environnement-linux/module-06-dhcp.md) · [Active Directory](../09-services-reseaux-en-environnement-microsoft/module-02-module-02.md) · [DNS Microsoft](../09-services-reseaux-en-environnement-microsoft/module-06-module-06.md) · [DNS autoritaire sur zone](../15-services-reseau-en-environnement-linux/module-07-dns-autoritaire-sur-zone.md) |
| Administration à distance | [Administration à distance Linux (SSH)](../15-services-reseau-en-environnement-linux/module-04-administration-a-distance.md) · [Administration Windows](../09-services-reseaux-en-environnement-microsoft/module-01-module-01.md) |

## Traiter la mise en situation

- [Énoncé fourni, transcrit intégralement](../../tp/10-msp-services-reseau/module-01/enonces.md)
- [Proposition de correction](../../tp/10-msp-services-reseau/module-01/corrections.md) — aucune correction fournie dans le dossier de formation, ce n’est pas une correction officielle
- [Travaux pratiques](../../tp/10-msp-services-reseau/module-01/index.md)
- [Fiche de révision](../../revision/10-msp-services-reseau/module-01-mise-en-situation-professionnelle-services-reseau.md)
