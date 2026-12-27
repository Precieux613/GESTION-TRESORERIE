# DOCUMENT 04 — CAHIER DES CHARGES

## Projet : GESTION-TRESORERIE

**Établissement :** ESGAE  
**Année académique :** 2026-2027  
**UE :** OPS2111 — Introduction au génie logiciel  
**Responsable du projet :** Étudiant  
**Version :** 1.0

---

## 1. Présentation générale du projet

GESTION-TRESORERIE est un projet de développement d'une application informatique destinée à faciliter la gestion financière d'une entreprise.

L'application permettra de gérer les recettes, les dépenses, les comptes financiers, les virements et les rapports de trésorerie.

Elle sera développée sous forme d'un logiciel de bureau avec une interface graphique simple et conviviale.

## 2. Contexte et problématique

Certaines entreprises utilisent encore des cahiers ou des feuilles de calcul pour gérer leur trésorerie.

Cette méthode peut entraîner plusieurs difficultés :

- Erreurs lors des calculs.
- Perte d'informations financières.
- Difficulté à suivre les soldes.
- Manque de visibilité sur les recettes et les dépenses.
- Retard dans la production des rapports.
- Difficulté à contrôler les sorties d'argent.

Le projet vise donc à proposer une solution informatique permettant de mieux organiser et sécuriser ces opérations.

## 3. Objectifs du projet

### 3.1 Objectif général

Concevoir et développer une application de gestion de trésorerie permettant de suivre les mouvements financiers d'une entreprise.

### 3.2 Objectifs spécifiques

- Gérer les comptes financiers.
- Enregistrer les recettes.
- Enregistrer les dépenses.
- Calculer automatiquement les soldes.
- Effectuer des virements entre comptes.
- Contrôler les dépenses selon les soldes disponibles.
- Consulter l'historique des opérations.
- Produire des rapports financiers.
- Afficher un tableau de bord.
- Faciliter la sauvegarde des données.

## 4. Utilisateurs concernés

| Utilisateur | Responsabilités |
|---|---|
| Directeur | Suivre la situation financière générale. |
| Trésorier | Gérer les recettes et les dépenses. |
| Comptable | Vérifier les opérations financières. |
| Caissier | Enregistrer les mouvements de caisse. |
| Administrateur | Gérer les utilisateurs et les paramètres. |

## 5. Périmètre fonctionnel

Le logiciel comprendra les modules suivants :

### 5.1 Tableau de bord

- Afficher le solde total.
- Afficher le total des recettes.
- Afficher le total des dépenses.
- Présenter un aperçu de la situation financière.

### 5.2 Gestion des comptes

- Ajouter un compte.
- Modifier un compte.
- Consulter les comptes.
- Afficher le solde de chaque compte.

### 5.3 Gestion des recettes

- Enregistrer une recette.
- Indiquer le montant et la date.
- Ajouter une catégorie et une description.
- Actualiser le solde du compte concerné.

### 5.4 Gestion des dépenses

- Enregistrer une dépense.
- Indiquer le montant et la date.
- Ajouter une catégorie et une description.
- Vérifier le solde disponible avant validation.
- Refuser une dépense supérieure au solde disponible.

### 5.5 Gestion des virements

- Sélectionner un compte source.
- Sélectionner un compte destinataire.
- Saisir le montant du virement.
- Vérifier le solde du compte source.
- Mettre à jour les deux soldes.
- Conserver une trace du virement.

### 5.6 Historique des opérations

- Consulter les recettes.
- Consulter les dépenses.
- Consulter les virements.
- Rechercher une opération.
- Filtrer les opérations par période.

### 5.7 Rapports financiers

- Produire un rapport journalier.
- Produire un rapport hebdomadaire.
- Produire un rapport mensuel.
- Présenter les recettes et les dépenses.
- Afficher les soldes des comptes.

### 5.8 Gestion des utilisateurs

- Créer des utilisateurs.
- Définir les rôles.
- Contrôler les accès selon les autorisations.

### 5.9 Sauvegarde des données

