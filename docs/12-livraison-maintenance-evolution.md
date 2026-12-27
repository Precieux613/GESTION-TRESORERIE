# 12. Livraison, maintenance et évolution du logiciel

## 1. Introduction

La livraison d'un logiciel représente la dernière étape de son développement avant sa mise à disposition des utilisateurs.

Dans le cadre du projet GESTION-TRESORERIE, cette étape consiste à préparer une version fonctionnelle de l'application, à vérifier son bon fonctionnement, à documenter son installation et à prévoir les opérations de maintenance.

Ce document présente les modalités de livraison, d'installation, de sauvegarde, de maintenance et d'évolution du logiciel.

## 2. Objectifs de la livraison

Les principaux objectifs sont :

- Mettre à disposition une application fonctionnelle.
- Vérifier que les fonctionnalités prévues sont opérationnelles.
- Préparer les fichiers nécessaires à l'installation.
- Fournir une documentation d'utilisation.
- Garantir la protection des données financières.
- Prévoir les futures corrections et améliorations.

## 3. Contenu du livrable

Le projet GESTION-TRESORERIE comprend deux catégories de livrables : la documentation et le logiciel.

### 3.1. Livrables documentaires

Les documents prévus sont :

- Document de cadrage et étude de faisabilité.
- Étude du cycle de vie.
- Ingénierie des exigences.
- Cahier des charges.
- Conception de l'architecture.
- Modélisation UML.
- Conception de la base de données.
- Conception des interfaces graphiques.
- Planification du développement.
- Plan de tests et de validation.
- Qualité logicielle et norme ISO/IEC 25010.
- Livraison, maintenance et évolution du logiciel.

### 3.2. Livrables logiciels

Le logiciel devra comprendre :

- Le code source Python.
- La base de données SQLite.
- Les interfaces graphiques.
- Les modules de gestion de la trésorerie.
- Les fichiers de configuration nécessaires.
- Les instructions d'installation et d'utilisation.

## 4. Préparation de la livraison

Avant toute livraison, les opérations suivantes devront être réalisées :

1. Vérifier que le code source est organisé.
2. Exécuter les tests prévus.
3. Corriger les anomalies importantes.
4. Vérifier les calculs des soldes.
5. Vérifier les opérations de recettes, dépenses et virements.
6. Vérifier la sécurité des accès.
7. Préparer une sauvegarde de la base de données.
8. Mettre à jour la documentation.
9. Identifier clairement la version livrée.

Une livraison ne devra être considérée comme validée qu'après vérification des critères d'acceptation définis dans le plan de tests.

## 5. Installation du logiciel

L'application est destinée principalement aux ordinateurs fonctionnant sous Windows 11.

### 5.1. Prérequis techniques

Les éléments nécessaires sont :

- Un ordinateur sous Windows 11.
- Python 3.
- SQLite.
- La bibliothèque CustomTkinter.
- Les autres dépendances éventuellement utilisées par l'application.

### 5.2. Procédure d'installation

La procédure générale sera la suivante :

1. Récupérer les fichiers du projet.
2. Installer Python si nécessaire.
3. Installer les dépendances du logiciel.
4. Préparer ou initialiser la base de données SQLite.
5. Vérifier les paramètres de configuration.
6. Lancer l'application.
7. Vérifier que l'interface principale s'affiche correctement.

Une documentation détaillée sera fournie pour faciliter cette installation.

## 6. Guide d'utilisation

Le logiciel devra être accompagné d'un guide destiné aux utilisateurs.

Ce guide présentera notamment :

- La connexion à l'application.
- La découverte du tableau de bord.
- La création et la consultation des comptes.
- L'enregistrement des recettes.
- L'enregistrement des dépenses.
- La réalisation des virements.
- La consultation des soldes.
- La génération des rapports.
- La gestion des paramètres.
- Les précautions à prendre pour protéger les données.

Le guide devra utiliser un langage simple et des illustrations lorsque cela sera nécessaire.

## 7. Sauvegarde et restauration des données

Les données financières sont importantes et doivent être protégées contre les pertes accidentelles.

### 7.1. Sauvegarde

Le logiciel devra prévoir un mécanisme permettant de sauvegarder la base de données.

Les recommandations sont :

