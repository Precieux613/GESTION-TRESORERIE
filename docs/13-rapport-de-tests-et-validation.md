# 13. Rapport de tests et validation

## 1. Informations générales

- **Nom du projet :** GESTION-TRESORERIE
- **Version testée :** Version console
- **Date des tests :** 28 décembre 2026
- **Environnement :** Windows 11
- **Langage :** Python 3.13.14
- **Base de données :** SQLite
- **Branche Git :** develop

## 2. Objectif des tests

Les tests ont pour objectif de vérifier le bon fonctionnement des principales fonctionnalités de l'application GESTION-TRESORERIE, notamment la gestion des comptes, des opérations financières, des utilisateurs, des rapports et des sauvegardes.

Ils permettent également de vérifier les contrôles de sécurité et la cohérence des données financières.

## 3. Méthode de test

Les tests ont été réalisés manuellement à travers les menus de l'application en console.

Des opérations normales et des situations d'erreur ont été simulées afin de vérifier les réactions du système.

## 4. Résultats des tests fonctionnels

| N° | Fonctionnalité testée | Résultat |
|---|---|---|
| 1 | Lancement et connexion | Réussi |
| 2 | Gestion des comptes | Réussi |
| 3 | Gestion des catégories | Réussi |
| 4 | Enregistrement des recettes | Réussi |
| 5 | Gestion des dépenses | Réussi |
| 6 | Gestion des virements | Réussi |
| 7 | Rapports financiers | Réussi |
| 8 | Alertes financières | Réussi |
| 9 | Tableau de bord | Réussi |
| 10 | Gestion des utilisateurs | Réussi pour les opérations vérifiées |
| 11 | Journal des activités | Réussi |
| 12 | Sauvegardes et restauration | Réussi |
| 13 | Protection du dernier administrateur | Réussi |

## 5. Vérifications particulières

### 5.1 Gestion des comptes

- Création d'un compte.
- Affichage des comptes.
- Modification d'un compte.
- Désactivation d'un compte.

Les opérations ont été exécutées correctement.

### 5.2 Gestion des recettes et dépenses

- Enregistrement d'une recette de 50 000 FCFA.
- Enregistrement d'une dépense de 20 000 FCFA.
- Refus d'une dépense supérieure au solde disponible.
- Refus d'utiliser une catégorie désactivée.

Les contrôles ont fonctionné conformément aux attentes.

### 5.3 Gestion des virements

- Réalisation d'un virement de 100 000 FCFA.
- Affichage de l'historique des virements.
- Refus d'un virement supérieur au solde disponible.

Les opérations ont été correctement exécutées.

### 5.4 Rapports financiers

Les rapports journalier, hebdomadaire, mensuel et personnalisé ont été vérifiés.

Les résultats obtenus étaient cohérents avec les opérations enregistrées.

### 5.5 Sécurité des utilisateurs

Les vérifications ont notamment porté sur :

- La création d'un utilisateur.
- La modification de son rôle.
- Sa désactivation.
- Le refus de désactiver le compte actuellement connecté.
- Le refus de désactiver le dernier administrateur actif.

La protection du dernier administrateur a été vérifiée directement au niveau du module utilisateurs.

### 5.6 Sauvegarde et restauration

Une sauvegarde a été créée et retrouvée dans la liste des sauvegardes disponibles.

Une restauration a ensuite été réalisée.

Le système a automatiquement créé une sauvegarde de sécurité avant de remplacer la base de données.

Après restauration, les comptes, les soldes et les rapports financiers ont été vérifiés. Les données attendues étaient toujours présentes.

## 6. Vérification de la cohérence financière

Après les opérations de test, les soldes suivants ont été obtenus :

| Compte | Solde |
|---|---:|
| Caisse générale | 430 000 FCFA |
| Compte bancaire test | 105 000 FCFA |
| **Solde total** | **535 000 FCFA** |

Le rapport financier du 28 décembre 2026 affichait :

- Total des recettes : 50 000 FCFA.
- Total des dépenses : 20 000 FCFA.
- Résultat : 30 000 FCFA.

Ces résultats correspondent aux opérations effectuées pendant les tests.

## 7. Anomalies et observations

Une anomalie d'affichage des caractères accentués a été observée dans le terminal Windows.

Par exemple, certains caractères accentués apparaissaient sous la forme de points d'interrogation.

Ce problème semble lié à l'encodage de la console et devra être corrigé ou vérifié avant la livraison finale.

Aucune perte de données n'a été constatée lors du test de restauration.

## 8. Limites des tests

Les tests réalisés sont principalement des tests fonctionnels manuels.

Les tests automatisés avec des outils comme `unittest` ou `pytest` n'ont pas encore été réalisés.

L'interface graphique n'a pas été développée ni testée à cette étape. Elle est prévue après la présentation du projet.

Les tests de connexion avec un utilisateur désactivé et de changement de mot de passe restent également à compléter.

## 9. Conclusion et décision de validation

Les tests fonctionnels manuels réalisés ont permis de vérifier le fonctionnement des principales fonctionnalités de GESTION-TRESORERIE.

Les opérations financières, les contrôles de solde, les rapports, la gestion des utilisateurs, le journal des activités ainsi que les mécanismes de sauvegarde et de restauration ont donné les résultats attendus dans les scénarios exécutés.

La version console est donc considérée comme **fonctionnellement validée pour les scénarios testés**, sous réserve de la correction des observations restantes et de la réalisation des tests complémentaires.

Cette validation constitue une étape importante avant la présentation du projet et les évolutions futures, notamment le développement de l'interface graphique.