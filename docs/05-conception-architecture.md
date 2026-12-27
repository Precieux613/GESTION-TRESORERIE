# DOCUMENT 05 — CONCEPTION ET ARCHITECTURE DU LOGICIEL

## Projet : GESTION-TRESORERIE

**Établissement :** ESGAE  
**Année académique :** 2026-2027  
**UE :** OPS2111 — Introduction au génie logiciel  
**Responsable du projet :** Étudiant  
**Version :** 1.0

---

## 1. Introduction

La conception logicielle consiste à définir l'organisation interne d'une application avant sa réalisation.

Pour le projet GESTION-TRESORERIE, cette étape permet de préparer l'architecture générale, les différents modules, les échanges entre les composants et la structure de la base de données.

L'objectif est d'obtenir une application simple, organisée, évolutive et facile à maintenir.

## 2. Architecture générale

Le logiciel adoptera une architecture en trois couches :

1. Couche présentation : interface graphique.
2. Couche métier : traitement des opérations financières et application des règles de gestion.
3. Couche données : stockage et récupération des informations.

### 2.1 Couche présentation

Cette couche sera développée avec Python et CustomTkinter.

Elle permettra à l'utilisateur de :

- Consulter le tableau de bord.
- Gérer les comptes.
- Enregistrer les recettes.
- Enregistrer les dépenses.
- Effectuer les virements.
- Consulter les rapports.

### 2.2 Couche métier

Cette couche contiendra les règles de gestion et les traitements.

Elle sera chargée de :

- Vérifier les montants.
- Calculer les soldes.
- Contrôler les dépenses.
- Effectuer les virements.
- Vérifier la cohérence des opérations.
- Préparer les données destinées aux rapports.

### 2.3 Couche données

Cette couche utilisera SQLite pour enregistrer les informations.

Elle contiendra notamment :

- Les utilisateurs.
- Les comptes financiers.
- Les catégories.
- Les recettes.
- Les dépenses.
- Les virements.
- Les historiques nécessaires.

## 3. Schéma de l'architecture

```text
+--------------------------------------+
|          UTILISATEUR                 |
+--------------------------------------+
                  |
                  v
+--------------------------------------+
|       COUCHE PRESENTATION            |
|          CustomTkinter               |
|                                      |
| Tableau de bord - Comptes            |
| Recettes - Dépenses - Virements      |
| Historique - Rapports - Paramètres   |
+--------------------------------------+
                  |
                  v
+--------------------------------------+
|          COUCHE METIER               |
|                                      |
| Gestion des comptes                  |
| Gestion des opérations               |
| Calcul des soldes                    |
| Contrôle des dépenses                |
| Gestion des virements                |
+--------------------------------------+
                  |
                  v
+--------------------------------------+
|          COUCHE DONNEES              |
|               SQLite                 |
|                                      |
| Utilisateurs - Comptes               |
| Catégories - Opérations              |
+--------------------------------------+
```

## 4. Organisation des modules

L'application sera divisée en plusieurs modules indépendants.

| Module | Responsabilité |
|---|---|
| Tableau de bord | Présenter la situation financière. |
| Comptes | Gérer les comptes financiers. |
| Recettes | Enregistrer les entrées d'argent. |
| Dépenses | Enregistrer les sorties d'argent. |
| Virements | Transférer de l'argent entre comptes. |
| Historique | Consulter les opérations. |
| Rapports | Produire les synthèses financières. |
| Utilisateurs | Gérer les accès et les rôles. |
| Paramètres | Configurer l'application. |
| Sauvegardes | Sauvegarder et restaurer les données. |

## 5. Conception de la base de données

La base de données sera créée avec SQLite.

### 5.1 Table utilisateurs

| Champ | Type | Description |
|---|---|---|
| id | INTEGER | Identifiant de l'utilisateur. |
| nom | TEXT | Nom de l'utilisateur. |
| nom_utilisateur | TEXT | Identifiant de connexion unique. |
| mot_de_passe | TEXT | Empreinte sécurisée du mot de passe. |
| role | TEXT | Rôle de l'utilisateur. |

### 5.2 Table comptes

| Champ | Type | Description |
|---|---|---|
| id | INTEGER | Identifiant du compte. |
| nom | TEXT | Nom du compte. |
| type | TEXT | Caisse, banque ou autre. |
| solde_initial | REAL | Solde au démarrage du suivi. |
| date_creation | TEXT | Date de création. |
| actif | INTEGER | État du compte. |

