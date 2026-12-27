
import sqlite3
from datetime import date, datetime

from database import get_connection


def calculer_solde_disponible(compte_id, cursor=None):
    """Calculer le solde réel d'un compte."""

    connexion_locale = cursor is None
    connection = None

    if connexion_locale:
        connection = get_connection()
        cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT solde_initial
            FROM comptes
            WHERE id = ?
        """, (compte_id,))

        compte = cursor.fetchone()

        if compte is None:
            return None

        solde = compte[0]

        cursor.execute("""
            SELECT COALESCE(SUM(montant), 0)
            FROM recettes
            WHERE compte_id = ?
        """, (compte_id,))
        solde += cursor.fetchone()[0]

        cursor.execute("""
            SELECT COALESCE(SUM(montant), 0)
            FROM depenses
            WHERE compte_id = ?
        """, (compte_id,))
        solde -= cursor.fetchone()[0]

        cursor.execute("""
            SELECT COALESCE(SUM(montant), 0)
            FROM virements
            WHERE compte_source_id = ?
        """, (compte_id,))
        solde -= cursor.fetchone()[0]

        cursor.execute("""
            SELECT COALESCE(SUM(montant), 0)
            FROM virements
            WHERE compte_destination_id = ?
        """, (compte_id,))
        solde += cursor.fetchone()[0]

        return solde

    finally:
        if connexion_locale and connection:
            connection.close()


def ajouter_depense(
    compte_id,
    categorie_id,
    montant,
    description="",
    date_operation=None,
    utilisateur_id=None
):
    """Enregistrer une dépense si le solde est suffisant."""

    connection = None

    try:
        compte_id = int(compte_id)
        categorie_id = int(categorie_id)
        montant = int(montant)

        if compte_id <= 0 or categorie_id <= 0:
            print("Erreur : identifiant invalide.")
            return False

        if montant <= 0:
            print("Erreur : le montant doit être supérieur à zéro.")
            return False

        if date_operation is None or not str(date_operation).strip():
            date_operation = date.today().isoformat()
        else:
            date_operation = str(date_operation).strip()
            datetime.strptime(date_operation, "%Y-%m-%d")

        description = str(description).strip()

        connection = get_connection()
        cursor = connection.cursor()

        # Verrouiller l'écriture avant de vérifier le solde.
        cursor.execute("BEGIN IMMEDIATE")

        cursor.execute("""
            SELECT id
            FROM comptes
            WHERE id = ? AND actif = 1
        """, (compte_id,))

        if cursor.fetchone() is None:
            print("Erreur : compte introuvable ou inactif.")
            connection.rollback()
            return False

        cursor.execute("""
            SELECT id
            FROM categories
            WHERE id = ?
            AND type = 'Depense'
            AND actif = 1
        """, (categorie_id,))

        if cursor.fetchone() is None:
            print("Erreur : catégorie de dépense introuvable ou inactive.")
            connection.rollback()
            return False

        solde = calculer_solde_disponible(compte_id, cursor)

        if solde is None:
            print("Erreur : impossible de calculer le solde du compte.")
            connection.rollback()
            return False

        if solde < montant:
            print(
                f"Opération refusée : solde insuffisant. "
                f"Solde disponible : {solde} FCFA."
            )
            connection.rollback()
            return False

        cursor.execute("""
            INSERT INTO depenses (
                compte_id,
                categorie_id,
                utilisateur_id,
                montant,
                date_operation,
                description
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            compte_id,
            categorie_id,
            utilisateur_id,
            montant,
            date_operation,
            description
        ))

        connection.commit()

        print("Dépense enregistrée avec succès.")
        return True

    except (ValueError, TypeError):
        if connection:
            connection.rollback()

        print("Erreur : identifiant, montant ou date invalide.")
        return False

    except sqlite3.Error as erreur:
        if connection:
            connection.rollback()

        print(f"Erreur de base de données : {erreur}")
        return False

    except Exception as erreur:
        if connection:
            connection.rollback()

        print(f"Erreur lors de l'enregistrement : {erreur}")
        return False

    finally:
        if connection:
            connection.close()


def afficher_depenses():
    """Afficher toutes les dépenses."""

    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                d.id,
                c.nom,
                cat.nom,
                d.montant,
                d.date_operation,
                d.description
            FROM depenses d
            INNER JOIN comptes c
                ON d.compte_id = c.id
            INNER JOIN categories cat
                ON d.categorie_id = cat.id
            ORDER BY d.date_operation DESC, d.id DESC
        """)

        depenses = cursor.fetchall()

        print("\n========== LISTE DES DEPENSES ==========")

        if not depenses:
            print("Aucune dépense enregistrée.")
            return

        for depense in depenses:
            print(
                f"ID : {depense[0]} | "
                f"Compte : {depense[1]} | "
                f"Catégorie : {depense[2]} | "
                f"Montant : {depense[3]} FCFA | "
                f"Date : {depense[4]} | "
                f"Description : {depense[5] or 'Aucune'}"
            )

    except sqlite3.Error as erreur:
        print(f"Erreur lors de l'affichage des dépenses : {erreur}")

    finally:
        if connection:
            connection.close()


def rechercher_depense(depense_id):
    """Rechercher une dépense par son identifiant."""

    connection = None

    try:
        depense_id = int(depense_id)

        if depense_id <= 0:
            print("Erreur : identifiant invalide.")
            return None

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                id,
                compte_id,
                categorie_id,
                utilisateur_id,
                montant,
                date_operation,
                description
            FROM depenses
            WHERE id = ?
        """, (depense_id,))

        return cursor.fetchone()

    except (ValueError, TypeError):
        print("Erreur : identifiant invalide.")
        return None

    except sqlite3.Error as erreur:
        print(f"Erreur lors de la recherche : {erreur}")
        return None

    finally:
        if connection:
            connection.close()
