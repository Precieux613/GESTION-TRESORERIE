# 08. CONCEPTION DES INTERFACES GRAPHIQUES

## 1. Introduction

La conception des interfaces graphiques constitue une étape importante dans la réalisation de l'application GESTION-TRESORERIE.

Elle consiste à définir l'apparence des écrans, l'organisation des menus et les interactions entre l'utilisateur et le système.

L'objectif est de proposer une interface simple, claire, agréable et facile à utiliser.

## 2. Objectifs de l'interface graphique

L'interface graphique devra permettre :

- D'accéder facilement aux différentes fonctionnalités.
- De consulter rapidement la situation financière de l'entreprise.
- D'enregistrer les recettes et les dépenses.
- De gérer les comptes financiers.
- D'effectuer des virements.
- De consulter les rapports.
- De réduire les erreurs de saisie.
- D'assurer une navigation simple entre les différents écrans.

## 3. Choix technologiques

L'interface graphique sera développée avec les technologies suivantes :

| Technologie | Utilisation |
|---|---|
| Python 3 | Langage de programmation |
| CustomTkinter | Création des interfaces graphiques |
| SQLite | Stockage des données |
| Tkinter | Gestion de certaines fenêtres et interactions |

CustomTkinter a été retenu pour permettre de créer une application de bureau moderne, avec des composants graphiques personnalisables.

## 4. Organisation générale de l'application

L'application disposera d'une fenêtre principale organisée autour de deux zones :

### 4.1. Menu de navigation

Un menu latéral permettra d'accéder aux différentes rubriques :

- Tableau de bord.
- Comptes.
- Recettes.
- Dépenses.
- Virements.
- Rapports.
- Utilisateurs.
- Paramètres.

### 4.2. Zone de travail

La zone principale affichera le contenu correspondant à la rubrique sélectionnée.

Elle contiendra les formulaires, tableaux, indicateurs et informations nécessaires à chaque fonctionnalité.

## 5. Description des interfaces

### 5.1. Interface de connexion

Cette interface permettra aux utilisateurs de s'identifier avant d'accéder à l'application.

Elle contiendra :

- Un champ nom d'utilisateur.
- Un champ mot de passe.
- Un bouton de connexion.
- Un message en cas d'identifiants incorrects.

### 5.2. Tableau de bord

Le tableau de bord constituera l'écran principal de l'application.

Il affichera les informations essentielles :

- Solde total de trésorerie.
- Total des recettes.
- Total des dépenses.
- Nombre de comptes actifs.
- Dernières opérations enregistrées.
- Alertes éventuelles.

L'objectif est de donner une vision rapide de la situation financière de l'entreprise.

### 5.3. Interface de gestion des comptes

Cette interface permettra de gérer les comptes financiers.

Elle proposera :

- La liste des comptes.
- Le nom du compte.
- Le type de compte.
- Le solde disponible.
- L'état du compte.
- Un bouton pour ajouter un compte.
- Un bouton pour modifier un compte.
- Un bouton pour désactiver un compte.

### 5.4. Interface de gestion des recettes

Cette interface permettra d'enregistrer les entrées d'argent.

Le formulaire contiendra :

- Le compte concerné.
- La catégorie de recette.
- Le montant.
- La date de l'opération.
- Une description.
- Un bouton d'enregistrement.

Après validation, le système enregistrera la recette et recalculera le solde du compte.

### 5.5. Interface de gestion des dépenses

Cette interface permettra d'enregistrer les sorties d'argent.

Le formulaire contiendra :

- Le compte concerné.
- La catégorie de dépense.
- Le montant.
- La date de l'opération.
- Une description.
- Un bouton d'enregistrement.

Avant l'enregistrement, le système vérifiera que le compte possède un solde suffisant.

### 5.6. Interface de gestion des virements

Cette interface permettra de transférer de l'argent entre deux comptes.

Elle contiendra :

- Le compte source.
- Le compte de destination.
- Le montant du virement.
- La date de l'opération.
- Une description.
- Un bouton de validation.

Le système vérifiera que les deux comptes sont différents et que le compte source dispose d'un solde suffisant.

### 5.7. Interface des rapports

Cette interface permettra de consulter les informations financières selon différentes périodes.

Elle proposera :

- Le rapport journalier.
- Le rapport hebdomadaire.
- Le rapport mensuel.
- Le total des recettes.
- Le total des dépenses.
- Le solde de trésorerie.
- La répartition des recettes et dépenses par catégorie.

Des options d'exportation pourront être ajoutées dans les versions suivantes.

### 5.8. Interface de gestion des utilisateurs

Cette interface permettra à un administrateur de gérer les utilisateurs.

Elle proposera :

- La liste des utilisateurs.
- L'ajout d'un utilisateur.
- La modification des informations.
- La gestion des rôles.
- L'activation et la désactivation des comptes.

### 5.9. Interface des paramètres

Cette rubrique permettra de configurer certaines options de l'application.

Elle pourra notamment contenir :

- Les informations de l'entreprise.
- Les préférences d'affichage.
- La gestion des sauvegardes.
- Les informations relatives à la version du logiciel.

## 6. Principes ergonomiques et visuels

L'interface devra respecter les principes suivants :

- Simplicité : éviter les écrans trop chargés.
- Lisibilité : utiliser des textes et des couleurs faciles à distinguer.
- Cohérence : conserver une présentation homogène.
- Accessibilité : faciliter l'utilisation des différentes fonctionnalités.
- Réactivité : afficher des messages après les actions importantes.
- Prévention des erreurs : vérifier les informations avant leur enregistrement.

Les couleurs pourront être utilisées pour distinguer les informations :

- Vert : recettes et situations positives.
- Rouge : dépenses et erreurs.
- Bleu : navigation et informations générales.
- Orange : alertes et avertissements.

## 7. Gestion des messages et confirmations

L'application devra informer l'utilisateur du résultat de ses actions.

Exemples :

- « Recette enregistrée avec succès. »
- « Dépense enregistrée avec succès. »
- « Virement effectué avec succès. »
- « Solde insuffisant pour effectuer cette dépense. »
- « Veuillez remplir tous les champs obligatoires. »
- « Voulez-vous vraiment désactiver ce compte ? »

Les messages d'erreur devront être compréhensibles et indiquer, lorsque cela est possible, comment corriger le problème.

## 8. Adaptation et navigation

L'application sera principalement conçue pour les ordinateurs fonctionnant sous Windows 11.

La fenêtre principale devra avoir une taille adaptée aux écrans d'ordinateur.

La navigation devra permettre de passer d'une rubrique à une autre sans fermer l'application.

Les formulaires devront être organisés de manière claire afin de faciliter la saisie des informations.

## 9. Évolution des interfaces

Les interfaces pourront être améliorées progressivement au cours du développement.

Les évolutions envisagées sont :

- Amélioration du thème graphique.
- Ajout de graphiques statistiques.
- Ajout de filtres et de recherches.
- Exportation des rapports en PDF et Excel.
- Amélioration de la présentation des tableaux.
- Ajout de fonctionnalités adaptées aux appareils mobiles dans une version ultérieure.

## 10. Conclusion

La conception des interfaces graphiques permet de définir l'organisation visuelle et fonctionnelle de l'application GESTION-TRESORERIE.

Elle servira de référence lors du développement des différents écrans avec CustomTkinter.

Une attention particulière sera accordée à la simplicité, à la lisibilité et à la facilité d'utilisation de l'application.