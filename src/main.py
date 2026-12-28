
from getpass import getpass

from database import initialize_database, get_connection

from accounts import (
    ajouter_compte,
    afficher_comptes,
    rechercher_compte,
    modifier_compte,
    desactiver_compte
)

from categories import (
    ajouter_categorie,
    afficher_categories,
    desactiver_categorie
)

from receipts import ajouter_recette, afficher_recettes
from expenses import ajouter_depense, afficher_depenses
from transfers import effectuer_virement, afficher_virements

from reports import (
    afficher_soldes_comptes,
    rapport_journalier,
    rapport_hebdomadaire,
    rapport_mensuel,
    rapport_personnalise
)

from dashboard import afficher_tableau_de_bord

from alerts import (
    afficher_alertes,
    afficher_comptes_a_faible_solde,
    afficher_prevision_simple
)

from audit import enregistrer_action, afficher_journal

from backups import (
    sauvegarder_base,
    lister_sauvegardes,
    restaurer_sauvegarde
)

from users import (
    ajouter_utilisateur,
    authentifier_utilisateur,
    afficher_utilisateurs,
    modifier_role_utilisateur,
    changer_mot_de_passe,
    desactiver_utilisateur
)


UTILISATEUR_CONNECTE = None


# =====================================================
# FONCTIONS GENERALES
# =====================================================

def lire_entier(message):

    while True:
        try:
            return int(input(message).strip())

        except ValueError:
            print("Erreur : veuillez saisir un nombre entier.")


def lire_texte(message):
    return input(message).strip()


def enregistrer(action, details=""):
    """Enregistrer une action dans le journal."""

    utilisateur_id = (
        UTILISATEUR_CONNECTE["id"]
        if UTILISATEUR_CONNECTE else None
    )

    resultat = enregistrer_action(
        action,
        details,
        utilisateur_id
    )

    if not resultat:
        print(
            "Attention : l'action n'a pas pu être "
            "enregistrée dans le journal."
        )


def est_administrateur():

    return (
        UTILISATEUR_CONNECTE is not None
        and UTILISATEUR_CONNECTE["role"] == "Administrateur"
    )


def acces_administrateur():
    """Vérifier que l'utilisateur est administrateur."""

    if not est_administrateur():
        print("Accès réservé à l'administrateur.")
        return False

    return True


# =====================================================
# INITIALISATION DU PREMIER ADMINISTRATEUR
# =====================================================

def initialiser_premier_administrateur():
    """Créer un administrateur si aucun administrateur actif n'existe."""

    connection = get_connection()

    try:
        nombre_administrateurs = connection.execute("""
            SELECT COUNT(*)
            FROM utilisateurs
            WHERE role = 'Administrateur'
            AND actif = 1
        """).fetchone()[0]

    finally:
        connection.close()

    if nombre_administrateurs == 0:

        print(
            "\n========== CREATION D'UN ADMINISTRATEUR =========="
        )

        print(
            "Aucun administrateur actif n'a été trouvé."
        )

        nom = lire_texte("Nom complet : ")
        identifiant = lire_texte("Nom d'utilisateur : ")

        while True:

            mot_de_passe = getpass(
                "Mot de passe (8 caractères minimum) : "
            )

            confirmation = getpass(
                "Confirmer le mot de passe : "
            )

            if mot_de_passe != confirmation:
                print("Les mots de passe ne correspondent pas.")

            elif len(mot_de_passe) < 8:
                print(
                    "Le mot de passe doit contenir "
                    "au moins 8 caractères."
                )

            else:
                break

        if ajouter_utilisateur(
            nom,
            identifiant,
            mot_de_passe,
            "Administrateur"
        ):
            print("Administrateur créé avec succès.")


# =====================================================
# CONNEXION
# =====================================================

def connexion():

    global UTILISATEUR_CONNECTE

    print("\n========== CONNEXION ==========")

    identifiant = lire_texte("Nom d'utilisateur : ")
    mot_de_passe = getpass("Mot de passe : ")

    utilisateur = authentifier_utilisateur(
        identifiant,
        mot_de_passe
    )

    if utilisateur is None:
        return False

    UTILISATEUR_CONNECTE = utilisateur

    enregistrer(
        "CONNEXION",
        f"Connexion de {utilisateur['nom_utilisateur']}"
    )

    print(f"\nBienvenue, {utilisateur['nom']}.")

    return True


