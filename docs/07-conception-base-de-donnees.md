# 07. CONCEPTION DE LA BASE DE DONNÉES

## 1. Introduction

La base de données constitue un élément essentiel de l'application GESTION-TRESORERIE. Elle permet de stocker, organiser et retrouver les informations nécessaires au suivi des opérations financières d'une entreprise.

Le système utilisera **SQLite** comme système de gestion de base de données.

L'objectif est de garantir la cohérence, la sécurité et la fiabilité des informations financières.

## 2. Choix du système de gestion de base de données

Le choix de SQLite repose sur les raisons suivantes :

- Installation simple et rapide.
- Fonctionnement sans serveur externe.
- Stockage des données dans un fichier local.
- Bonne intégration avec Python.
- Adaptation aux applications de bureau.
- Possibilité de sauvegarder facilement la base de données.

Le fichier de base de données sera nommé `tresorerie.db`.

## 3. Présentation des tables

La base de données comportera initialement six tables principales :

1. `utilisateurs` : informations des personnes autorisées à utiliser l'application.
2. `comptes` : comptes financiers de l'entreprise.
3. `categories` : catégories de recettes et de dépenses.
4. `recettes` : opérations qui augmentent les soldes.
5. `depenses` : opérations qui diminuent les soldes.
6. `virements` : transferts d'argent entre deux comptes.

## 4. Description des tables

### 4.1. Table utilisateurs

Cette table permet de gérer les utilisateurs de l'application.

| Champ | Type | Description |
|---|---|---|
| id | INTEGER | Identifiant unique |
| nom | TEXT | Nom de l'utilisateur |
| nom_utilisateur | TEXT | Identifiant de connexion unique |
| mot_de_passe_hash | TEXT | Mot de passe sous forme hachée |
| role | TEXT | Rôle de l'utilisateur |
| actif | INTEGER | État du compte utilisateur |
| date_creation | TEXT | Date de création |

### 4.2. Table comptes

Cette table contient les différents comptes financiers de l'entreprise.

| Champ | Type | Description |
|---|---|---|
| id | INTEGER | Identifiant unique |
| nom | TEXT | Nom du compte |
| type | TEXT | Type de compte |
| solde_initial | INTEGER | Solde au démarrage du suivi |
| date_creation | TEXT | Date de création |
| actif | INTEGER | État du compte |

Exemples de comptes :
- Caisse principale.
- Banque.
- Caisse secondaire.

### 4.3. Table categories

Cette table permet de classer les recettes et les dépenses.

| Champ | Type | Description |
|---|---|---|
| id | INTEGER | Identifiant unique |
| nom | TEXT | Nom de la catégorie |
| type | TEXT | Recette ou Dépense |
| actif | INTEGER | État de la catégorie |

Exemples de catégories :
- Ventes.
- Prestations de services.
- Loyer.
- Transport.
- Fournitures.
- Salaires.

### 4.4. Table recettes

Cette table enregistre les entrées d'argent dans les comptes.

| Champ | Type | Description |
|---|---|---|
| id | INTEGER | Identifiant unique |
| compte_id | INTEGER | Compte concerné |
| categorie_id | INTEGER | Catégorie de la recette |
| utilisateur_id | INTEGER | Utilisateur ayant enregistré l'opération |
| montant | INTEGER | Montant de la recette |
| date_operation | TEXT | Date de l'opération |
| description | TEXT | Description de la recette |

### 4.5. Table depenses

Cette table enregistre les sorties d'argent.

| Champ | Type | Description |
|---|---|---|
| id | INTEGER | Identifiant unique |
| compte_id | INTEGER | Compte concerné |
| categorie_id | INTEGER | Catégorie de la dépense |
| utilisateur_id | INTEGER | Utilisateur ayant enregistré l'opération |
| montant | INTEGER | Montant de la dépense |
| date_operation | TEXT | Date de l'opération |
| description | TEXT | Description de la dépense |

### 4.6. Table virements

Cette table permet d'enregistrer les transferts d'argent entre deux comptes.

| Champ | Type | Description |
|---|---|---|
| id | INTEGER | Identifiant unique |
| compte_source_id | INTEGER | Compte de départ |
| compte_destination_id | INTEGER | Compte de destination |
| utilisateur_id | INTEGER | Utilisateur ayant effectué le virement |
| montant | INTEGER | Montant transféré |
| date_operation | TEXT | Date du virement |
| description | TEXT | Description du virement |

