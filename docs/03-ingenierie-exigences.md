# DOCUMENT 03 — INGÉNIERIE DES EXIGENCES

## Projet : GESTION-TRESORERIE

**Établissement :** ESGAE  
**Année académique :** 2026-2027  
**UE :** OPS2111 — Introduction au génie logiciel  
**Responsable du projet :** Étudiant  
**Version du document :** 1.0

---

## 1. Introduction

L'ingénierie des exigences est une étape essentielle du développement logiciel. Elle consiste à identifier, analyser, organiser et documenter les besoins des futurs utilisateurs d'un système informatique.

Dans le cadre du projet GESTION-TRESORERIE, cette étape permet de définir les fonctionnalités attendues ainsi que les contraintes que l'application devra respecter.

## 2. Identification des parties prenantes

Les parties prenantes sont les personnes qui utilisent le logiciel ou qui sont concernées par son fonctionnement.

| Partie prenante | Rôle |
|---|---|
| Directeur | Consulte la situation financière et les rapports. |
| Trésorier | Enregistre et suit les recettes et les dépenses. |
| Comptable | Consulte les opérations et vérifie les mouvements financiers. |
| Caissier | Enregistre les opérations de caisse. |
| Administrateur | Gère les utilisateurs et les paramètres. |

Dans le cadre de ce projet individuel, ces rôles sont étudiés pour concevoir une application adaptée à une entreprise.

## 3. Identification des besoins

L'entreprise souhaite disposer d'un logiciel permettant de :

- Centraliser les informations financières.
- Enregistrer les recettes.
- Enregistrer les dépenses.
- Gérer plusieurs comptes financiers.
- Consulter les soldes disponibles.
- Effectuer des virements entre comptes.
- Contrôler les dépenses.
- Consulter l'historique des opérations.
- Produire des rapports financiers.
- Recevoir des alertes en cas de situation particulière.

## 4. Exigences fonctionnelles

Les exigences fonctionnelles décrivent les services que le logiciel doit fournir.

| Référence | Exigence fonctionnelle |
|---|---|
| EF01 | Le système doit permettre d'ajouter un compte financier. |
| EF02 | Le système doit permettre de modifier les informations d'un compte. |
| EF03 | Le système doit afficher la liste des comptes. |
| EF04 | Le système doit permettre d'enregistrer une recette. |
| EF05 | Le système doit permettre d'enregistrer une dépense. |
| EF06 | Le système doit mettre à jour le solde après chaque opération. |
| EF07 | Le système doit empêcher une dépense supérieure au solde disponible. |
| EF08 | Le système doit permettre d'effectuer un virement entre deux comptes. |
| EF09 | Le système doit afficher l'historique des opérations. |
| EF10 | Le système doit produire des rapports journaliers, hebdomadaires et mensuels. |
| EF11 | Le système doit afficher un tableau de bord financier. |
| EF12 | Le système doit permettre de rechercher des opérations. |
| EF13 | Le système doit permettre de gérer les utilisateurs et leurs rôles. |
| EF14 | Le système doit permettre de sauvegarder et de restaurer les données. |

## 5. Exigences non fonctionnelles

Les exigences non fonctionnelles définissent les qualités attendues du logiciel.

| Référence | Exigence non fonctionnelle |
|---|---|
| ENF01 | Le logiciel doit fonctionner sous Windows 11. |
| ENF02 | L'interface doit être simple et facile à utiliser. |
| ENF03 | Les données doivent être stockées dans une base SQLite. |
| ENF04 | Le logiciel doit limiter les accès non autorisés. |
| ENF05 | Les opérations doivent être enregistrées de manière fiable. |
| ENF06 | Le système doit fournir des résultats cohérents lors des calculs. |
| ENF07 | Le logiciel doit permettre la sauvegarde des données. |
| ENF08 | Le code source doit être organisé et maintenable. |
| ENF09 | Les messages d'erreur doivent être compréhensibles. |
| ENF10 | Les temps de réponse doivent être raisonnables pour une utilisation normale. |

## 6. Règles de gestion

Les règles de gestion définissent les conditions que le logiciel doit respecter.

