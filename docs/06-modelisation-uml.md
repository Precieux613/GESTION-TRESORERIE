# DOCUMENT 06 — MODÉLISATION UML

## Projet : GESTION-TRESORERIE

**Établissement :** ESGAE  
**Année académique :** 2026-2027  
**UE :** OPS2111 — Introduction au génie logiciel  
**Responsable du projet :** Étudiant  
**Version :** 1.0

---

## 1. Introduction

UML (Unified Modeling Language) est un langage de modélisation utilisé pour représenter visuellement la structure et le fonctionnement d'un système informatique.

Dans le cadre du projet GESTION-TRESORERIE, UML permettra de représenter les acteurs, les fonctionnalités, les classes et les échanges entre les différents composants du logiciel.

Trois diagrammes principaux seront étudiés :

- Diagramme de cas d'utilisation.
- Diagramme de classes.
- Diagramme de séquence.

## 2. Diagramme de cas d'utilisation

### 2.1 Objectif

Le diagramme de cas d'utilisation présente les interactions entre les utilisateurs et le logiciel.

Il permet d'identifier les principales fonctionnalités accessibles aux différents acteurs.

### 2.2 Acteurs

| Acteur | Responsabilité |
|---|---|
| Directeur | Consulter le tableau de bord et les rapports. |
| Trésorier | Gérer les comptes, recettes, dépenses et virements. |
| Comptable | Consulter les opérations et les rapports. |
| Caissier | Enregistrer les recettes et les dépenses autorisées. |
| Administrateur | Gérer les utilisateurs et les paramètres. |

### 2.3 Représentation du diagramme

```mermaid
flowchart LR
    D[Directeur]
    T[Trésorier]
    C[Comptable]
    CA[Caissier]
    A[Administrateur]

    subgraph SYS["GESTION-TRESORERIE"]
        U1((Consulter le tableau de bord))
        U2((Gérer les comptes))
        U3((Enregistrer une recette))
        U4((Enregistrer une dépense))
        U5((Effectuer un virement))
        U6((Consulter l'historique))
        U7((Générer des rapports))
        U8((Gérer les utilisateurs))
        U9((Sauvegarder les données))
    end

    D --> U1
    D --> U7
    T --> U2
    T --> U3
    T --> U4
    T --> U5
    T --> U6
    C --> U6
    C --> U7
    CA --> U3
    CA --> U4
    A --> U8
    A --> U9
```

### 2.4 Interprétation

Le diagramme montre que chaque utilisateur possède des responsabilités particulières.

Le trésorier dispose des principales fonctionnalités de gestion financière. Le directeur consulte les résultats, tandis que l'administrateur assure la gestion des accès et des sauvegardes.

Les autorisations réelles seront appliquées dans l'application selon les rôles définis.

## 3. Diagramme de classes

### 3.1 Objectif

Le diagramme de classes représente les principales entités du logiciel, leurs attributs, leurs méthodes et leurs relations.

Il servira de référence pour organiser le code Python et préparer la structure de la base de données SQLite.

### 3.2 Principales classes

| Classe | Responsabilité |
|---|---|
| Utilisateur | Gérer les informations des utilisateurs. |
| Compte | Représenter un compte financier. |
| Categorie | Classer les recettes et les dépenses. |
| Recette | Représenter une entrée d'argent. |
| Depense | Représenter une sortie d'argent. |
| Virement | Représenter un transfert entre comptes. |

### 3.3 Représentation du diagramme

