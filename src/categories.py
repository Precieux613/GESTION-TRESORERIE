
import sqlite3

from database import get_connection


TYPES_CATEGORIES = [
    "Recette",
    "Depense"
]


def ajouter_categorie(nom, type_categorie):
    """Ajouter une catégorie de recette ou de dépense."""

    if not isinstance(nom, str) or not nom.strip():
        print("Erreur : le nom de la catégorie est obligatoire.")
        return False

    nom = nom.strip()

    if type_categorie not in TYPES_CATEGORIES:
        print("Erreur : type de catégorie invalide.")
        return False

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO categories (nom, type)
            VALUES (?, ?)
        """, (nom, type_categorie))

        connection.commit()

        print("Catégorie ajoutée avec succès.")
        return True

    except sqlite3.Error as erreur:
        connection.rollback()
        print(f"Erreur lors de l'ajout : {erreur}")
        return False

    finally:
        connection.close()


def afficher_categories(type_categorie=None):
    """Afficher les catégories actives, éventuellement par type."""

    if (
        type_categorie is not None
        and type_categorie not in TYPES_CATEGORIES
    ):
        print("Erreur : type de catégorie invalide.")
        return

    connection = get_connection()

    try:
        cursor = connection.cursor()

        if type_categorie:
            cursor.execute("""
                SELECT id, nom, type
                FROM categories
                WHERE type = ? AND actif = 1
                ORDER BY nom
            """, (type_categorie,))

        else:
            cursor.execute("""
                SELECT id, nom, type
                FROM categories
                WHERE actif = 1
                ORDER BY type, nom
            """)

        categories = cursor.fetchall()

        print("\n========== LISTE DES CATEGORIES ==========")

        if not categories:
            print("Aucune catégorie enregistrée.")
            return

        for categorie in categories:
            print(
                f"ID : {categorie[0]} | "
                f"Nom : {categorie[1]} | "
                f"Type : {categorie[2]}"
            )

    except sqlite3.Error as erreur:
        print(f"Erreur lors de l'affichage : {erreur}")

    finally:
        connection.close()


def rechercher_categorie(categorie_id):
    """Rechercher une catégorie par son identifiant."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, nom, type, actif
            FROM categories
            WHERE id = ?
        """, (categorie_id,))

        return cursor.fetchone()

    except sqlite3.Error as erreur:
        print(f"Erreur lors de la recherche : {erreur}")
        return None

    finally:
        connection.close()


def desactiver_categorie(categorie_id):
    """Désactiver une catégorie sans supprimer son historique."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE categories
            SET actif = 0
            WHERE id = ? AND actif = 1
        """, (categorie_id,))

        if cursor.rowcount == 0:
            print("Catégorie introuvable ou déjà désactivée.")
            connection.rollback()
            return False

        connection.commit()

        print("Catégorie désactivée avec succès.")
        return True

    except sqlite3.Error as erreur:
        connection.rollback()
        print(f"Erreur lors de la désactivation : {erreur}")
        return False

    finally:
        connection.close()
