# Correction expliquée — Module 06 — Le service DNS

À ouvrir après une tentative. La transcription du corrigé et ses captures restent dans **Cours Original**.

## TP 1 — Résolveur

1. Installer le rôle DNS sur `W19-DNS` ; le serveur s’utilise lui-même.

| Étape | Noms publics | Noms du centre (`ad.campus-formation.test`) |
|---|---|---|
| Sans redirecteur | ❌ selon le support | ❌ |
| Avec redirecteurs du centre | ✅ | ✅ |

2. Afficher puis vider le cache ; configurer les redirecteurs ; réafficher : le cache se remplit au fil des demandes.
3. Distribuer ce DNS par DHCP ; vérifier depuis un client.

!!! warning "Proposé, à vérifier"
    Un DNS Windows sans redirecteur utilise normalement les *indications de racine* : l’échec sur les noms publics dépend du réseau du labo (complément externe au cours).

## TP 2 — Hébergeur

1. Sur le serveur qui héberge le DHCP : rôle DNS, zone directe `infraXX.net`, zone inverse de VMnet10, enregistrements des serveurs.
2. Tester : `nslookup -q=soa <domaine>` et `nslookup -q=ns <domaine>`.
3. Clients : ce second serveur en DNS préféré, suffixe du domaine.
4. Le 2e serveur redirige l’extérieur **uniquement vers le 1er** et sait résoudre `infraXX.net`.

**Vérifier :** FQDN et nom court ; domaines internes ✅, fournis ✅, publics ✅.

## TP 3 — Mises à jour dynamiques et redondance

1. Zone → *Général* → *Mises à jour dynamiques* : le support choisit **Nonsecure and secure** (acceptable en labo seulement).
2. Client : *carte → IPv4 → Avancé → DNS*, suffixe principal. DHCP → *IPv4 → Propriétés → DNS* : activer l’inscription.
3. Enregistrements observés : **A** et **TXT**.
4. Transfert de zone : sur le principal, autoriser l’IP de l’autre serveur ; sur l’autre, créer une zone **secondaire** pointant vers le principal.
5. Clients : préféré = DNS de leur réseau, auxiliaire = l’autre. Les deux suffixes : par option DHCP.

**Vérifier :** un nouvel enregistrement apparaît sur le secondaire. DNS 1 arrêté, depuis le réseau 2 : noms du réseau 1 ✅, du réseau 2 ✅, publics ✅ avec le DNS du centre en redirecteur.

## TP 4 — Délégations

1. Zone principale `formation.test`.
2. Niveau 3 (ex. `nantes.formation.test`) : clic droit → **Nouvelle délégation**.
3. Niveau 4 (ex. `res.nantes.formation.test`) : créer des enregistrements de test.
4. Chaque serveur gère un domaine et assure la redondance ; noter nom, gestionnaire, IP des serveurs.
5. Paramétrer chaque serveur pour résoudre parents et enfants.

**Vérifier :** interroger l’un puis l’autre serveur ; dessiner les chaînes de résolution.

## Liens

- [Activités du module](index.md)
- [Cours](../../../modules/09-services-reseaux-en-environnement-microsoft/module-06-module-06.md)