- RG01 : Une recette augmente le solde du compte sélectionné.
- RG02 : Une dépense diminue le solde du compte sélectionné.
- RG03 : Une dépense ne peut pas être supérieure au solde disponible.
- RG04 : Un montant doit toujours être strictement positif.
- RG05 : Un virement diminue le solde du compte source et augmente celui du compte destinataire.
- RG06 : Un virement ne doit pas être considéré comme une recette ou une dépense.
- RG07 : Chaque opération doit posséder une date, un montant et une description.
- RG08 : Chaque opération doit être associée à un compte financier.
- RG09 : Les modifications et annulations doivent être traçables.
- RG10 : Le solde d'un compte doit pouvoir être vérifié à partir de ses opérations enregistrées.

## 7. Cas d'utilisation principaux

Les principaux cas d'utilisation sont :

1. Créer un compte financier.
2. Consulter un compte.
3. Enregistrer une recette.
4. Enregistrer une dépense.
5. Effectuer un virement.
6. Consulter l'historique des opérations.
7. Générer un rapport financier.
8. Consulter le tableau de bord.
9. Gérer les utilisateurs.
10. Sauvegarder les données.

## 8. Histoires utilisateurs

Les histoires utilisateurs permettent de présenter les fonctionnalités du point de vue des personnes qui utiliseront le logiciel.

- En tant que trésorier, je souhaite enregistrer une recette afin d'actualiser le solde de mon compte.
- En tant que trésorier, je souhaite enregistrer une dépense afin de suivre les sorties d'argent.
- En tant que directeur, je souhaite consulter le tableau de bord afin de connaître la situation financière de l'entreprise.
- En tant que comptable, je souhaite consulter l'historique afin de vérifier les opérations effectuées.
- En tant qu'administrateur, je souhaite gérer les utilisateurs afin de contrôler les accès au logiciel.

## 9. Critères d'acceptation

Une fonctionnalité est considérée comme acceptable lorsqu'elle respecte les conditions définies.

| Fonctionnalité | Critère d'acceptation |
|---|---|
| Création d'un compte | Le compte est enregistré avec ses informations obligatoires. |
| Enregistrement d'une recette | Le montant est ajouté au solde du compte. |
| Enregistrement d'une dépense | Le montant est retiré du solde si celui-ci est suffisant. |
| Dépense excessive | Le système refuse l'opération. |
| Virement | Le compte source diminue et le compte destinataire augmente du même montant. |
| Historique | Les opérations enregistrées sont consultables. |
| Rapport | Les résultats correspondent aux opérations de la période choisie. |

## 10. Priorisation des exigences

Les exigences sont classées selon leur importance pour le développement.

| Priorité | Fonctionnalités |
|---|---|
| Haute | Comptes, recettes, dépenses et calcul des soldes. |
| Moyenne | Tableau de bord, historique et virements. |
| Moyenne | Rapports et alertes. |
| Évolutive | Gestion avancée des utilisateurs et prévisions financières. |

## 11. Traçabilité des exigences

La traçabilité permet de relier les besoins aux fonctionnalités développées et aux tests réalisés.

| Besoin | Exigence | Fonctionnalité prévue | Test associé |
|---|---|---|---|
| Gérer les comptes | EF01, EF02, EF03 | Module Comptes | Vérifier la création et la modification. |
| Enregistrer les recettes | EF04, EF06 | Module Recettes | Vérifier l'augmentation du solde. |
| Enregistrer les dépenses | EF05, EF07 | Module Dépenses | Vérifier la diminution et le refus si le solde est insuffisant. |
| Effectuer des virements | EF08 | Module Virements | Vérifier les deux soldes après transfert. |
| Consulter les opérations | EF09, EF12 | Module Historique | Vérifier l'affichage et la recherche. |
| Produire des rapports | EF10, EF11 | Module Rapports et tableau de bord | Vérifier les totaux affichés. |
| Sécuriser les accès | EF13, ENF04 | Module Utilisateurs | Vérifier les autorisations. |

## 12. Conclusion

L'ingénierie des exigences a permis d'identifier les besoins des utilisateurs, de définir les fonctionnalités attendues et de préciser les règles de gestion du projet GESTION-TRESORERIE.

Ces exigences serviront de référence pour les prochaines étapes, notamment la conception de l'architecture, la modélisation de la base de données, le développement et les tests du logiciel.