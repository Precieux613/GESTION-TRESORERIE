
import hashlib
import secrets
import hmac
import sqlite3

from database import get_connection


ROLES = [
    "Administrateur",
    "Utilisateur"
]

ITERATIONS = 600000


def hacher_mot_de_passe(mot_de_passe):
    """Hacher un mot de passe de manière sécurisée."""

    sel = secrets.token_hex(16)

    empreinte = hashlib.pbkdf2_hmac(
        "sha256",
        mot_de_passe.encode("utf-8"),
        sel.encode("utf-8"),
        ITERATIONS
    )

    return (
        f"pbkdf2_sha256${ITERATIONS}"
        f"${sel}${empreinte.hex()}"
    )


def verifier_mot_de_passe(mot_de_passe, mot_de_passe_hash):
    """Vérifier un mot de passe."""

    try:
        algorithme, iterations, sel, empreinte_stockee = (
            mot_de_passe_hash.split("$")
        )

        nombre_iterations = int(iterations)

        if algorithme != "pbkdf2_sha256":
            return False

        if nombre_iterations < 100000 or nombre_iterations > 2000000:
            return False

        if len(sel) != 32:
            return False

        if len(empreinte_stockee) != 64:
            return False

        nouvelle_empreinte = hashlib.pbkdf2_hmac(
            "sha256",
            mot_de_passe.encode("utf-8"),
            sel.encode("utf-8"),
            nombre_iterations
        ).hex()

        return hmac.compare_digest(
            nouvelle_empreinte,
            empreinte_stockee
        )

    except (ValueError, AttributeError, TypeError):
        return False


def ajouter_utilisateur(nom, nom_utilisateur, mot_de_passe, role):
    """Créer un nouvel utilisateur."""

    if not all(
        isinstance(valeur, str)
        for valeur in (nom, nom_utilisateur, mot_de_passe, role)
    ):
        print("Erreur : informations invalides.")
        return False

    nom = nom.strip()
    nom_utilisateur = nom_utilisateur.strip().lower()

    if not nom or not nom_utilisateur:
        print("Erreur : le nom et l'identifiant sont obligatoires.")
        return False

    if len(nom_utilisateur) > 50:
        print("Erreur : l'identifiant ne doit pas dépasser 50 caractères.")
        return False

    if len(mot_de_passe) < 8:
        print("Erreur : le mot de passe doit contenir au moins 8 caractères.")
        return False

    if role not in ROLES:
        print("Erreur : rôle invalide.")
        return False

    mot_de_passe_hash = hacher_mot_de_passe(mot_de_passe)

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO utilisateurs (
                nom,
                nom_utilisateur,
                mot_de_passe_hash,
                role
            )
            VALUES (?, ?, ?, ?)
        """, (
            nom,
            nom_utilisateur,
            mot_de_passe_hash,
            role
        ))

        connection.commit()

        print("Utilisateur créé avec succès.")
        return True

    except sqlite3.IntegrityError:
        connection.rollback()
        print("Erreur : cet identifiant est déjà utilisé.")
        return False

    except sqlite3.Error as erreur:
        connection.rollback()
        print(f"Erreur lors de la création : {erreur}")
        return False

    finally:
        connection.close()


def authentifier_utilisateur(nom_utilisateur, mot_de_passe):
    """Vérifier les identifiants d'un utilisateur."""

    if not isinstance(nom_utilisateur, str):
        print("Identifiant ou mot de passe incorrect.")
        return None

    if not isinstance(mot_de_passe, str):
        print("Identifiant ou mot de passe incorrect.")
        return None

    nom_utilisateur = nom_utilisateur.strip().lower()

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT
                id,
                nom,
                nom_utilisateur,
                mot_de_passe_hash,
                role,
                actif
            FROM utilisateurs
            WHERE nom_utilisateur = ?
        """, (nom_utilisateur,))

        utilisateur = cursor.fetchone()

        if utilisateur is None:
            print("Identifiant ou mot de passe incorrect.")
            return None

        if utilisateur[5] != 1:
            print("Ce compte utilisateur est désactivé.")
            return None

        if not verifier_mot_de_passe(
            mot_de_passe,
            utilisateur[3]
        ):
            print("Identifiant ou mot de passe incorrect.")
            return None

        print(f"Bienvenue, {utilisateur[1]} !")

        return {
            "id": utilisateur[0],
            "nom": utilisateur[1],
            "nom_utilisateur": utilisateur[2],
            "role": utilisateur[4]
        }

    finally:
        connection.close()


def afficher_utilisateurs():
    """Afficher les utilisateurs enregistrés."""

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT id, nom, nom_utilisateur, role, actif
            FROM utilisateurs
            ORDER BY id
        """)

        utilisateurs = cursor.fetchall()

        print("\n========== LISTE DES UTILISATEURS ==========")

        if not utilisateurs:
            print("Aucun utilisateur enregistré.")
            return

        for utilisateur in utilisateurs:
            statut = "Actif" if utilisateur[4] == 1 else "Inactif"

            print(
                f"ID : {utilisateur[0]} | "
                f"Nom : {utilisateur[1]} | "
                f"Identifiant : {utilisateur[2]} | "
                f"Rôle : {utilisateur[3]} | "
                f"Statut : {statut}"
            )

    finally:
        connection.close()


