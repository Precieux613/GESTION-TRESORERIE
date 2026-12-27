
import sqlite3
from datetime import date, datetime

from database import get_connection


def ajouter_recette(
    compte_id,
    categorie_id,
    montant,
    description="",
    date_operation=None,
    utilisateur_id=None
):
    """Enregistrer une nouvelle recette."""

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

        cursor.execute("""
            SELECT id
            FROM comptes
            WHERE id = ? AND actif = 1
        """, (compte_id,))

        if cursor.fetchone() is None:
            print("Erreur : compte introuvable ou inactif.")
            return False

        cursor.execute("""
            SELECT id
            FROM categories
            WHERE id = ?
            AND type = 'Recette'
            AND actif = 1
        """, (categorie_id,))

        if cursor.fetchone() is None:
            print("Erreur : catégorie de recette introuvable ou inactive.")
            return False

        cursor.execute("""
            INSERT INTO recettes (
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

        print("Recette enregistrée avec succès.")
        return True

    except (ValueError, TypeError):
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


def afficher_recettes():
    """Afficher toutes les recettes enregistrées."""

    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                r.id,
                c.nom,
                cat.nom,
                r.montant,
                r.date_operation,
                r.description
            FROM recettes r
            INNER JOIN comptes c
                ON r.compte_id = c.id
            INNER JOIN categories cat
                ON r.categorie_id = cat.id
            ORDER BY r.date_operation DESC, r.id DESC
        """)

        recettes = cursor.fetchall()

        print("\n========== LISTE DES RECETTES ==========")

        if not recettes:
            print("Aucune recette enregistrée.")
            return

        for recette in recettes:
            print(
                f"ID : {recette[0]} | "
                f"Compte : {recette[1]} | "
                f"Catégorie : {recette[2]} | "
                f"Montant : {recette[3]} FCFA | "
                f"Date : {recette[4]} | "
                f"Description : {recette[5] or 'Aucune'}"
            )

    except sqlite3.Error as erreur:
        print(f"Erreur lors de l'affichage des recettes : {erreur}")

    finally:
        if connection:
            connection.close()


def rechercher_recette(recette_id):
    """Rechercher une recette par son identifiant."""

    connection = None

    try:
        recette_id = int(recette_id)

        if recette_id <= 0:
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
            FROM recettes
            WHERE id = ?
        """, (recette_id,))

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
