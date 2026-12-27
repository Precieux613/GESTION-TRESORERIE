
import sqlite3
from datetime import date, datetime

from database import get_connection
from expenses import calculer_solde_disponible


def effectuer_virement(
    compte_source_id,
    compte_destination_id,
    montant,
    description="",
    date_operation=None,
    utilisateur_id=None
):
    """Effectuer un virement entre deux comptes."""

    connection = None

    try:
        compte_source_id = int(compte_source_id)
        compte_destination_id = int(compte_destination_id)
        montant = int(montant)

        if compte_source_id <= 0 or compte_destination_id <= 0:
            print("Erreur : identifiant de compte invalide.")
            return False

        if montant <= 0:
            print("Erreur : le montant doit être supérieur à zéro.")
            return False

        if compte_source_id == compte_destination_id:
            print("Erreur : les deux comptes doivent être différents.")
            return False

        if date_operation is None or not str(date_operation).strip():
            date_operation = date.today().isoformat()
        else:
            date_operation = str(date_operation).strip()
            datetime.strptime(date_operation, "%Y-%m-%d")

        description = str(description).strip()

        connection = get_connection()
        cursor = connection.cursor()

        # Sécuriser la transaction avant de vérifier le solde.
        cursor.execute("BEGIN IMMEDIATE")

        # Vérifier le compte source.
        cursor.execute("""
            SELECT id
            FROM comptes
            WHERE id = ? AND actif = 1
        """, (compte_source_id,))

        if cursor.fetchone() is None:
            print("Erreur : compte source introuvable ou inactif.")
            connection.rollback()
            return False

        # Vérifier le compte destinataire.
        cursor.execute("""
            SELECT id
            FROM comptes
            WHERE id = ? AND actif = 1
        """, (compte_destination_id,))

        if cursor.fetchone() is None:
            print("Erreur : compte destinataire introuvable ou inactif.")
            connection.rollback()
            return False

        # Calculer le solde réel du compte source.
        solde = calculer_solde_disponible(
            compte_source_id,
            cursor
        )

        if solde is None:
            print("Erreur : impossible de calculer le solde.")
            connection.rollback()
            return False

        if solde < montant:
            print(
                f"Virement refusé : solde insuffisant. "
                f"Solde disponible : {solde} FCFA."
            )
            connection.rollback()
            return False

        # Enregistrer le virement.
        cursor.execute("""
            INSERT INTO virements (
                compte_source_id,
                compte_destination_id,
                utilisateur_id,
                montant,
                date_operation,
                description
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            compte_source_id,
            compte_destination_id,
            utilisateur_id,
            montant,
            date_operation,
            description
        ))

        connection.commit()

        print("Virement effectué avec succès.")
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

        print(f"Erreur lors du virement : {erreur}")
        return False

    finally:
        if connection:
            connection.close()


def afficher_virements():
    """Afficher l'historique des virements."""

    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                v.id,
                source.nom,
                destination.nom,
                v.montant,
                v.date_operation,
                v.description
            FROM virements v

            INNER JOIN comptes source
                ON v.compte_source_id = source.id

            INNER JOIN comptes destination
                ON v.compte_destination_id = destination.id

            ORDER BY v.date_operation DESC, v.id DESC
        """)

        virements = cursor.fetchall()

        print("\n========== HISTORIQUE DES VIREMENTS ==========")

        if not virements:
            print("Aucun virement enregistré.")
            return

        for virement in virements:
            print(
                f"ID : {virement[0]} | "
                f"Source : {virement[1]} | "
                f"Destination : {virement[2]} | "
                f"Montant : {virement[3]} FCFA | "
                f"Date : {virement[4]} | "
                f"Description : {virement[5] or 'Aucune'}"
            )

    except sqlite3.Error as erreur:
        print(f"Erreur lors de l'affichage des virements : {erreur}")

    finally:
        if connection:
            connection.close()


def rechercher_virement(virement_id):
    """Rechercher un virement par son identifiant."""

    connection = None

    try:
        virement_id = int(virement_id)

        if virement_id <= 0:
            print("Erreur : identifiant invalide.")
            return None

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                id,
                compte_source_id,
                compte_destination_id,
                utilisateur_id,
                montant,
                date_operation,
                description
            FROM virements
            WHERE id = ?
        """, (virement_id,))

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
