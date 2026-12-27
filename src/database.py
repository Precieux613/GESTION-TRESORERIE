
import sqlite3
from pathlib import Path


# Chemin de la base de données à la racine du projet
BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BASE_DIR / "gestion_tresorerie.db"


def get_connection():
    """Créer et retourner une connexion à la base de données."""

    connection = sqlite3.connect(DATABASE_PATH)
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def initialize_database():
    """Créer les tables de la base de données."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        # Table des utilisateurs
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS utilisateurs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                nom_utilisateur TEXT NOT NULL UNIQUE,
                mot_de_passe_hash TEXT NOT NULL,
                role TEXT NOT NULL DEFAULT 'Utilisateur',
                actif INTEGER NOT NULL DEFAULT 1
                    CHECK (actif IN (0, 1)),
                date_creation TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Table des comptes financiers
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS comptes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL UNIQUE,
                type TEXT NOT NULL,
                solde_initial INTEGER NOT NULL DEFAULT 0
                    CHECK (solde_initial >= 0),
                date_creation TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                actif INTEGER NOT NULL DEFAULT 1
                    CHECK (actif IN (0, 1))
            )
        """)

        # Table des catégories
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                type TEXT NOT NULL
                    CHECK (type IN ('Recette', 'Depense')),
                actif INTEGER NOT NULL DEFAULT 1
                    CHECK (actif IN (0, 1)),
                UNIQUE (nom, type)
            )
        """)

        # Table des recettes
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS recettes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                compte_id INTEGER NOT NULL,
                categorie_id INTEGER NOT NULL,
                utilisateur_id INTEGER,
                montant INTEGER NOT NULL CHECK (montant > 0),
                date_operation TEXT NOT NULL,
                description TEXT,

                FOREIGN KEY (compte_id)
                    REFERENCES comptes(id) ON DELETE RESTRICT,

                FOREIGN KEY (categorie_id)
                    REFERENCES categories(id) ON DELETE RESTRICT,

                FOREIGN KEY (utilisateur_id)
                    REFERENCES utilisateurs(id) ON DELETE RESTRICT
            )
        """)

        # Table des dépenses
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS depenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                compte_id INTEGER NOT NULL,
                categorie_id INTEGER NOT NULL,
                utilisateur_id INTEGER,
                montant INTEGER NOT NULL CHECK (montant > 0),
                date_operation TEXT NOT NULL,
                description TEXT,

                FOREIGN KEY (compte_id)
                    REFERENCES comptes(id) ON DELETE RESTRICT,

                FOREIGN KEY (categorie_id)
                    REFERENCES categories(id) ON DELETE RESTRICT,

                FOREIGN KEY (utilisateur_id)
                    REFERENCES utilisateurs(id) ON DELETE RESTRICT
            )
        """)

        # Table des virements
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS virements (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                compte_source_id INTEGER NOT NULL,
                compte_destination_id INTEGER NOT NULL,
                utilisateur_id INTEGER,
                montant INTEGER NOT NULL CHECK (montant > 0),
                date_operation TEXT NOT NULL,
                description TEXT,

                CHECK (compte_source_id != compte_destination_id),

                FOREIGN KEY (compte_source_id)
                    REFERENCES comptes(id) ON DELETE RESTRICT,

                FOREIGN KEY (compte_destination_id)
                    REFERENCES comptes(id) ON DELETE RESTRICT,

                FOREIGN KEY (utilisateur_id)
                    REFERENCES utilisateurs(id) ON DELETE RESTRICT
            )
        """)

        # Table du journal des activités
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS journal_activites (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                utilisateur_id INTEGER,
                action TEXT NOT NULL,
                details TEXT,
                date_action TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY (utilisateur_id)
                    REFERENCES utilisateurs(id) ON DELETE RESTRICT
            )
        """)

        # Index pour accélérer les recherches par date
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_recettes_date
            ON recettes(date_operation)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_depenses_date
            ON depenses(date_operation)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_virements_date
            ON virements(date_operation)
        """)

        # Enregistrer les modifications
        connection.commit()

    except sqlite3.Error:
        connection.rollback()
        raise

    finally:
        connection.close()


if __name__ == "__main__":
    initialize_database()
    print("Base de données initialisée avec succès.")
