
import sqlite3

from database import get_connection


TYPES_COMPTES = [
    "Caisse",
    "Banque",
    "Mobile Money",
    "Autre"
]


def ajouter_compte(nom, type_compte, solde_initial):
    """Ajouter un nouveau compte financier."""

    if not isinstance(nom, str) or not nom.strip():
        print("Erreur : le nom du compte est obligatoire.")
        return False

    nom = nom.strip()

    if type_compte not in TYPES_COMPTES:
        print("Erreur : type de compte invalide.")
        return False

    try:
        solde_initial = int(solde_initial)

        if solde_initial < 0:
            print("Erreur : le solde initial ne peut pas être négatif.")
            return False

    except (ValueError, TypeError):
        print("Erreur : le solde doit être un nombre entier.")
        return False

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO comptes (nom, type, solde_initial)
            VALUES (?, ?, ?)
        """, (nom, type_compte, solde_initial))

        connection.commit()

        print("Compte ajouté avec succès.")
        return True

    except sqlite3.Error as erreur:
        connection.rollback()
        print(f"Erreur lors de l'ajout : {erreur}")
        return False

    finally:
        connection.close()


def afficher_comptes():
    """Afficher tous les comptes."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, nom, type, solde_initial, actif
            FROM comptes
            ORDER BY id
        """)

        comptes = cursor.fetchall()

        print("\n========== LISTE DES COMPTES ==========")

        if not comptes:
            print("Aucun compte enregistré.")
            return

        for compte in comptes:
            statut = "Actif" if compte[4] == 1 else "Inactif"

            print(
                f"ID : {compte[0]} | "
                f"Nom : {compte[1]} | "
                f"Type : {compte[2]} | "
                f"Solde initial : {compte[3]} FCFA | "
                f"Statut : {statut}"
            )

    except sqlite3.Error as erreur:
        print(f"Erreur lors de l'affichage : {erreur}")

    finally:
        connection.close()


def rechercher_compte(compte_id):
    """Rechercher un compte par son identifiant."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, nom, type, solde_initial, actif
            FROM comptes
            WHERE id = ?
        """, (compte_id,))

        return cursor.fetchone()

    except sqlite3.Error as erreur:
        print(f"Erreur lors de la recherche : {erreur}")
        return None

    finally:
        connection.close()


def modifier_compte(compte_id, nouveau_nom, nouveau_type):
    """Modifier le nom et le type d'un compte."""

    if not isinstance(nouveau_nom, str) or not nouveau_nom.strip():
        print("Erreur : le nom du compte est obligatoire.")
        return False

    nouveau_nom = nouveau_nom.strip()

    if nouveau_type not in TYPES_COMPTES:
        print("Erreur : type de compte invalide.")
        return False

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE comptes
            SET nom = ?, type = ?
            WHERE id = ? AND actif = 1
        """, (nouveau_nom, nouveau_type, compte_id))

        if cursor.rowcount == 0:
            print("Compte introuvable ou inactif.")
            connection.rollback()
            return False

        connection.commit()

        print("Compte modifié avec succès.")
        return True

    except sqlite3.Error as erreur:
        connection.rollback()
        print(f"Erreur lors de la modification : {erreur}")
        return False

    finally:
        connection.close()


def desactiver_compte(compte_id):
    """Désactiver un compte sans supprimer son historique."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT actif
            FROM comptes
            WHERE id = ?
        """, (compte_id,))

        compte = cursor.fetchone()

        if compte is None:
            print("Compte introuvable.")
            return False

        if compte[0] == 0:
            print("Ce compte est déjà désactivé.")
            return False

        cursor.execute("""
            UPDATE comptes
            SET actif = 0
            WHERE id = ? AND actif = 1
        """, (compte_id,))

        if cursor.rowcount == 0:
            connection.rollback()
            print("La désactivation du compte a échoué.")
            return False

        connection.commit()

        print("Compte désactivé avec succès.")
        return True

    except sqlite3.Error as erreur:
        connection.rollback()
        print(f"Erreur lors de la désactivation : {erreur}")
        return False

    finally:
        connection.close()
