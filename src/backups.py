
import sqlite3
from pathlib import Path
from datetime import datetime
from contextlib import closing

from database import DATABASE_PATH


# =====================================================
# CONFIGURATION
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent
BACKUP_DIR = BASE_DIR / "backups"

TABLES_REQUISES = {
    "utilisateurs",
    "comptes",
    "categories",
    "recettes",
    "depenses",
    "virements",
    "journal_activites"
}


# =====================================================
# CREATION D'UNE SAUVEGARDE
# =====================================================

def sauvegarder_base():
    """Créer une sauvegarde complète de la base de données."""

    if not DATABASE_PATH.exists():
        print("Erreur : la base de données n'existe pas.")
        return None

    chemin_sauvegarde = None

    try:
        BACKUP_DIR.mkdir(parents=True, exist_ok=True)

        date_actuelle = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        chemin_sauvegarde = (
            BACKUP_DIR / f"sauvegarde_{date_actuelle}.db"
        )

        # Éviter d'écraser une sauvegarde existante
        numero = 1

        while chemin_sauvegarde.exists():

            chemin_sauvegarde = BACKUP_DIR / (
                f"sauvegarde_{date_actuelle}_{numero}.db"
            )

            numero += 1

        # Ouvrir et fermer correctement les connexions
        with closing(sqlite3.connect(DATABASE_PATH)) as source:

            with closing(
                sqlite3.connect(chemin_sauvegarde)
            ) as destination:

                source.backup(destination)

                resultat = destination.execute(
                    "PRAGMA integrity_check"
                ).fetchone()

                if not resultat or resultat[0] != "ok":
                    raise sqlite3.DatabaseError(
                        "La sauvegarde créée est invalide."
                    )

        print("Sauvegarde créée avec succès.")
        print(f"Fichier : {chemin_sauvegarde.name}")

        return chemin_sauvegarde

    except (sqlite3.Error, OSError) as erreur:

        # Supprimer une sauvegarde incomplète si possible
        if chemin_sauvegarde is not None:
            try:
                chemin_sauvegarde.unlink(missing_ok=True)
            except OSError:
                pass

        print(f"Erreur lors de la sauvegarde : {erreur}")

        return None


# =====================================================
# LISTE DES SAUVEGARDES
# =====================================================

def lister_sauvegardes():
    """Afficher toutes les sauvegardes disponibles."""

    try:
        BACKUP_DIR.mkdir(parents=True, exist_ok=True)

        sauvegardes = sorted(
            BACKUP_DIR.glob("sauvegarde_*.db"),
            key=lambda fichier: fichier.stat().st_mtime,
            reverse=True
        )

        if not sauvegardes:
            print("Aucune sauvegarde disponible.")
            return []

        print("\n========== SAUVEGARDES DISPONIBLES ==========")

        for numero, fichier in enumerate(
            sauvegardes,
            start=1
        ):

            date_modification = datetime.fromtimestamp(
                fichier.stat().st_mtime
            )

            print(
                f"{numero}. {fichier.name} "
                f"| Date : "
                f"{date_modification.strftime('%d/%m/%Y %H:%M:%S')}"
            )

        return sauvegardes

    except OSError as erreur:

        print(
            f"Erreur lors de la lecture des sauvegardes : {erreur}"
        )

        return []


# =====================================================
# VERIFICATION D'UNE SAUVEGARDE
# =====================================================

def verifier_sauvegarde(chemin_sauvegarde):
    """Vérifier l'intégrité et la structure d'une sauvegarde."""

    with closing(
        sqlite3.connect(chemin_sauvegarde)
    ) as connection:

        # Vérification de l'intégrité
        resultat = connection.execute(
            "PRAGMA integrity_check"
        ).fetchone()

        if not resultat or resultat[0] != "ok":
            return False

        # Vérification des clés étrangères
        erreurs_cles = connection.execute(
            "PRAGMA foreign_key_check"
        ).fetchall()

        if erreurs_cles:
            return False

        # Récupération des tables existantes
        tables = {
            ligne[0]
            for ligne in connection.execute("""
                SELECT name
                FROM sqlite_master
                WHERE type = 'table'
            """).fetchall()
        }

        if not TABLES_REQUISES.issubset(tables):
            return False

    return True


# =====================================================
# RESTAURATION D'UNE SAUVEGARDE
# =====================================================

def restaurer_sauvegarde(chemin_sauvegarde):
    """Restaurer une sauvegarde après vérification."""

    try:
        chemin_sauvegarde = Path(
            chemin_sauvegarde
        ).resolve()

        dossier_sauvegarde = BACKUP_DIR.resolve()
        chemin_base = DATABASE_PATH.resolve()

        # Vérifier que le fichier appartient au dossier autorisé
        try:
            chemin_sauvegarde.relative_to(
                dossier_sauvegarde
            )

        except ValueError:

            print(
                "Erreur : fichier situé hors du dossier des sauvegardes."
            )

            return False

        if not chemin_sauvegarde.is_file():

            print("Erreur : fichier de sauvegarde introuvable.")

            return False

        if chemin_sauvegarde == chemin_base:

            print(
                "Erreur : impossible de restaurer la base sur elle-même."
            )

            return False

        # Vérifier la sauvegarde avant toute modification
        if not verifier_sauvegarde(chemin_sauvegarde):

            print(
                "Erreur : sauvegarde endommagée "
                "ou structure non conforme."
            )

            return False

        # Créer une sauvegarde de sécurité
        sauvegarde_securite = sauvegarder_base()

        if sauvegarde_securite is None:

            print(
                "Restauration annulée : "
                "la sauvegarde de sécurité a échoué."
            )

            return False

        # Restaurer la base de données
        with closing(
            sqlite3.connect(chemin_sauvegarde)
        ) as source:

            with closing(
                sqlite3.connect(chemin_base)
            ) as destination:

                source.backup(destination)

                # Vérifier l'intégrité de la base restaurée
                verification = destination.execute(
                    "PRAGMA integrity_check"
                ).fetchone()

                if not verification or verification[0] != "ok":

                    raise sqlite3.DatabaseError(
                        "La base restaurée est invalide."
                    )

                # Vérifier les relations entre les tables
                erreurs_cles = destination.execute(
                    "PRAGMA foreign_key_check"
                ).fetchall()

                if erreurs_cles:

                    raise sqlite3.DatabaseError(
                        "La base restaurée contient "
                        "des erreurs de clés étrangères."
                    )

        print("Base de données restaurée avec succès.")

        print(
            f"Sauvegarde de sécurité conservée : "
            f"{sauvegarde_securite.name}"
        )

        return True

    except (sqlite3.Error, OSError, ValueError) as erreur:

        print(
            f"Erreur lors de la restauration : {erreur}"
        )

        return False