# =====================================================
# GESTION DES COMPTES
# =====================================================

def menu_comptes():

    while True:

        print("\n========== GESTION DES COMPTES ==========")

        if est_administrateur():
            print("1. Ajouter un compte")

        print("2. Afficher les comptes")

        if est_administrateur():
            print("3. Modifier un compte")
            print("4. Désactiver un compte")

        print("0. Retour")

        choix = lire_texte("Votre choix : ")

        if choix == "1":

            if not acces_administrateur():
                continue

            nom = lire_texte("Nom du compte : ")

            print("1. Caisse")
            print("2. Banque")
            print("3. Mobile Money")
            print("4. Autre")

            types = {
                "1": "Caisse",
                "2": "Banque",
                "3": "Mobile Money",
                "4": "Autre"
            }

            type_compte = types.get(
                lire_texte("Type : ")
            )

            if type_compte is None:
                print("Type invalide.")
                continue

            solde = lire_entier(
                "Solde initial en FCFA : "
            )

            if ajouter_compte(nom, type_compte, solde):
                enregistrer("AJOUT_COMPTE", nom)

        elif choix == "2":

            afficher_comptes()

        elif choix == "3":

            if not acces_administrateur():
                continue

            afficher_comptes()

            compte_id = lire_entier("ID du compte : ")

            compte = rechercher_compte(compte_id)

            if compte is None or compte[4] == 0:
                print("Compte introuvable ou inactif.")
                continue

            nouveau_nom = lire_texte("Nouveau nom : ")

            print("1. Caisse")
            print("2. Banque")
            print("3. Mobile Money")
            print("4. Autre")

            types = {
                "1": "Caisse",
                "2": "Banque",
                "3": "Mobile Money",
                "4": "Autre"
            }

            nouveau_type = types.get(
                lire_texte("Nouveau type : ")
            )

            if nouveau_type is None:
                print("Type invalide.")
                continue

            if modifier_compte(
                compte_id,
                nouveau_nom,
                nouveau_type
            ):
                enregistrer(
                    "MODIFICATION_COMPTE",
                    nouveau_nom
                )

        elif choix == "4":

            if not acces_administrateur():
                continue

            afficher_comptes()

            compte_id = lire_entier(
                "ID du compte à désactiver : "
            )

            confirmation = lire_texte(
                "Confirmer ? (oui/non) : "
            ).lower()

            if confirmation == "oui":

                if desactiver_compte(compte_id):
                    enregistrer(
                        "DESACTIVATION_COMPTE",
                        str(compte_id)
                    )

        elif choix == "0":
            break

        else:
            print("Choix invalide ou accès refusé.")


# =====================================================
# GESTION DES CATEGORIES
# =====================================================

def menu_categories():

    while True:

        print("\n========== GESTION DES CATEGORIES ==========")

        if est_administrateur():
            print("1. Ajouter une catégorie")

        print("2. Afficher les catégories")

        if est_administrateur():
            print("3. Désactiver une catégorie")

        print("0. Retour")

        choix = lire_texte("Votre choix : ")

        if choix == "1":

            if not acces_administrateur():
                continue

            nom = lire_texte("Nom : ")

            print("1. Recette")
            print("2. Dépense")

            types = {
                "1": "Recette",
                "2": "Depense"
            }

            type_categorie = types.get(
                lire_texte("Type : ")
            )

            if type_categorie is None:
                print("Type invalide.")
                continue

            if ajouter_categorie(nom, type_categorie):
                enregistrer(
                    "AJOUT_CATEGORIE",
                    nom
                )

        elif choix == "2":

            afficher_categories()

        elif choix == "3":

            if not acces_administrateur():
                continue

            afficher_categories()

            categorie_id = lire_entier(
                "ID de la catégorie : "
            )

            confirmation = lire_texte(
                "Confirmer ? (oui/non) : "
            ).lower()

            if confirmation == "oui":

                if desactiver_categorie(categorie_id):
                    enregistrer(
                        "DESACTIVATION_CATEGORIE",
                        str(categorie_id)
                    )

        elif choix == "0":
            break

        else:
            print("Choix invalide ou accès refusé.")


