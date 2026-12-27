
import sqlite3
from datetime import date

from database import get_connection
from reports import calculer_solde_compte


def afficher_tableau_de_bord():
    """Afficher le résumé général de la trésorerie."""

    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        aujourd_hui = date.today().isoformat()
        debut_mois = date.today().replace(day=1).isoformat()

        # Nombre de comptes actifs
        cursor.execute("""
            SELECT COUNT(*)
            FROM comptes
            WHERE actif = 1
        """)

        nombre_comptes = cursor.fetchone()[0]

        # Calcul du solde global
        cursor.execute("""
            SELECT id
            FROM comptes
            WHERE actif = 1
        """)

        comptes = cursor.fetchall()
        solde_total = 0

        for compte in comptes:
            solde = calculer_solde_compte(compte[0], cursor)

            if solde is not None:
                solde_total += solde

        # Recettes du jour
        cursor.execute("""
            SELECT COALESCE(SUM(montant), 0)
            FROM recettes
            WHERE date_operation = ?
        """, (aujourd_hui,))

        recettes_jour = cursor.fetchone()[0]

        # Dépenses du jour
        cursor.execute("""
            SELECT COALESCE(SUM(montant), 0)
            FROM depenses
            WHERE date_operation = ?
        """, (aujourd_hui,))

        depenses_jour = cursor.fetchone()[0]

        # Recettes du mois
        cursor.execute("""
            SELECT COALESCE(SUM(montant), 0)
            FROM recettes
            WHERE date_operation BETWEEN ? AND ?
        """, (debut_mois, aujourd_hui))

        recettes_mois = cursor.fetchone()[0]

        # Dépenses du mois
        cursor.execute("""
            SELECT COALESCE(SUM(montant), 0)
            FROM depenses
            WHERE date_operation BETWEEN ? AND ?
        """, (debut_mois, aujourd_hui))

        depenses_mois = cursor.fetchone()[0]

        # Nombre total d'opérations
        cursor.execute("""
            SELECT
                (SELECT COUNT(*) FROM recettes) +
                (SELECT COUNT(*) FROM depenses) +
                (SELECT COUNT(*) FROM virements)
        """)

        nombre_operations = cursor.fetchone()[0]

        # Dix dernières opérations
        cursor.execute("""
            SELECT *
            FROM (
                SELECT
                    'Recette' AS type_operation,
                    id AS operation_id,
                    montant,
                    date_operation,
                    description
                FROM recettes

                UNION ALL

                SELECT
                    'Dépense' AS type_operation,
                    id AS operation_id,
                    montant,
                    date_operation,
                    description
                FROM depenses

                UNION ALL

                SELECT
                    'Virement' AS type_operation,
                    id AS operation_id,
                    montant,
                    date_operation,
                    description
                FROM virements
            )
            ORDER BY date_operation DESC, operation_id DESC
            LIMIT 10
        """)

        operations = cursor.fetchall()

        # Affichage du tableau de bord
        print("\n")
        print("=" * 55)
        print("             TABLEAU DE BORD FINANCIER")
        print("=" * 55)

        print(f"Date : {aujourd_hui}")
        print("-" * 55)

        print("\n--- SITUATION GENERALE ---")
        print(f"Nombre de comptes actifs : {nombre_comptes}")
        print(f"Nombre total d'opérations : {nombre_operations}")
        print(f"Solde global : {solde_total:,} FCFA")

        print("\n--- ACTIVITE DU JOUR ---")
        print(f"Recettes : {recettes_jour:,} FCFA")
        print(f"Dépenses : {depenses_jour:,} FCFA")
        print(
            f"Résultat journalier : "
            f"{recettes_jour - depenses_jour:,} FCFA"
        )

        print("\n--- ACTIVITE DU MOIS ---")
        print(f"Recettes : {recettes_mois:,} FCFA")
        print(f"Dépenses : {depenses_mois:,} FCFA")
        print(
            f"Résultat mensuel : "
            f"{recettes_mois - depenses_mois:,} FCFA"
        )

        print("\n--- LES 10 DERNIERES OPERATIONS ---")

        if not operations:
            print("Aucune opération enregistrée.")
        else:
            for operation in operations:
                print(
                    f"Type : {operation[0]} | "
                    f"Montant : {operation[2]:,} FCFA | "
                    f"Date : {operation[3]} | "
                    f"Description : {operation[4] or 'Aucune'}"
                )

        print("\n" + "=" * 55)

    except sqlite3.Error as erreur:
        print(f"Erreur lors de l'affichage du tableau de bord : {erreur}")

    finally:
        if connection:
            connection.close()