### 5.3 Table categories

| Champ | Type | Description |
|---|---|---|
| id | INTEGER | Identifiant de la catégorie. |
| nom | TEXT | Nom de la catégorie. |
| type | TEXT | Recette ou dépense. |

### 5.4 Table recettes

| Champ | Type | Description |
|---|---|---|
| id | INTEGER | Identifiant de la recette. |
| compte_id | INTEGER | Compte concerné. |
| categorie_id | INTEGER | Catégorie de la recette. |
| montant | REAL | Montant reçu. |
| date_operation | TEXT | Date de la recette. |
| description | TEXT | Description de l'opération. |

### 5.5 Table depenses

| Champ | Type | Description |
|---|---|---|
| id | INTEGER | Identifiant de la dépense. |
| compte_id | INTEGER | Compte concerné. |
| categorie_id | INTEGER | Catégorie de la dépense. |
| montant | REAL | Montant dépensé. |
| date_operation | TEXT | Date de la dépense. |
| description | TEXT | Description de l'opération. |

### 5.6 Table virements

| Champ | Type | Description |
|---|---|---|
| id | INTEGER | Identifiant du virement. |
| compte_source_id | INTEGER | Compte de départ. |
| compte_destination_id | INTEGER | Compte destinataire. |
| montant | REAL | Montant transféré. |
| date_operation | TEXT | Date du virement. |
| description | TEXT | Description du transfert. |

## 6. Relations entre les tables

Les principales relations seront les suivantes :

- Un utilisateur peut effectuer plusieurs opérations.
- Un compte peut posséder plusieurs recettes.
- Un compte peut posséder plusieurs dépenses.
- Une catégorie peut être associée à plusieurs recettes ou dépenses.
- Un compte peut être source de plusieurs virements.
- Un compte peut être destinataire de plusieurs virements.

Les relations seront matérialisées par des clés primaires et des clés étrangères dans SQLite.

## 7. Règles techniques de conception

Les principes suivants seront appliqués :

- Utiliser des clés primaires pour identifier les enregistrements.
- Utiliser des clés étrangères pour relier les tables.
- Activer le contrôle des clés étrangères dans SQLite.
- Valider les données avant leur enregistrement.
- Utiliser des transactions pour les opérations financières sensibles.
- Éviter les doublons.
- Séparer l'interface graphique des traitements métier.
- Conserver les opérations de manière cohérente.

Les montants financiers devront être manipulés avec une précision adaptée, de préférence en unités monétaires entières pour éviter les erreurs d'arrondi.

## 8. Organisation prévisionnelle du projet

Le code source sera organisé de la manière suivante :

```text
GESTION-TRESORERIE/
|
|-- docs/
|   |-- 01-cadrage-faisabilite.md
|   |-- 02-etude-cycle-de-vie.md
|   |-- 03-ingenierie-exigences.md
|   |-- 04-cahier-des-charges.md
|   |-- 05-conception-architecture.md
|
|-- src/
|   |-- main.py
|   |-- database.py
|   |-- gui.py
|   |-- accounts.py
|   |-- income.py
|   |-- expenses.py
|   |-- transfers.py
|   |-- reports.py
|   |-- users.py
|   |-- backups.py
|
|-- tests/
|   |-- test_accounts.py
|   |-- test_income.py
|   |-- test_expenses.py
|   |-- test_transfers.py
|
|-- backups/
|
|-- README.md
|-- .gitignore
```

Cette organisation est prévisionnelle et pourra être adaptée pendant le développement.

## 9. Sécurité de la conception

La conception devra prendre en compte :

- Le stockage sécurisé des mots de passe sous forme d'empreintes.
- La vérification des autorisations.
- La validation des entrées utilisateur.
- La protection contre les opérations financières incohérentes.
- La sauvegarde régulière de la base de données.
- La traçabilité des opérations importantes.

## 10. Évolutivité

L'architecture devra permettre d'ajouter progressivement de nouvelles fonctionnalités, notamment :

- Les prévisions de trésorerie.
- Les exports PDF et Excel.
- Les graphiques financiers.
- Une gestion plus avancée des utilisateurs.
- Des fonctions supplémentaires de contrôle.

## 11. Conclusion

La conception proposée définit une architecture organisée en trois couches, une séparation des modules et une première structure de base de données.

Elle constitue une base technique pour commencer la réalisation du logiciel GESTION-TRESORERIE.

Les modèles et structures présentés pourront être affinés avant leur implémentation définitive.