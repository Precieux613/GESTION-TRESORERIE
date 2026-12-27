
import sqlite3
from datetime import date, timedelta

from database import get_connection
from reports import calculer_solde_compte


def afficher_alertes():
    """Afficher les alertes concernant les comptes financiers."""

    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, nom, type
            FROM comptes
            WHERE actif = 1
            ORDER BY nom
        """)

        comptes = cursor.fetchall()

        print("\n========== ALERTES FINANCIERES ==========")

        if not comptes:
            print("Aucun compte actif.")
            return

        nombre_alertes = 0

        for compte in comptes:
            compte_id = compte[0]
            nom = compte[1]

            solde = calculer_solde_compte(compte_id, cursor)

            if solde is None:
                continue

            if solde < 0:
                print(
                    f"[SOLDE NEGATIF] {nom} : "
                    f"{solde:,} FCFA"
                )
                nombre_alertes += 1

            elif solde == 0:
                print(
                    f"[ATTENTION] {nom} : "
                    "le solde est nul."
                )
                nombre_alertes += 1

        print("\n----------------------------------------")

        if nombre_alertes == 0:
            print("Aucune alerte financière.")
        else:
            print(f"Nombre d'alertes : {nombre_alertes}")

    except sqlite3.Error as erreur:
        print(f"Erreur lors de la consultation des alertes : {erreur}")

    finally:
        if connection:
            connection.close()


def afficher_comptes_a_faible_solde(seuil=10000):
    """Afficher les comptes dont le solde est inférieur ou égal au seuil."""

    try:
        seuil = int(seuil)

        if seuil < 0:
            print("Erreur : le seuil ne peut pas être négatif.")
            return

    except (ValueError, TypeError):
        print("Erreur : le seuil doit être un nombre entier.")
        return

    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, nom, type
            FROM comptes
            WHERE actif = 1
            ORDER BY nom
        """)

        comptes = cursor.fetchall()

        print("\n========== COMPTES A FAIBLE SOLDE ==========")
        print(f"Seuil d'alerte : {seuil:,} FCFA")

        nombre = 0

        for compte in comptes:
            solde = calculer_solde_compte(compte[0], cursor)

            if solde is not None and 0 <= solde <= seuil:
                print(
                    f"Compte : {compte[1]} | "
                    f"Type : {compte[2]} | "
                    f"Solde : {solde:,} FCFA"
                )
                nombre += 1

        if nombre == 0:
            print("Aucun compte à faible solde.")

    except sqlite3.Error as erreur:
        print(f"Erreur lors de la consultation des comptes : {erreur}")

    finally:
        if connection:
            connection.close()


def afficher_prevision_simple():
    """
    Estimer le solde futur à partir des 30 derniers jours.

    Cette prévision est indicative et ne constitue pas
    une garantie sur les mouvements financiers futurs.
    """

    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        aujourd_hui = date.today()
        date_debut = (aujourd_hui - timedelta(days=29)).isoformat()
        date_fin = aujourd_hui.isoformat()

        # Total des recettes des 30 derniers jours
        cursor.execute("""
            SELECT COALESCE(SUM(montant), 0)
            FROM recettes
            WHERE date_operation BETWEEN ? AND ?
        """, (date_debut, date_fin))

        recettes = cursor.fetchone()[0]

        # Total des dépenses des 30 derniers jours
        cursor.execute("""
            SELECT COALESCE(SUM(montant), 0)
            FROM depenses
            WHERE date_operation BETWEEN ? AND ?
        """, (date_debut, date_fin))

        depenses = cursor.fetchone()[0]

        # Calcul du solde actuel des comptes actifs
        cursor.execute("""
            SELECT id
            FROM comptes
            WHERE actif = 1
        """)

        comptes = cursor.fetchall()

        solde_actuel = 0

        for compte in comptes:
            solde = calculer_solde_compte(compte[0], cursor)

            if solde is not None:
                solde_actuel += solde

        # Calcul de la moyenne journalière
        moyenne_journaliere = (recettes - depenses) / 30

        # Prévisions
        prevision_7_jours = (
            solde_actuel + moyenne_journaliere * 7
        )

        prevision_30_jours = (
            solde_actuel + moyenne_journaliere * 30
        )

        print("\n========== PREVISION DE TRESORERIE ==========")
        print("Méthode : moyenne des 30 derniers jours")
        print(f"Solde actuel : {solde_actuel:,.0f} FCFA")

        print(
            f"Prévision à 7 jours : "
            f"{prevision_7_jours:,.0f} FCFA"
        )

        print(
            f"Prévision à 30 jours : "
            f"{prevision_30_jours:,.0f} FCFA"
        )

        print(
            "\nAttention : cette estimation suppose que "
            "les tendances récentes se poursuivent."
        )

    except sqlite3.Error as erreur:
        print(f"Erreur lors de la prévision : {erreur}")

    finally:
        if connection:
            connection.close()
