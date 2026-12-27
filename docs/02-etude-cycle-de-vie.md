# DOCUMENT 02 — ÉTUDE ET CHOIX DU CYCLE DE VIE

**Projet :** GESTION-TRESORERIE  
**Version :** 1.0  
**Année académique :** 2026-2027

## 1. Introduction

Le cycle de vie d'un logiciel représente l'ensemble des étapes suivies depuis la naissance d'un projet jusqu'à sa mise en service et sa maintenance.

Il permet d'organiser les activités, de planifier le développement et de contrôler la qualité du logiciel.

Dans le cadre du projet GESTION-TRESORERIE, plusieurs modèles de cycle de vie ont été étudiés afin de choisir celui qui correspond le mieux aux objectifs du projet.

## 2. Présentation des différents modèles

### 2.1. Modèle en cascade

Le modèle en cascade consiste à réaliser les différentes étapes du projet de manière successive. Chaque étape doit généralement être terminée avant de passer à la suivante.

Principales étapes :
- Analyse des besoins.
- Conception.
- Développement.
- Tests.
- Déploiement.
- Maintenance.

**Avantages :**
- Facile à comprendre.
- Organisation claire.
- Documentation structurée.

**Inconvénients :**
- Les changements sont difficiles à intégrer.
- Les erreurs peuvent être découvertes tardivement.
- Le client ne voit pas rapidement un produit fonctionnel.

### 2.2. Modèle en V

Le modèle en V est une évolution du modèle en cascade. Il associe chaque étape de conception à une étape de vérification ou de validation.

**Avantages :**
- Importance accordée aux tests.
- Bonne traçabilité des exigences.
- Organisation rigoureuse.

**Inconvénients :**
- Peu flexible face aux changements.
- Nécessite une bonne définition initiale des besoins.

### 2.3. Modèle itératif

Le modèle itératif consiste à développer le logiciel à travers plusieurs cycles successifs. Chaque cycle permet d'améliorer une version précédente.

**Avantages :**
- Amélioration progressive du logiciel.
- Possibilité de corriger les erreurs régulièrement.
- Prise en compte des retours des utilisateurs.

**Inconvénients :**
- Nécessite une bonne organisation.
- Les modifications répétées peuvent augmenter la charge de travail.

### 2.4. Modèle incrémental

Le modèle incrémental consiste à construire le logiciel progressivement en ajoutant de nouvelles fonctionnalités à chaque livraison.

**Avantages :**
- Livraison progressive des fonctionnalités.
- Résultats visibles rapidement.
- Réduction des risques liés à un développement entièrement réalisé en une seule fois.

**Inconvénients :**
- Nécessite une bonne architecture.
- Les différents modules doivent être correctement intégrés.

### 2.5. Méthodes agiles

Les méthodes agiles reposent sur la collaboration, les livraisons fréquentes, les retours des utilisateurs et l'adaptation aux changements.

**Avantages :**
- Grande flexibilité.
- Collaboration continue.
- Adaptation rapide aux besoins.

**Inconvénients :**
- Nécessite une communication régulière.
- Peut être difficile à organiser sans discipline.
- La documentation peut être insuffisante si elle est négligée.

## 3. Comparaison des modèles

| Critères | Cascade | V | Itératif | Incrémental | Agile |
|---|---|---|---|---|---|
| Flexibilité | Faible | Faible | Élevée | Élevée | Très élevée |
| Tests | En fin de processus | À chaque niveau associé | À chaque itération | À chaque incrément | Continus |
| Livraison progressive | Non | Généralement non | Oui | Oui | Oui |
| Adaptation aux changements | Faible | Faible | Bonne | Bonne | Très bonne |
| Documentation | Forte | Forte | Variable | Variable | Adaptée au besoin |

## 4. Choix du cycle de vie

Pour le projet GESTION-TRESORERIE, le cycle de vie retenu est **le modèle itératif et incrémental**.

Ce choix s'explique par la nature du projet et par la nécessité de développer progressivement plusieurs fonctionnalités liées à la gestion financière.

Le développement commencera par les fonctions essentielles, notamment la gestion des comptes, des recettes et des dépenses. Les autres fonctionnalités seront ajoutées et améliorées au fur et à mesure.

Cette approche permettra de tester chaque module, de corriger les erreurs et d'améliorer le logiciel avant les livraisons suivantes.

## 5. Organisation des incréments

Le développement sera organisé en plusieurs incréments.

### Incrément 1 — Gestion de base

Fonctionnalités prévues :
- Création des comptes financiers.
- Modification des comptes.
- Consultation des comptes.
- Enregistrement des recettes.
- Enregistrement des dépenses.
- Contrôle des montants saisis.

### Incrément 2 — Suivi de trésorerie

Fonctionnalités prévues :
- Calcul automatique des soldes.
- Tableau de bord.
- Consultation de l'historique des opérations.
- Contrôle des dépenses selon le solde disponible.

### Incrément 3 — Gestion des virements

Fonctionnalités prévues :
- Transfert d'argent entre comptes.
- Vérification du solde du compte source.
- Mise à jour des deux comptes.
- Historique des virements.

### Incrément 4 — Rapports et alertes

Fonctionnalités prévues :
- Rapports journaliers.
- Rapports hebdomadaires.
- Rapports mensuels.
- Alertes de trésorerie.
- Prévisions financières simples.

### Incrément 5 — Sécurité et finalisation

Fonctionnalités prévues :
- Gestion des utilisateurs.
- Gestion des rôles et autorisations.
- Historique des modifications.
- Sauvegarde et restauration des données.
- Tests finaux et préparation de la livraison.

## 6. Plan prévisionnel des versions

| Version | Contenu principal |
|---|---|
| v1.0 | Comptes, recettes et dépenses |
| v1.1 | Tableau de bord et suivi des soldes |
| v1.2 | Virements et alertes |
| v1.3 | Rapports et prévisions |
| v1.4 | Utilisateurs, sécurité et sauvegardes |

Ces versions constituent une planification prévisionnelle. Leur contenu pourra être ajusté selon les résultats des tests et les besoins identifiés.

## 7. Organisation du développement

Le projet sera réalisé individuellement. Le développeur assumera les différentes responsabilités nécessaires :
- Analyse des besoins.
- Conception du logiciel.
- Programmation.
- Tests.
- Documentation.
- Maintenance.

Le suivi du travail sera effectué avec Git et GitHub.

La branche `develop` sera utilisée pour le développement des fonctionnalités, tandis que la branche `main` conservera les versions stables du projet.

## 8. Conclusion

Après l'étude des différents modèles de cycle de vie, le modèle itératif et incrémental a été retenu pour le projet GESTION-TRESORERIE.

Il offre une bonne souplesse de développement, facilite les tests et permet d'obtenir progressivement une application fonctionnelle et évolutive.

Ce choix constitue une base méthodologique adaptée à la réalisation du projet.