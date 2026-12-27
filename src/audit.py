
import sqlite3

from database import get_connection


def enregistrer_action(
    action,
    details="",
    utilisateur_id=None
):
    """Enregistrer une action dans le journal d'activité."""

    if not isinstance(action, str):
        print("Erreur : action invalide.")
        return False

    if not isinstance(details, str):
        print("Erreur : détails invalides.")
        return False

    action = action.strip()
    details = details.strip()

    if not action:
        print("Erreur : le nom de l'action est obligatoire.")
        return False

    if len(action) > 100:
        print("Erreur : le nom de l'action est trop long.")
        return False

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO journal_activites (
                utilisateur_id,
                action,
                details
            )
            VALUES (?, ?, ?)
        """, (
            utilisateur_id,
            action,
            details
        ))

        connection.commit()
        return True

    except sqlite3.Error as erreur:
        connection.rollback()
        print(f"Erreur de journalisation : {erreur}")
        return False

    finally:
        connection.close()


def afficher_journal():
    """Afficher toutes les activités enregistrées."""

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT
                j.id,
                u.nom,
                j.action,
                j.details,
                j.date_action
            FROM journal_activites j
            LEFT JOIN utilisateurs u
                ON j.utilisateur_id = u.id
            ORDER BY j.id DESC
        """)

        activites = cursor.fetchall()

        print("\n========== JOURNAL DES ACTIVITES ==========")

        if not activites:
            print("Aucune activité enregistrée.")
            return

        for activite in activites:
            print("-" * 70)
            print(f"ID : {activite[0]}")
            print(f"Utilisateur : {activite[1] or 'Système'}")
            print(f"Action : {activite[2]}")
            print(f"Détails : {activite[3] or 'Aucun'}")
            print(f"Date : {activite[4]}")

        print("-" * 70)

    except sqlite3.Error as erreur:
        print(f"Erreur lors de la lecture du journal : {erreur}")

    finally:
        connection.close()


def rechercher_activites_utilisateur(utilisateur_id):
    """Afficher les activités d'un utilisateur précis."""

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT
                j.id,
                u.nom,
                j.action,
                j.details,
                j.date_action
            FROM journal_activites j
            LEFT JOIN utilisateurs u
                ON j.utilisateur_id = u.id
            WHERE j.utilisateur_id = ?
            ORDER BY j.id DESC
        """, (utilisateur_id,))

        activites = cursor.fetchall()

        print("\n========== ACTIVITES DE L'UTILISATEUR ==========")

        if not activites:
            print("Aucune activité trouvée.")
            return

        for activite in activites:
            print("-" * 70)
            print(f"ID : {activite[0]}")
            print(f"Utilisateur : {activite[1] or 'Inconnu'}")
            print(f"Action : {activite[2]}")
            print(f"Détails : {activite[3] or 'Aucun'}")
            print(f"Date : {activite[4]}")

        print("-" * 70)

    except sqlite3.Error as erreur:
        print(f"Erreur lors de la recherche : {erreur}")

    finally:
        connection.close()


def rechercher_activites_par_action(action):
    """Rechercher les activités selon leur type."""

    if not isinstance(action, str) or not action.strip():
        print("Erreur : veuillez saisir une action à rechercher.")
        return

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT
                j.id,
                u.nom,
                j.action,
                j.details,
                j.date_action
            FROM journal_activites j
            LEFT JOIN utilisateurs u
                ON j.utilisateur_id = u.id
            WHERE j.action LIKE ?
            ORDER BY j.id DESC
        """, (f"%{action.strip()}%",))

        activites = cursor.fetchall()

        print("\n========== RECHERCHE DES ACTIVITES ==========")

        if not activites:
            print("Aucune activité correspondante.")
            return

        for activite in activites:
            print("-" * 70)
            print(f"ID : {activite[0]}")
            print(f"Utilisateur : {activite[1] or 'Système'}")
            print(f"Action : {activite[2]}")
            print(f"Détails : {activite[3] or 'Aucun'}")
            print(f"Date : {activite[4]}")

        print("-" * 70)

    except sqlite3.Error as erreur:
        print(f"Erreur lors de la recherche : {erreur}")

    finally:
        connection.close()