```mermaid
classDiagram
    class Utilisateur {
        +int id
        +string nom
        +string nom_utilisateur
        +string mot_de_passe
        +string role
    }

    class Compte {
        +int id
        +string nom
        +string type
        +int solde_initial
        +bool actif
        +calculer_solde()
    }

    class Categorie {
        +int id
        +string nom
        +string type
    }

    class Recette {
        +int id
        +int compte_id
        +int categorie_id
        +int montant
        +date date_operation
        +string description
    }

    class Depense {
        +int id
        +int compte_id
        +int categorie_id
        +int montant
        +date date_operation
        +string description
    }

    class Virement {
        +int id
        +int compte_source_id
        +int compte_destination_id
        +int montant
        +date date_operation
        +string description
    }

    Compte "1" --> "0..*" Recette : reçoit
    Compte "1" --> "0..*" Depense : supporte
    Compte "1" --> "0..*" Virement : compte source
    Compte "1" --> "0..*" Virement : compte destination
    Categorie "1" --> "0..*" Recette : classe
    Categorie "1" --> "0..*" Depense : classe
    Utilisateur "1" --> "0..*" Recette : enregistre
    Utilisateur "1" --> "0..*" Depense : enregistre
    Utilisateur "1" --> "0..*" Virement : effectue
```

### 3.4 Interprétation

Un compte financier peut être associé à plusieurs recettes, dépenses et virements.

Une catégorie permet de classer plusieurs opérations.

Un utilisateur peut effectuer plusieurs opérations. Chaque opération doit conserver la référence de l'utilisateur qui l'a enregistrée.

## 4. Diagramme de séquence : enregistrement d'une dépense

### 4.1 Objectif

Le diagramme de séquence présente l'ordre des échanges entre les différents composants pendant une opération.

Dans cet exemple, il représente l'enregistrement d'une dépense.

### 4.2 Déroulement

1. Le trésorier ouvre le formulaire des dépenses.
2. Il saisit les informations de l'opération.
3. L'interface transmet les données au module métier.
4. Le module métier vérifie les informations.
5. Le système consulte le solde disponible du compte.
6. Si le solde est suffisant, la dépense est enregistrée.
7. Le solde est recalculé.
8. L'interface affiche un message de confirmation.

Si le solde est insuffisant, l'opération est refusée et un message d'erreur est affiché.

### 4.3 Représentation du diagramme

```mermaid
sequenceDiagram
    actor T as Trésorier
    participant I as Interface graphique
    participant M as Module métier
    participant B as Base de données SQLite

    T->>I: Saisir une dépense
    I->>M: Transmettre les informations
    M->>M: Vérifier les données
    M->>B: Consulter le solde du compte
    B-->>M: Retourner le solde

    alt Solde suffisant
        M->>B: Enregistrer la dépense
        B-->>M: Confirmer l'enregistrement
        M->>B: Recalculer le solde
        B-->>M: Retourner le nouveau solde
        M-->>I: Confirmer l'opération
        I-->>T: Afficher le succès
    else Solde insuffisant
        M-->>I: Refuser la dépense
        I-->>T: Afficher un message d'erreur
    end
```

### 4.4 Interprétation

Le diagramme montre que le système doit obligatoirement vérifier le solde avant d'enregistrer une dépense.

Cette vérification permet d'éviter qu'un compte présente un solde négatif à la suite d'une dépense non autorisée.

## 5. Cohérence entre les diagrammes

Les trois diagrammes sont complémentaires :

- Le diagramme de cas d'utilisation présente les fonctionnalités accessibles aux acteurs.
- Le diagramme de classes présente les éléments qui composent le système.
- Le diagramme de séquence décrit le déroulement d'une opération.

Ils contribuent à assurer la cohérence entre les besoins des utilisateurs, la conception technique et le futur développement.

## 6. Évolution de la modélisation

La modélisation pourra être complétée au cours du projet avec :

- Un diagramme d'activité pour représenter les processus financiers.
- Un diagramme d'états pour suivre les différentes situations d'une opération.
- Un diagramme de composants pour présenter l'organisation technique du logiciel.

## 7. Conclusion

La modélisation UML permet de mieux comprendre la structure et le fonctionnement du logiciel GESTION-TRESORERIE.

Les diagrammes présentés constituent une base de conception qui guidera la programmation, la création de la base de données et les tests du système.