# =====================================================
# GESTION DES RECETTES
# =====================================================

def menu_recettes():

    while True:

        print("\n========== GESTION DES RECETTES ==========")

        print("1. Enregistrer une recette")
        print("2. Afficher les recettes")
        print("0. Retour")

        choix = lire_texte("Votre choix : ")

        if choix == "1":

            afficher_comptes()

            compte_id = lire_entier("ID du compte : ")

            afficher_categories("Recette")

            categorie_id = lire_entier(
                "ID de la catégorie : "
            )

            montant = lire_entier(
                "Montant en FCFA : "
            )

            description = lire_texte("Description : ")

            date_operation = lire_texte(
                "Date (AAAA-MM-JJ, vide pour aujourd'hui) : "
            )

            if ajouter_recette(
                compte_id,
                categorie_id,
                montant,
                description,
                date_operation or None,
                UTILISATEUR_CONNECTE["id"]
            ):
                enregistrer(
                    "AJOUT_RECETTE",
                    f"Montant : {montant} FCFA"
                )

        elif choix == "2":

            afficher_recettes()

        elif choix == "0":
            break

        else:
            print("Choix invalide.")


# =====================================================
# GESTION DES DEPENSES
# =====================================================

def menu_depenses():

    while True:

        print("\n========== GESTION DES DEPENSES ==========")

        print("1. Enregistrer une dépense")
        print("2. Afficher les dépenses")
        print("0. Retour")

        choix = lire_texte("Votre choix : ")

        if choix == "1":

            afficher_comptes()

            compte_id = lire_entier("ID du compte : ")

            afficher_categories("Depense")

            categorie_id = lire_entier(
                "ID de la catégorie : "
            )

            montant = lire_entier(
                "Montant en FCFA : "
            )

            description = lire_texte("Description : ")

            date_operation = lire_texte(
                "Date (AAAA-MM-JJ, vide pour aujourd'hui) : "
            )

            if ajouter_depense(
                compte_id,
                categorie_id,
                montant,
                description,
                date_operation or None,
                UTILISATEUR_CONNECTE["id"]
            ):
                enregistrer(
                    "AJOUT_DEPENSE",
                    f"Montant : {montant} FCFA"
                )

        elif choix == "2":

            afficher_depenses()

        elif choix == "0":
            break

        else:
            print("Choix invalide.")


# =====================================================
# GESTION DES VIREMENTS
# =====================================================

def menu_virements():

    while True:

        print("\n========== GESTION DES VIREMENTS ==========")

        print("1. Effectuer un virement")
        print("2. Afficher les virements")
        print("0. Retour")

        choix = lire_texte("Votre choix : ")

        if choix == "1":

            afficher_comptes()

            source_id = lire_entier(
                "ID du compte source : "
            )

            destination_id = lire_entier(
                "ID du compte destinataire : "
            )

            montant = lire_entier(
                "Montant en FCFA : "
            )

            description = lire_texte("Description : ")

            date_operation = lire_texte(
                "Date (AAAA-MM-JJ, vide pour aujourd'hui) : "
            )

            if effectuer_virement(
                source_id,
                destination_id,
                montant,
                description,
                date_operation or None,
                UTILISATEUR_CONNECTE["id"]
            ):
                enregistrer(
                    "VIREMENT",
                    f"Montant : {montant} FCFA"
                )

        elif choix == "2":

            afficher_virements()

        elif choix == "0":
            break

        else:
            print("Choix invalide.")


# =====================================================
# RAPPORTS FINANCIERS
# =====================================================

def menu_rapports():

    while True:

        print("\n========== RAPPORTS FINANCIERS ==========")

        print("1. Soldes des comptes")
        print("2. Rapport journalier")
        print("3. Rapport hebdomadaire")
        print("4. Rapport mensuel")
        print("5. Rapport personnalisé")
        print("0. Retour")

        choix = lire_texte("Votre choix : ")

        if choix == "1":
            afficher_soldes_comptes()

        elif choix == "2":
            rapport_journalier()

        elif choix == "3":
            rapport_hebdomadaire()

        elif choix == "4":
            rapport_mensuel()

        elif choix == "5":
            rapport_personnalise()

        elif choix == "0":
            break

        else:
            print("Choix invalide.")


