# 09. PLANIFICATION ET ORGANISATION DU DÉVELOPPEMENT

## 1. Introduction

La planification du développement permet d'organiser les différentes activités nécessaires à la réalisation du logiciel GESTION-TRESORERIE.

Elle définit les étapes du projet, les tâches à effectuer, les ressources nécessaires et les délais prévisionnels.

Le projet étant réalisé individuellement, une organisation rigoureuse est nécessaire pour assurer le suivi du travail et atteindre les objectifs fixés.

## 2. Organisation du projet

Le projet est réalisé par un seul étudiant qui assume les différentes responsabilités liées au développement logiciel.

Les rôles sont répartis comme suit :

| Rôle | Responsabilités |
|---|---|
| Chef de projet | Organisation et suivi des activités |
| Analyste | Étude des besoins et définition des exigences |
| Concepteur | Architecture, UML et conception de la base de données |
| Développeur | Programmation des fonctionnalités |
| Testeur | Vérification et validation du logiciel |
| Documentaliste | Rédaction et mise à jour de la documentation |

Cette organisation permet de couvrir les différentes étapes du cycle de développement logiciel.

## 3. Méthode de planification

Le projet adopte une méthode de développement itérative et incrémentale.

Le travail sera réalisé progressivement en plusieurs étapes.

Chaque étape permettra de développer, tester et améliorer une partie de l'application avant de passer à la suivante.

Cette approche permettra de détecter rapidement les erreurs et de faciliter les corrections.

## 4. Découpage du projet en phases

Le développement de GESTION-TRESORERIE sera organisé autour des phases suivantes :

### Phase 1 : Étude et cadrage

Activités :
- Présentation du projet.
- Identification du problème.
- Définition des objectifs.
- Étude de faisabilité.
- Identification des acteurs.
- Délimitation du périmètre.

Livrable : document de cadrage et de faisabilité.

### Phase 2 : Analyse des besoins

Activités :
- Identification des besoins des utilisateurs.
- Définition des exigences fonctionnelles.
- Définition des exigences non fonctionnelles.
- Identification des règles de gestion.
- Définition des cas d'utilisation.

Livrable : cahier des charges et document d'ingénierie des exigences.

### Phase 3 : Conception du système

Activités :
- Définition de l'architecture logicielle.
- Réalisation des diagrammes UML.
- Conception de la base de données.
- Conception des interfaces graphiques.
- Définition de l'organisation des modules.

Livrable : documents de conception technique.

### Phase 4 : Développement de l'application

Activités :
- Préparation de l'environnement Python.
- Création de la base de données SQLite.
- Développement de l'interface graphique.
- Programmation de la gestion des comptes.
- Programmation des recettes.
- Programmation des dépenses.
- Programmation des virements.
- Développement du tableau de bord.
- Développement des rapports.

Livrable : application informatique fonctionnelle.

### Phase 5 : Tests et validation

Activités :
- Tests unitaires.
- Tests d'intégration.
- Tests fonctionnels.
- Tests de validation des montants.
- Vérification des soldes.
- Vérification des règles de gestion.
- Correction des anomalies.

Livrable : rapport de tests et version validée du logiciel.

### Phase 6 : Livraison et maintenance

Activités :
- Préparation de la version finale.
- Vérification de la documentation.
- Préparation du logiciel pour Windows 11.
- Sauvegarde du projet.
- Livraison des documents et du logiciel.
- Identification des améliorations futures.

Livrable : version livrable du logiciel et dossier de documentation.

## 5. Planification des fonctionnalités par incréments

Le développement sera organisé en plusieurs incréments.

| Incrément | Fonctionnalités prévues | Version |
|---|---|---|
| 1 | Gestion des comptes, recettes et dépenses | 1.0 |
| 2 | Tableau de bord et suivi des soldes | 1.1 |
| 3 | Virements et alertes | 1.2 |
| 4 | Prévisions et rapports | 1.3 |
| 5 | Utilisateurs, sécurité et sauvegardes | 1.4 |

Chaque incrément devra être testé avant son intégration dans la version suivante.

## 6. Calendrier prévisionnel

Le calendrier suivant constitue une estimation de l'organisation du travail.

| Activité | Durée estimée |
|---|---|
| Étude et cadrage | 1 semaine |
| Analyse des besoins | 1 semaine |
| Conception du système | 2 semaines |
| Développement de la version 1.0 | 2 semaines |
| Développement des améliorations | 2 semaines |
| Tests et corrections | 1 semaine |
| Livraison et documentation finale | 1 semaine |

La durée totale prévisionnelle est de **10 semaines**.

Ce calendrier pourra être ajusté selon la complexité des fonctionnalités et les difficultés rencontrées.

## 7. Ressources nécessaires

### 7.1. Ressources matérielles

- Un ordinateur compatible avec Windows 11.
- Un espace de stockage suffisant.
- Une connexion Internet pour les recherches et la synchronisation du projet.

### 7.2. Ressources logicielles

| Logiciel ou technologie | Utilisation |
|---|---|
| Windows 11 | Système d'exploitation |
| Python 3 | Développement |
| SQLite | Gestion de la base de données |
| CustomTkinter | Interface graphique |
| Visual Studio Code | Environnement de développement |
| Git | Gestion des versions |
| GitHub | Hébergement du code source |

## 8. Gestion des versions

Le projet utilisera Git et GitHub pour suivre les modifications du code source et de la documentation.

Les principales branches seront :

- `main` : version stable du projet.
- `develop` : branche principale de développement.
- Des branches de fonctionnalités pourront être créées pour les développements importants.

Chaque évolution importante devra être enregistrée dans un commit avec un message explicite.

Les versions livrées seront identifiées par des numéros tels que 1.0.0, 1.1.0 et 1.2.0.

## 9. Gestion des risques liés au planning

Plusieurs difficultés peuvent perturber le calendrier prévu.

| Risque | Conséquence | Mesure préventive |
|---|---|---|
| Difficultés de programmation | Retard du développement | Avancer progressivement |
| Erreurs dans la base de données | Perte ou incohérence des informations | Effectuer des sauvegardes |
| Fonctionnalités trop complexes | Allongement des délais | Prioriser les fonctionnalités essentielles |
| Anomalies pendant les tests | Retard de livraison | Tester régulièrement |
| Perte du code source | Interruption du projet | Utiliser Git et GitHub |

## 10. Suivi de l'avancement

L'avancement du projet sera suivi à partir des tâches réalisées et des livrables produits.

Les outils utilisés seront :

- Git pour suivre les modifications.
- GitHub pour conserver le dépôt distant.
- La documentation Markdown pour suivre les décisions et les étapes.
- Les tests pour vérifier le fonctionnement des fonctionnalités.

Une tâche sera considérée comme terminée lorsqu'elle aura été réalisée, vérifiée et documentée lorsque cela est nécessaire.

## 11. Critères de réussite

Le projet sera considéré comme réussi lorsque :

- Les fonctionnalités prévues seront développées.
- Les règles de gestion seront respectées.
- Les calculs de soldes seront corrects.
- Les opérations financières seront correctement enregistrées.
- Les tests essentiels seront réussis.
- Les données pourront être sauvegardées et restaurées.
- L'application sera utilisable sous Windows 11.
- La documentation sera complète et cohérente.

## 12. Conclusion

La planification permet de structurer le développement de GESTION-TRESORERIE et de mieux contrôler son évolution.

Le découpage en phases et en incréments facilite l'organisation du travail, le suivi des tâches et la maîtrise des délais.

Cette organisation servira de référence pendant toute la réalisation du logiciel.