- Effectuer une sauvegarde de la base de données.
- Restaurer les données à partir d'une sauvegarde valide.

## 6. Contraintes techniques

| Élément | Technologie ou contrainte |
|---|---|
| Système d'exploitation | Windows 11 |
| Langage de programmation | Python 3 |
| Interface graphique | CustomTkinter |
| Base de données | SQLite |
| Éditeur de code | Visual Studio Code |
| Gestion des versions | Git |
| Hébergement du code | GitHub |

Le logiciel sera développé en privilégiant une architecture simple, organisée et facile à maintenir.

## 7. Contraintes organisationnelles

- Le projet est réalisé individuellement.
- Le développement sera effectué progressivement.
- Les fonctionnalités seront testées après leur réalisation.
- Les documents techniques seront mis à jour.
- Git sera utilisé pour suivre les modifications du code.
- Les versions stables seront conservées dans la branche principale.

## 8. Règles de gestion principales

1. Une recette augmente le solde du compte concerné.
2. Une dépense diminue le solde du compte concerné.
3. Une dépense supérieure au solde disponible est refusée.
4. Un montant doit être strictement positif.
5. Un virement diminue le compte source et augmente le compte destinataire.
6. Un virement ne constitue ni une recette ni une dépense.
7. Chaque opération doit être associée à une date et à un compte.
8. Les opérations doivent pouvoir être consultées dans l'historique.
9. Les modifications et annulations doivent être traçables.

## 9. Sécurité et fiabilité

Le logiciel devra prendre en compte les mesures suivantes :

- Contrôler les données saisies.
- Empêcher les opérations financières incohérentes.
- Limiter les accès aux fonctionnalités selon les rôles.
- Protéger les informations des utilisateurs.
- Prévoir des sauvegardes régulières.
- Vérifier la cohérence des soldes.

## 10. Livrables attendus

Les livrables du projet sont répartis en deux catégories.

### 10.1 Livrables documentaires

- Document de cadrage et de faisabilité.
- Étude du cycle de vie.
- Document d'ingénierie des exigences.
- Cahier des charges.
- Documents de conception.
- Modèles UML.
- Modèle de base de données.
- Plan de tests.
- Documentation technique.
- Guide utilisateur.
- Document de livraison.

### 10.2 Livrables logiciels

- Code source Python.
- Base de données SQLite.
- Application graphique fonctionnelle.
- Jeux de données de test.
- Sauvegardes de la base de données.
- Version stable de l'application.

## 11. Planning prévisionnel

| Phase | Activités |
|---|---|
| Phase 1 | Cadrage et étude de faisabilité. |
| Phase 2 | Étude du cycle de vie et ingénierie des exigences. |
| Phase 3 | Rédaction du cahier des charges. |
| Phase 4 | Conception et modélisation. |
| Phase 5 | Développement des fonctionnalités. |
| Phase 6 | Tests et correction des anomalies. |
| Phase 7 | Documentation et livraison. |

Le planning sera ajusté en fonction de l'avancement réel du projet.

## 12. Éléments hors périmètre

La première version du logiciel ne prendra pas en charge :

- La connexion directe aux banques.
- Les paiements électroniques réels.
- La gestion complète de la paie.
- La comptabilité générale complète.
- Les déclarations fiscales automatisées.

Ces fonctionnalités pourront être étudiées dans des versions ultérieures.

## 13. Critères de réussite

Le projet sera considéré comme réussi si :

- Les comptes peuvent être créés et consultés.
- Les recettes et les dépenses sont correctement enregistrées.
- Les soldes sont correctement calculés.
- Les dépenses excessives sont refusées.
- Les virements fonctionnent correctement.
- Les rapports présentent des résultats cohérents.
- Les données peuvent être sauvegardées et restaurées.
- L'application fonctionne correctement sous Windows 11.
- Les documents du projet sont disponibles.

## 14. Conclusion

Ce cahier des charges définit les objectifs, les fonctionnalités, les contraintes et les résultats attendus du projet GESTION-TRESORERIE.

Il constitue une référence pour les phases de conception, de développement, de test et de livraison de l'application.