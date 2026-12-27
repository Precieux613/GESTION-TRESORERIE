# 10. PLAN DE TESTS ET VALIDATION DU LOGICIEL

## 1. Introduction

Les tests logiciels constituent une étape essentielle dans le développement de GESTION-TRESORERIE.

Ils permettent de vérifier que les fonctionnalités développées répondent aux besoins définis dans le cahier des charges et respectent les règles de gestion.

L'objectif est de détecter les anomalies, de corriger les erreurs et de garantir la fiabilité des opérations financières.

## 2. Objectifs des tests

Les tests auront pour objectifs de :

- Vérifier le bon fonctionnement des fonctionnalités.
- Contrôler la validité des informations saisies.
- Vérifier l'exactitude des calculs de soldes.
- Contrôler les recettes, les dépenses et les virements.
- Vérifier la cohérence des données dans SQLite.
- Détecter les anomalies de fonctionnement.
- Vérifier la sécurité des opérations.
- Valider la qualité générale de l'application.

## 3. Stratégie de tests

Le projet utilisera plusieurs niveaux de tests.

### 3.1. Tests unitaires

Les tests unitaires permettront de vérifier séparément les différentes fonctions du programme.

Exemples :
- Calcul du solde d'un compte.
- Vérification d'un montant.
- Enregistrement d'une recette.
- Validation d'une dépense.
- Vérification d'un virement.

### 3.2. Tests d'intégration

Les tests d'intégration permettront de vérifier que les différents modules fonctionnent correctement ensemble.

Exemples :
- Vérifier qu'une recette enregistrée modifie le solde du compte concerné.
- Vérifier qu'une dépense est prise en compte dans le tableau de bord.
- Vérifier qu'un virement modifie correctement les soldes des deux comptes.
- Vérifier que les rapports utilisent les données enregistrées dans la base de données.

### 3.3. Tests fonctionnels

Les tests fonctionnels permettront de vérifier que chaque fonctionnalité respecte les exigences du cahier des charges.

Exemples :
- Ajouter un compte.
- Enregistrer une recette.
- Enregistrer une dépense.
- Effectuer un virement.
- Consulter un rapport financier.

### 3.4. Tests de validation

Les tests de validation permettront de vérifier que le logiciel répond aux besoins généraux de l'utilisateur.

Ils porteront notamment sur :
- La simplicité de navigation.
- La facilité d'utilisation.
- La compréhension des messages.
- La cohérence des informations affichées.
- Le respect des fonctionnalités prévues.

## 4. Environnement de test

Les tests seront réalisés dans l'environnement suivant :

| Élément | Technologie |
|---|---|
| Système d'exploitation | Windows 11 |
| Langage | Python 3 |
| Base de données | SQLite |
| Interface graphique | CustomTkinter |
| Éditeur de code | Visual Studio Code |
| Outil de versionnement | Git |
| Dépôt distant | GitHub |

Les tests seront effectués sur une base de données de test afin d'éviter de modifier les données utilisées par l'application.

## 5. Cas de tests fonctionnels

### 5.1. Gestion des comptes

| ID | Scénario | Résultat attendu |
|---|---|---|
| TC01 | Ajouter un compte valide | Le compte est enregistré |
| TC02 | Ajouter un compte sans nom | L'enregistrement est refusé |
| TC03 | Modifier un compte | Les informations sont mises à jour |
| TC04 | Désactiver un compte | Le compte devient inactif |
| TC05 | Consulter les comptes | La liste des comptes s'affiche |

### 5.2. Gestion des recettes

| ID | Scénario | Résultat attendu |
|---|---|---|
| TC06 | Enregistrer une recette valide | La recette est enregistrée |
| TC07 | Saisir un montant nul | L'opération est refusée |
| TC08 | Saisir un montant négatif | L'opération est refusée |
| TC09 | Choisir un compte inexistant | L'opération est refusée |
| TC10 | Consulter les recettes | Les recettes enregistrées s'affichent |

### 5.3. Gestion des dépenses

| ID | Scénario | Résultat attendu |
|---|---|---|
| TC11 | Enregistrer une dépense valide | La dépense est enregistrée |
| TC12 | Dépenser un montant supérieur au solde | L'opération est refusée |
| TC13 | Saisir un montant nul | L'opération est refusée |
| TC14 | Saisir un montant négatif | L'opération est refusée |
| TC15 | Consulter les dépenses | Les dépenses enregistrées s'affichent |

### 5.4. Gestion des virements

| ID | Scénario | Résultat attendu |
|---|---|---|
| TC16 | Effectuer un virement valide | Le transfert est enregistré |
| TC17 | Effectuer un virement supérieur au solde disponible | Le transfert est refusé |
| TC18 | Choisir le même compte comme source et destination | Le transfert est refusé |
| TC19 | Saisir un montant nul | Le transfert est refusé |
| TC20 | Consulter les virements | Les transferts enregistrés s'affichent |

