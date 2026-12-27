
# GESTION-TRESORERIE

## 1. Présentation

GESTION-TRESORERIE est une application informatique destinée à faciliter la gestion financière et le suivi de la trésorerie d'une entreprise.

Elle permet de centraliser les opérations financières et de suivre les mouvements d'argent effectués sur les différents comptes.

## 2. Objectifs

- Gérer les comptes financiers.
- Enregistrer les recettes.
- Enregistrer les dépenses.
- Effectuer des virements entre comptes.
- Gérer les catégories de recettes et de dépenses.
- Calculer les soldes disponibles.
- Produire des rapports financiers.
- Afficher un tableau de bord.
- Générer des alertes et des prévisions simples.
- Gérer les utilisateurs et leurs rôles.
- Enregistrer les activités dans un journal.
- Sauvegarder et restaurer la base de données.

## 3. Technologies utilisées

- Python 3
- SQLite
- Git
- GitHub

## 4. Architecture

Le projet est organisé en plusieurs modules Python :

- `database.py` : gestion de la base de données.
- `accounts.py` : gestion des comptes.
- `categories.py` : gestion des catégories.
- `receipts.py` : gestion des recettes.
- `expenses.py` : gestion des dépenses.
- `transfers.py` : gestion des virements.
- `reports.py` : rapports financiers.
- `dashboard.py` : tableau de bord.
- `alerts.py` : alertes et prévisions.
- `users.py` : gestion des utilisateurs.
- `audit.py` : journal des activités.
- `backups.py` : sauvegarde et restauration.
- `main.py` : point d'entrée de l'application.

## 5. Base de données

Le projet utilise SQLite pour stocker les données dans le fichier `gestion_tresorerie.db`.

## 6. Méthode de développement

Le projet suit un cycle de vie itératif et incrémental.

## 7. Environnement cible

Windows 11.

## 8. État du projet

Application en cours de développement.
Les modules principaux sont en place. Les tests fonctionnels et les améliorations complémentaires restent à réaliser.

## 9. Gestion des versions

Le développement est organisé autour de deux branches Git :

- `main` : version stable.
- `develop` : branche de développement.