# =====================================================
# ALERTES
# =====================================================

def menu_alertes():

    while True:

        print("\n========== ALERTES FINANCIERES ==========")

        print("1. Toutes les alertes")
        print("2. Comptes à faible solde")
        print("3. Prévisions financières")
        print("0. Retour")

        choix = lire_texte("Votre choix : ")

        if choix == "1":

            afficher_alertes()

        elif choix == "2":

            seuil = lire_entier(
                "Seuil minimum en FCFA : "
            )

            afficher_comptes_a_faible_solde(seuil)

        elif choix == "3":

            afficher_prevision_simple()

        elif choix == "0":
            break

        else:
            print("Choix invalide.")


# =====================================================
# GESTION DES UTILISATEURS
# =====================================================

def menu_utilisateurs():

    if not acces_administrateur():
        return

    while True:

        print("\n========== GESTION DES UTILISATEURS ==========")

        print("1. Ajouter un utilisateur")
        print("2. Afficher les utilisateurs")
        print("3. Modifier un rôle")
        print("4. Désactiver un utilisateur")
        print("5. Changer mon mot de passe")
        print("0. Retour")

        choix = lire_texte("Votre choix : ")

        if choix == "1":

            nom = lire_texte("Nom complet : ")

            identifiant = lire_texte(
                "Nom d'utilisateur : "
            )

            mot_de_passe = getpass("Mot de passe : ")

            print("1. Administrateur")
            print("2. Utilisateur")

            roles = {
                "1": "Administrateur",
                "2": "Utilisateur"
            }

            role = roles.get(
                lire_texte("Rôle : ")
            )

            if role is None:
                print("Rôle invalide.")
                continue

            if ajouter_utilisateur(
                nom,
                identifiant,
                mot_de_passe,
                role
            ):
                enregistrer(
                    "AJOUT_UTILISATEUR",
                    identifiant
                )

        elif choix == "2":

            afficher_utilisateurs()

        elif choix == "3":

            afficher_utilisateurs()

            utilisateur_id = lire_entier(
                "ID de l'utilisateur : "
            )

            if utilisateur_id == UTILISATEUR_CONNECTE["id"]:
                print("Vous ne pouvez pas modifier votre propre rôle.")
                continue

            print("1. Administrateur")
            print("2. Utilisateur")

            roles = {
                "1": "Administrateur",
                "2": "Utilisateur"
            }

            nouveau_role = roles.get(
                lire_texte("Nouveau rôle : ")
            )

            if nouveau_role is None:
                print("Rôle invalide.")
                continue

            if modifier_role_utilisateur(
                utilisateur_id,
                nouveau_role
            ):
                enregistrer(
                    "MODIFICATION_ROLE",
                    str(utilisateur_id)
                )

        elif choix == "4":

            afficher_utilisateurs()

            utilisateur_id = lire_entier(
                "ID à désactiver : "
            )

            if utilisateur_id == UTILISATEUR_CONNECTE["id"]:
                print("Vous ne pouvez pas désactiver votre propre compte.")
                continue

            confirmation = lire_texte(
                "Confirmer ? (oui/non) : "
            ).lower()

            if confirmation == "oui":

                if desactiver_utilisateur(utilisateur_id):
                    enregistrer(
                        "DESACTIVATION_UTILISATEUR",
                        str(utilisateur_id)
                    )

        elif choix == "5":

            ancien = getpass("Ancien mot de passe : ")

            nouveau = getpass("Nouveau mot de passe : ")

            if changer_mot_de_passe(
                UTILISATEUR_CONNECTE["id"],
                ancien,
                nouveau
            ):
                enregistrer("CHANGEMENT_MOT_DE_PASSE")

        elif choix == "0":
            break

        else:
            print("Choix invalide.")


# =====================================================
# JOURNAL DES ACTIVITES
# =====================================================

def menu_journal():

    if not acces_administrateur():
        return

    afficher_journal()


# =====================================================
# SAUVEGARDES ET RESTAURATION
# =====================================================