### 5.5. Tableau de bord et rapports

| ID | Scénario | Résultat attendu |
|---|---|---|
| TC21 | Ouvrir le tableau de bord | Les indicateurs financiers s'affichent |
| TC22 | Consulter le solde d'un compte | Le solde est correctement calculé |
| TC23 | Consulter le rapport journalier | Les opérations du jour sont affichées |
| TC24 | Consulter le rapport mensuel | Les totaux du mois sont corrects |
| TC25 | Vérifier les totaux des recettes et dépenses | Les montants correspondent aux opérations enregistrées |

## 6. Tests des règles de gestion

Les règles de gestion suivantes devront être vérifiées :

- Une recette augmente le solde du compte concerné.
- Une dépense diminue le solde du compte concerné.
- Une dépense supérieure au solde disponible est refusée.
- Un virement diminue le solde du compte source.
- Un virement augmente le solde du compte de destination.
- Un virement n'est comptabilisé ni comme recette ni comme dépense.
- Tous les montants doivent être strictement positifs.
- Chaque opération doit être associée à un compte valide.
- Les opérations doivent conserver une date et une description.
- Les soldes affichés doivent correspondre aux opérations enregistrées.

## 7. Exemple de scénario de test complet

Le scénario suivant permet de vérifier le fonctionnement des recettes, des dépenses et des virements.

### Situation initiale

Deux comptes sont créés :

- Caisse principale : 100 000 FCFA.
- Banque : 50 000 FCFA.

### Opérations à effectuer

| Opération | Montant |
|---|---:|
| Recette dans la caisse principale | 30 000 FCFA |
| Dépense dans la caisse principale | 20 000 FCFA |
| Virement de la caisse vers la banque | 40 000 FCFA |

### Résultats attendus

Caisse principale :

100 000 + 30 000 - 20 000 - 40 000 = **70 000 FCFA**

Banque :

50 000 + 40 000 = **90 000 FCFA**

Solde total :

70 000 + 90 000 = **160 000 FCFA**

Ce scénario permettra de vérifier la cohérence des calculs et le traitement des opérations financières.

## 8. Gestion des anomalies

Une anomalie correspond à un comportement inattendu du logiciel.

Chaque anomalie détectée devra être identifiée, analysée et corrigée.

Les anomalies pourront être classées selon leur gravité :

| Niveau | Description |
|---|---|
| Critique | Empêche l'utilisation du logiciel ou compromet les données financières |
| Majeure | Bloque une fonctionnalité importante |
| Mineure | Provoque un problème limité sans empêcher l'utilisation générale |
| Cosmétique | Concerne uniquement la présentation graphique |

Après correction, un nouveau test devra être réalisé afin de vérifier que le problème est résolu.

Des tests de régression seront également effectués pour vérifier que les corrections n'ont pas provoqué de nouvelles anomalies.

## 9. Critères d'acceptation

L'application pourra être considérée comme validée lorsque :

- Les fonctionnalités essentielles seront opérationnelles.
- Les montants incorrects seront refusés.
- Les calculs de soldes seront exacts.
- Les dépenses supérieures au solde disponible seront bloquées.
- Les virements seront correctement traités.
- Les données seront correctement enregistrées dans SQLite.
- Les rapports afficheront des résultats cohérents.
- Les anomalies critiques et majeures seront corrigées.
- L'application sera utilisable dans l'environnement prévu.

## 10. Documentation des résultats de tests

Les résultats des tests seront consignés dans un tableau de suivi.

| ID du test | Résultat obtenu | Statut | Observation |
|---|---|---|---|
| TC01 | À renseigner | Non exécuté | |
| TC02 | À renseigner | Non exécuté | |
| TC03 | À renseigner | Non exécuté | |
| TC06 | À renseigner | Non exécuté | |
| TC11 | À renseigner | Non exécuté | |
| TC16 | À renseigner | Non exécuté | |
| TC21 | À renseigner | Non exécuté | |

Les statuts possibles seront :

- Réussi.
- Échoué.
- Bloqué.
- Non exécuté.

Les résultats réels seront renseignés pendant la phase de tests. Aucun test ne sera déclaré réussi avant son exécution effective.

## 11. Conclusion

Le plan de tests définit les méthodes qui seront utilisées pour vérifier la qualité et le bon fonctionnement de GESTION-TRESORERIE.

Il permettra de contrôler les fonctionnalités, les règles financières, la cohérence des données et la fiabilité des calculs.

Les résultats obtenus serviront à décider si l'application peut être validée et livrée.