- Effectuer régulièrement des sauvegardes.
- Conserver plusieurs copies des sauvegardes.
- Stocker une copie dans un emplacement différent de celui de la base principale.
- Vérifier périodiquement que les sauvegardes peuvent être restaurées.
- Éviter de copier directement une base SQLite en cours d'utilisation sans mécanisme de sauvegarde adapté.

### 7.2. Restauration

En cas de perte ou de corruption des données, la procédure de restauration devra permettre de :

1. Arrêter l'application.
2. Identifier une sauvegarde valide.
3. Conserver une copie de la base endommagée si elle existe.
4. Restaurer la sauvegarde.
5. Relancer l'application.
6. Vérifier les comptes, les opérations et les soldes.

## 8. Maintenance du logiciel

La maintenance consiste à intervenir sur le logiciel après sa livraison afin de corriger les problèmes et de l'adapter aux besoins.

Quatre types de maintenance sont prévus.

### 8.1. Maintenance corrective

Elle consiste à corriger les erreurs détectées après la livraison.

Exemples :
- Corriger un calcul incorrect de solde.
- Résoudre un problème d'enregistrement.
- Corriger un défaut d'affichage.
- Résoudre une erreur lors d'un virement.

### 8.2. Maintenance adaptative

Elle consiste à adapter le logiciel aux changements de son environnement.

Exemples :
- Adapter l'application à une nouvelle version de Windows.
- Mettre à jour les bibliothèques utilisées.
- Adapter le logiciel à une nouvelle configuration informatique.

### 8.3. Maintenance perfective

Elle consiste à améliorer les fonctionnalités existantes ou à en ajouter de nouvelles.

Exemples :
- Améliorer le tableau de bord.
- Ajouter de nouveaux types de rapports.
- Ajouter des filtres de recherche.
- Améliorer les interfaces graphiques.

### 8.4. Maintenance préventive

Elle consiste à prévenir les problèmes futurs.

Exemples :
- Améliorer l'organisation du code.
- Vérifier régulièrement la base de données.
- Mettre à jour les dépendances.
- Renforcer les mécanismes de sécurité.
- Effectuer des tests de non-régression.

## 9. Gestion des versions

Le projet utilisera une gestion progressive des versions.

Les versions prévisionnelles sont :

| Version | Fonctionnalités principales |
|---|---|
| 1.0 | Gestion des comptes, recettes et dépenses. |
| 1.1 | Tableau de bord et suivi des soldes. |
| 1.2 | Virements et alertes. |
| 1.3 | Prévisions et rapports avancés. |
| 1.4 | Utilisateurs, sécurité et sauvegardes améliorées. |

Git et GitHub seront utilisés pour suivre les modifications du code source.

La branche `main` contiendra les versions stables, tandis que la branche `develop` servira au développement des nouvelles fonctionnalités.

Chaque version importante devra être identifiée par un numéro de version et un tag Git.

## 10. Évolutions futures

Plusieurs améliorations pourront être envisagées après la première version :

- Développer une version mobile Android.
- Permettre la synchronisation des données entre plusieurs appareils.
- Ajouter des tableaux de bord plus détaillés.
- Améliorer les prévisions de trésorerie.
- Ajouter des exports PDF et Excel.
- Renforcer la gestion des utilisateurs et des permissions.
- Ajouter des notifications et des alertes.
- Améliorer les mécanismes de sauvegarde.

Ces évolutions seront étudiées en fonction des besoins des utilisateurs et des moyens disponibles.

## 11. Suivi et gestion des demandes d'évolution

Toute demande de correction ou d'amélioration devra être enregistrée et étudiée.

Le processus prévu est le suivant :

1. Recueillir la demande.
2. Décrire le problème ou le besoin.
3. Évaluer son importance.
4. Déterminer les modifications nécessaires.
5. Réaliser le développement.
6. Effectuer les tests.
7. Valider la modification.
8. Mettre à jour la documentation et la version du logiciel si nécessaire.

## 12. Conclusion

La livraison et la maintenance constituent des étapes essentielles du cycle de vie du projet GESTION-TRESORERIE.

La préparation d'une livraison structurée, la documentation de l'installation, la sauvegarde des données et la planification de la maintenance permettront de garantir une meilleure continuité du service.

Le logiciel pourra ainsi évoluer progressivement en fonction des besoins de ses utilisateurs tout en conservant sa fiabilité, sa sécurité et sa qualité.