## 5. Clés primaires et clés étrangères

Chaque table possède une clé primaire appelée `id`.

Les clés étrangères permettent d'établir les relations entre les tables.

Les principales relations sont :

- Une recette appartient à un compte.
- Une recette possède une catégorie.
- Une recette est enregistrée par un utilisateur.
- Une dépense appartient à un compte.
- Une dépense possède une catégorie.
- Une dépense est enregistrée par un utilisateur.
- Un virement possède un compte source et un compte de destination.
- Un virement est effectué par un utilisateur.

## 6. Contraintes d'intégrité

Pour garantir la fiabilité des données, les règles suivantes seront appliquées :

- Chaque identifiant doit être unique.
- Le nom d'utilisateur doit être unique.
- Le montant d'une recette doit être strictement positif.
- Le montant d'une dépense doit être strictement positif.
- Le montant d'un virement doit être strictement positif.
- Le compte source et le compte de destination d'un virement doivent être différents.
- Une dépense ne doit pas dépasser le solde disponible du compte.
- Une opération doit obligatoirement être associée à un compte et à un utilisateur.
- Les références utilisées doivent exister dans les tables concernées.

Les clés étrangères seront activées dans chaque connexion SQLite avec `PRAGMA foreign_keys = ON`.

Les comptes, catégories et utilisateurs associés à des opérations financières ne devront pas être supprimés directement. Leur désactivation sera privilégiée afin de préserver l'historique.

## 7. Règles de calcul des soldes

Le solde disponible d'un compte sera calculé à partir de son solde initial et des opérations financières enregistrées.

**Formule :**

Solde disponible = Solde initial + Total des recettes - Total des dépenses - Total des virements sortants + Total des virements entrants.

Les virements ne seront pas considérés comme des recettes ou des dépenses dans les rapports financiers.

Les montants seront enregistrés en nombres entiers afin d'éviter les erreurs de calcul liées aux nombres décimaux.

## 8. Gestion des transactions financières

Les opérations financières devront être traitées de manière cohérente.

Lorsqu'un utilisateur effectue un virement :

1. Le système vérifie que les deux comptes existent et sont actifs.
2. Le système vérifie que le montant est positif.
3. Le système vérifie que le compte source possède un solde suffisant.
4. Le virement est enregistré dans la base de données.
5. Le solde du compte source diminue et celui du compte de destination augmente lors du calcul des soldes.

L'enregistrement devra être effectué dans une transaction SQLite afin d'éviter qu'une opération soit partiellement enregistrée.

En cas d'erreur, la transaction sera annulée.

## 9. Sécurité et traçabilité

La base de données devra respecter plusieurs règles de sécurité :

- Les mots de passe ne seront jamais enregistrés en clair.
- Les opérations seront associées à l'utilisateur qui les a enregistrées.
- Les opérations financières ne devront pas être supprimées sans contrôle.
- Les comptes inactifs ne pourront plus recevoir de nouvelles opérations.
- Les accès à la base de données seront contrôlés par l'application.
- Les sauvegardes permettront de récupérer les informations en cas de problème.

Une table supplémentaire de journalisation pourra être ajoutée dans une version ultérieure pour conserver l'historique détaillé des modifications.

## 10. Sauvegarde et restauration

La base de données devra faire l'objet de sauvegardes régulières.

Les sauvegardes seront stockées dans le dossier `backups`.

Le système devra permettre :

- De créer une sauvegarde de la base de données.
- De conserver plusieurs copies de sauvegarde.
- De restaurer une sauvegarde en cas de perte ou de corruption des données.

La sauvegarde devra utiliser un mécanisme compatible avec SQLite afin de garantir la cohérence des données.

## 11. Évolution de la base de données

La structure initiale pourra évoluer selon les besoins du projet.

Les futures versions pourront intégrer :

- Un journal détaillé des actions.
- La gestion des budgets.
- Les prévisions de trésorerie.
- La gestion avancée des utilisateurs et permissions.
- La synchronisation entre plusieurs appareils.

Toute modification de structure devra être documentée et testée avant son utilisation.

## 12. Conclusion

La conception de cette base de données constitue une étape importante dans la réalisation de GESTION-TRESORERIE.

Elle fournit une structure organisée pour gérer les utilisateurs, les comptes, les recettes, les dépenses et les virements.

L'utilisation de SQLite permettra de disposer d'une base de données simple, fiable et adaptée à la première version de l'application.