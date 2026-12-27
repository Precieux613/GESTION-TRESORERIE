
import sqlite3
from datetime import date, timedelta

from database import get_connection


def calculer_solde_compte(compte_id, cursor=None):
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


def afficher_soldes_comptes():
    """Afficher le solde de chaque compte actif."""

    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, nom, type, solde_initial
            FROM comptes
            WHERE actif = 1
            ORDER BY nom
        """)

        comptes = cursor.fetchall()

        print("\n========== SOLDES DES COMPTES ==========")

        if not comptes:
            print("Aucun compte actif.")
            return

        total = 0

        for compte in comptes:
            solde = calculer_solde_compte(compte[0], cursor)

            if solde is None:
                continue

            total += solde

            print(
                f"ID : {compte[0]} | "
                f"Compte : {compte[1]} | "
                f"Type : {compte[2]} | "
                f"Solde : {solde:,} FCFA"
            )

        print("----------------------------------------")
        print(f"SOLDE TOTAL : {total:,} FCFA")

    except sqlite3.Error as erreur:
        print(f"Erreur lors du calcul des soldes : {erreur}")

    finally:
        if connection:
            connection.close()


def calculer_solde_total():
    """Calculer le solde global des comptes actifs."""

    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id
            FROM comptes
            WHERE actif = 1
        """)

        comptes = cursor.fetchall()

        total = 0

        for compte in comptes:
            solde = calculer_solde_compte(compte[0], cursor)

            if solde is not None:
                total += solde

        return total

    except sqlite3.Error as erreur:
        print(f"Erreur lors du calcul du solde total : {erreur}")
        return None

    finally:
        if connection:
            connection.close()


def rapport_periode(date_debut, date_fin):
    """Calculer les recettes et dépenses sur une période."""

    connection = None

    try:
        debut = date.fromisoformat(str(date_debut))
        fin = date.fromisoformat(str(date_fin))

        if debut > fin:
            print("Erreur : la date de début doit précéder la date de fin.")
            return None

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT COALESCE(SUM(montant), 0)
            FROM recettes
            WHERE date_operation BETWEEN ? AND ?
        """, (debut.isoformat(), fin.isoformat()))

        total_recettes = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COALESCE(SUM(montant), 0)
            FROM depenses
            WHERE date_operation BETWEEN ? AND ?
        """, (debut.isoformat(), fin.isoformat()))

        total_depenses = cursor.fetchone()[0]

        resultat = total_recettes - total_depenses

        print("\n========== RAPPORT FINANCIER ==========")
        print(f"Date de début : {debut.isoformat()}")
        print(f"Date de fin : {fin.isoformat()}")
        print("---------------------------------------")
        print(f"Total recettes : {total_recettes:,} FCFA")
        print(f"Total dépenses : {total_depenses:,} FCFA")
        print("---------------------------------------")
        print(f"Résultat : {resultat:,} FCFA")

        return {
            "recettes": total_recettes,
            "depenses": total_depenses,
            "resultat": resultat
        }

    except ValueError:
        print("Erreur : format de date invalide.")
        return None

    except sqlite3.Error as erreur:
        print(f"Erreur lors du rapport financier : {erreur}")
        return None

    finally:
        if connection:
            connection.close()


def rapport_journalier():
    """Afficher le rapport de la journée."""

    aujourd_hui = date.today().isoformat()

    return rapport_periode(aujourd_hui, aujourd_hui)


def rapport_hebdomadaire():
    """Afficher le rapport des sept derniers jours."""

    aujourd_hui = date.today()
    debut = aujourd_hui - timedelta(days=6)

    return rapport_periode(
        debut.isoformat(),
        aujourd_hui.isoformat()
    )


def rapport_mensuel():
    """Afficher le rapport du mois en cours."""

    aujourd_hui = date.today()
    debut = aujourd_hui.replace(day=1)

    return rapport_periode(
        debut.isoformat(),
        aujourd_hui.isoformat()
    )


def rapport_personnalise():
    """Afficher un rapport entre deux dates choisies."""

    try:
        date_debut = input("Date de début (AAAA-MM-JJ) : ").strip()
        date_fin = input("Date de fin (AAAA-MM-JJ) : ").strip()

        debut = date.fromisoformat(date_debut)
        fin = date.fromisoformat(date_fin)

        if debut > fin:
            print("Erreur : la date de début doit précéder la date de fin.")
            return None

        return rapport_periode(
            debut.isoformat(),
            fin.isoformat()
        )

    except ValueError:
        print("Erreur : format de date invalide.")
        return None
