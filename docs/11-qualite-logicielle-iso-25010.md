# 11. Qualité logicielle et norme ISO/IEC 25010

## 1. Introduction

La qualité logicielle représente l'ensemble des caractéristiques qui permettent de déterminer si un logiciel répond correctement aux besoins de ses utilisateurs.

Dans le cadre du projet GESTION-TRESORERIE, la qualité est essentielle, car l'application manipule des informations financières importantes concernant les recettes, les dépenses, les comptes et les soldes de l'entreprise.

Ce document présente les critères de qualité retenus pour le projet en s'appuyant sur le modèle ISO/IEC 25010.

## 2. Objectifs de la qualité logicielle

Les principaux objectifs sont les suivants :

- Garantir l'exactitude des opérations financières.
- Assurer la sécurité des données.
- Faciliter l'utilisation de l'application.
- Garantir la fiabilité des calculs de soldes.
- Simplifier la maintenance et l'évolution du logiciel.
- Assurer le bon fonctionnement sous Windows 11.

## 3. Présentation de la norme ISO/IEC 25010

La norme ISO/IEC 25010 est un modèle de référence permettant d'évaluer la qualité d'un produit logiciel.

Elle définit huit caractéristiques principales :

1. Adéquation fonctionnelle.
2. Efficience des performances.
3. Compatibilité.
4. Capacité d'interaction.
5. Fiabilité.
6. Sécurité.
7. Maintenabilité.
8. Portabilité.

Ces caractéristiques servent de référence pour définir les exigences de qualité du projet GESTION-TRESORERIE.

## 4. Application des huit caractéristiques au projet

### 4.1. Adéquation fonctionnelle

L'application doit proposer les fonctionnalités nécessaires à la gestion de la trésorerie.

Exigences :
- Enregistrer les recettes et les dépenses.
- Gérer plusieurs comptes financiers.
- Effectuer des virements entre comptes.
- Calculer correctement les soldes.
- Refuser une dépense supérieure au solde disponible.
- Produire des rapports financiers.

Indicateur : les fonctionnalités doivent réussir les tests fonctionnels prévus.

### 4.2. Efficience des performances

L'application doit fonctionner rapidement et utiliser raisonnablement les ressources de l'ordinateur.

Exigences :
- Afficher rapidement le tableau de bord.
- Enregistrer les opérations sans délai excessif.
- Effectuer les calculs de soldes efficacement.
- Éviter les traitements inutiles.

Indicateur : les opérations courantes devront répondre dans un délai cible de trois secondes dans l'environnement de test retenu.

### 4.3. Compatibilité

L'application doit fonctionner dans son environnement technique prévu.

Exigences :
- Être compatible avec Windows 11.
- Utiliser Python 3.
- Utiliser SQLite pour le stockage des données.
- Utiliser CustomTkinter pour les interfaces graphiques.

Indicateur : l'application doit pouvoir être exécutée et testée dans l'environnement cible sans erreur de compatibilité connue.

### 4.4. Capacité d'interaction

L'application doit être facile à comprendre et à utiliser.

Exigences :
- Proposer une interface claire et organisée.
- Utiliser des menus et des boutons compréhensibles.
- Afficher des messages de confirmation.
- Signaler clairement les erreurs.
- Faciliter la navigation entre les différentes rubriques.

Indicateur : un utilisateur doit pouvoir effectuer les opérations courantes sans assistance technique permanente.

### 4.5. Fiabilité

L'application doit produire des résultats cohérents et préserver les données financières.

Exigences :
- Éviter les pertes de données.
- Garantir la cohérence des opérations financières.
- Empêcher les soldes négatifs non autorisés.
- Contrôler les erreurs lors des enregistrements.
- Prévoir des sauvegardes de la base de données.

Indicateur : les tests doivent confirmer que les recettes, dépenses et virements modifient correctement les soldes.

### 4.6. Sécurité

L'application doit protéger les informations financières contre les accès non autorisés.

Exigences :
- Prévoir une authentification des utilisateurs.
- Protéger les mots de passe par hachage.
- Définir des rôles et des permissions.
- Contrôler les accès aux fonctionnalités sensibles.
- Conserver une trace des opérations réalisées.