def menu_sauvegardes():

    global UTILISATEUR_CONNECTE

    if not acces_administrateur():
        return

    while True:

        print("\n========== SAUVEGARDES ==========")

        print("1. Créer une sauvegarde")
        print("2. Afficher les sauvegardes")
        print("3. Restaurer une sauvegarde")
        print("0. Retour")

        choix = lire_texte("Votre choix : ")

        if choix == "1":

            chemin = sauvegarder_base()

            if chemin:
                enregistrer(
                    "SAUVEGARDE",
                    chemin.name
                )

        elif choix == "2":

            sauvegardes = lister_sauvegardes()

            if not sauvegardes:
                print("Aucune sauvegarde disponible.")

        elif choix == "3":

            sauvegardes = lister_sauvegardes()

            if not sauvegardes:
                print("Aucune sauvegarde disponible.")
                continue

            numero = lire_entier(
                "Numéro de la sauvegarde : "
            )

            if numero < 1 or numero > len(sauvegardes):
                print("Numéro invalide.")
                continue

            chemin = sauvegardes[numero - 1]

            confirmation = lire_texte(
                "Cette action remplacera les données actuelles. "
                "Confirmer ? (oui/non) : "
            ).lower()

            if confirmation == "oui":

                if restaurer_sauvegarde(chemin):

                    print("Restauration effectuée.")
                    print("Vous allez devoir vous reconnecter.")

                    UTILISATEUR_CONNECTE = None

                    return

        elif choix == "0":
            break

        else:
            print("Choix invalide.")


# =====================================================
# TABLEAU DE BORD
# =====================================================

def menu_tableau_de_bord():

    afficher_tableau_de_bord()


# =====================================================
# MENU PRINCIPAL
# =====================================================

def menu_principal():

    global UTILISATEUR_CONNECTE

    initialize_database()

    initialiser_premier_administrateur()

    while True:

        if not connexion():

            print("Connexion impossible. Réessayez.")
            continue

        while UTILISATEUR_CONNECTE is not None:

            print("\n==========================================")
            print("       GESTION DE TRESORERIE")
            print("==========================================")

            print(
                f"Utilisateur : {UTILISATEUR_CONNECTE['nom']}"
            )

            print(
                f"Rôle : {UTILISATEUR_CONNECTE['role']}"
            )

            print("------------------------------------------")

            print("1. Tableau de bord")
            print("2. Gestion des comptes")
            print("3. Gestion des catégories")
            print("4. Gestion des recettes")
            print("5. Gestion des dépenses")
            print("6. Gestion des virements")
            print("7. Rapports financiers")
            print("8. Alertes financières")
            print("9. Changer mon mot de passe")
            print("10. Déconnexion")

            if est_administrateur():

                print("------------------------------------------")

                print("11. Gestion des utilisateurs")
                print("12. Journal des activités")
                print("13. Sauvegardes et restauration")

            print("==========================================")

            choix = lire_texte("Votre choix : ")

            if choix == "1":

                menu_tableau_de_bord()

            elif choix == "2":

                menu_comptes()

            elif choix == "3":

                menu_categories()

            elif choix == "4":

                menu_recettes()

            elif choix == "5":

                menu_depenses()

            elif choix == "6":

                menu_virements()

            elif choix == "7":

                menu_rapports()

            elif choix == "8":

                menu_alertes()

            elif choix == "9":

                ancien = getpass("Ancien mot de passe : ")

                nouveau = getpass("Nouveau mot de passe : ")

                if changer_mot_de_passe(
                    UTILISATEUR_CONNECTE["id"],
                    ancien,
                    nouveau
                ):
                    enregistrer(
                        "CHANGEMENT_MOT_DE_PASSE"
                    )

            elif choix == "10":

                enregistrer(
                    "DECONNEXION",
                    UTILISATEUR_CONNECTE["nom_utilisateur"]
                )

                print("Déconnexion effectuée.")

                break

            elif choix == "11" and est_administrateur():

                menu_utilisateurs()

            elif choix == "12" and est_administrateur():

                menu_journal()

            elif choix == "13" and est_administrateur():

                menu_sauvegardes()

            else:

                print("Choix invalide.")

        UTILISATEUR_CONNECTE = None


# =====================================================
# LANCEMENT DU PROGRAMME
# =====================================================

if __name__ == "__main__":

    menu_principal()