def modifier_role_utilisateur(utilisateur_id, nouveau_role):
    """Modifier le rôle d'un utilisateur."""

    if nouveau_role not in ROLES:
        print("Erreur : rôle invalide.")
        return False

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("BEGIN IMMEDIATE")

        cursor.execute("""
            SELECT role
            FROM utilisateurs
            WHERE id = ? AND actif = 1
        """, (utilisateur_id,))

        utilisateur = cursor.fetchone()

        if utilisateur is None:
            print("Utilisateur introuvable ou inactif.")
            connection.rollback()
            return False

        ancien_role = utilisateur[0]

        if (
            ancien_role == "Administrateur"
            and nouveau_role != "Administrateur"
        ):
            cursor.execute("""
                SELECT COUNT(*)
                FROM utilisateurs
                WHERE role = 'Administrateur'
                AND actif = 1
            """)

            nombre_administrateurs = cursor.fetchone()[0]

            if nombre_administrateurs <= 1:
                print(
                    "Opération refusée : impossible de rétrograder "
                    "le dernier administrateur actif."
                )
                connection.rollback()
                return False

        cursor.execute("""
            UPDATE utilisateurs
            SET role = ?
            WHERE id = ? AND actif = 1
        """, (nouveau_role, utilisateur_id))

        connection.commit()

        print("Rôle modifié avec succès.")
        return True

    except sqlite3.Error as erreur:
        connection.rollback()
        print(f"Erreur lors de la modification du rôle : {erreur}")
        return False

    finally:
        connection.close()


def changer_mot_de_passe(
    utilisateur_id,
    ancien_mot_de_passe,
    nouveau_mot_de_passe
):
    """Changer le mot de passe d'un utilisateur."""

    if not isinstance(nouveau_mot_de_passe, str):
        print("Erreur : nouveau mot de passe invalide.")
        return False

    if len(nouveau_mot_de_passe) < 8:
        print(
            "Erreur : le nouveau mot de passe doit contenir "
            "au moins 8 caractères."
        )
        return False

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT mot_de_passe_hash
            FROM utilisateurs
            WHERE id = ? AND actif = 1
        """, (utilisateur_id,))

        utilisateur = cursor.fetchone()

        if utilisateur is None:
            print("Utilisateur introuvable ou inactif.")
            return False

        if not verifier_mot_de_passe(
            ancien_mot_de_passe,
            utilisateur[0]
        ):
            print("Ancien mot de passe incorrect.")
            return False

        nouveau_hash = hacher_mot_de_passe(nouveau_mot_de_passe)

        cursor.execute("""
            UPDATE utilisateurs
            SET mot_de_passe_hash = ?
            WHERE id = ? AND actif = 1
        """, (nouveau_hash, utilisateur_id))

        connection.commit()

        print("Mot de passe modifié avec succès.")
        return True

    except sqlite3.Error as erreur:
        connection.rollback()
        print(f"Erreur lors du changement de mot de passe : {erreur}")
        return False

    finally:
        connection.close()


def desactiver_utilisateur(utilisateur_id):
    """Désactiver un utilisateur sans supprimer son historique."""

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("BEGIN IMMEDIATE")

        cursor.execute("""
            SELECT role
            FROM utilisateurs
            WHERE id = ? AND actif = 1
        """, (utilisateur_id,))

        utilisateur = cursor.fetchone()

        if utilisateur is None:
            print("Utilisateur introuvable ou déjà désactivé.")
            connection.rollback()
            return False

        if utilisateur[0] == "Administrateur":

            cursor.execute("""
                SELECT COUNT(*)
                FROM utilisateurs
                WHERE role = 'Administrateur'
                AND actif = 1
            """)

            nombre_administrateurs = cursor.fetchone()[0]

            if nombre_administrateurs <= 1:
                print(
                    "Opération refusée : impossible de désactiver "
                    "le dernier administrateur actif."
                )
                connection.rollback()
                return False

        cursor.execute("""
            UPDATE utilisateurs
            SET actif = 0
            WHERE id = ? AND actif = 1
        """, (utilisateur_id,))

        connection.commit()

        print("Utilisateur désactivé avec succès.")
        return True

    except sqlite3.Error as erreur:
        connection.rollback()
        print(f"Erreur lors de la désactivation : {erreur}")
        return False

    finally:
        connection.close()