Indicateur : les tests de sécurité doivent vérifier que seuls les utilisateurs autorisés peuvent accéder aux fonctionnalités protégées.

### 4.7. Maintenabilité

Le logiciel doit être organisé de manière à faciliter les corrections et les améliorations.

Exigences :
- Séparer les interfaces graphiques, les traitements et la base de données.
- Organiser le code en modules.
- Utiliser des noms de variables et de fonctions compréhensibles.
- Documenter les parties importantes du programme.
- Respecter les conventions de programmation Python, notamment PEP 8.

Indicateur : une modification d'un module ne doit pas provoquer inutilement des erreurs dans les autres modules.

### 4.8. Portabilité

L'application doit pouvoir être installée et exécutée dans l'environnement informatique prévu.

Exigences :
- Prévoir une installation sur Windows 11.
- Identifier les dépendances nécessaires.
- Documenter les étapes d'installation.
- Faciliter les futures évolutions vers d'autres environnements.

Indicateur : l'application doit pouvoir être installée et lancée sur un autre ordinateur Windows 11 disposant des prérequis nécessaires.

## 5. Exigences générales de qualité

Les exigences suivantes seront prises en compte pendant le développement :

| Domaine | Exigence |
|---|---|
| Exactitude | Les calculs financiers doivent être corrects. |
| Sécurité | Les données doivent être protégées. |
| Fiabilité | Les opérations doivent préserver la cohérence des soldes. |
| Ergonomie | Les interfaces doivent être simples à utiliser. |
| Performance | Les opérations doivent être suffisamment rapides. |
| Maintenance | Le code doit être organisé et documenté. |
| Sauvegarde | Les données doivent pouvoir être sauvegardées et restaurées. |

## 6. Assurance et contrôle de la qualité

La qualité du logiciel sera vérifiée tout au long du développement.

Les activités prévues sont :

- Réaliser des tests unitaires sur les fonctions importantes.
- Réaliser des tests d'intégration entre les modules.
- Effectuer des tests fonctionnels.
- Vérifier les règles de gestion financière.
- Contrôler les erreurs de saisie.
- Vérifier la sécurité des accès.
- Corriger les anomalies détectées.
- Effectuer des tests de non-régression après les modifications.

Les résultats seront consignés dans le plan de tests du projet.

## 7. Bonnes pratiques de développement

Pour améliorer la qualité du code, les pratiques suivantes seront appliquées :

- Respecter les conventions PEP 8.
- Utiliser des fonctions courtes et compréhensibles.
- Séparer les responsabilités des différents modules.
- Contrôler les données saisies par les utilisateurs.
- Gérer correctement les exceptions.
- Utiliser les transactions SQLite pour préserver la cohérence des opérations.
- Protéger les mots de passe avec un mécanisme de hachage adapté.
- Documenter les fonctionnalités importantes.
- Utiliser Git et GitHub pour suivre les modifications du projet.

## 8. Gestion des anomalies et de la dette technique

Une anomalie est un défaut qui empêche le logiciel de fonctionner comme prévu.

Chaque anomalie détectée devra être :
- Identifiée.
- Décrite.
- Classée selon son niveau de gravité.
- Corrigée.
- Testée après correction.

La dette technique correspond aux choix ou aux raccourcis de développement qui peuvent rendre les futures modifications plus difficiles.

Elle devra être suivie et réduite progressivement afin de préserver la qualité du logiciel.

## 9. Limites de l'application de la norme

Le modèle ISO/IEC 25010 constitue un cadre de référence pour organiser et évaluer les exigences de qualité du projet.

Son utilisation ne signifie pas que le logiciel est automatiquement certifié conforme à cette norme.

L'objectif est d'utiliser ses caractéristiques pour orienter les décisions de conception, de développement et de validation.

## 10. Conclusion

La qualité logicielle est un élément essentiel du projet GESTION-TRESORERIE.

L'application du modèle ISO/IEC 25010 permet de définir des critères précis concernant les fonctionnalités, les performances, la sécurité, la fiabilité, l'ergonomie, la maintenance et la portabilité du logiciel.

Ces critères serviront de référence pendant le développement et les phases de tests afin de produire une application fiable, sécurisée et adaptée aux besoins de gestion de la trésorerie.