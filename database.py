
import sqlite3
import pandas as pd

DATABASE_NAME = "openresearch.db"


def get_connection():
    return sqlite3.connect(DATABASE_NAME)


def create_table():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS research_sources (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            authors TEXT NOT NULL,
            year INTEGER,
            publication TEXT,
            doi TEXT,
            aim TEXT,
            methodology TEXT,
            findings TEXT,
            themes TEXT,
            limitations TEXT
        )
    """)

    connection.commit()
    connection.close()


def save_source(source):
    connection = get_connection()

    connection.execute("""
        INSERT INTO research_sources (
            title, authors, year, publication, doi,
            aim, methodology, findings, themes, limitations
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        source["Title"],
        source["Authors"],
        source["Year"],
        source["Publication"],
        source["DOI / URL"],
        source["Research Aim"],
        source["Methodology"],
        source["Key Findings"],
        source["Key Themes"],
        source["Limitations"]
    ))

    connection.commit()
    connection.close()


def get_sources():
    connection = get_connection()

    df = pd.read_sql_query(
        "SELECT * FROM research_sources ORDER BY id DESC",
        connection
    )

    connection.close()

    return df

