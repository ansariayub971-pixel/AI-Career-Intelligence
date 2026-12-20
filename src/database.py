import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATABASE_NAME = ROOT / "career_history.db"



# ==========================================
# DATABASE CONNECTION
# ==========================================

def get_connection():

    connection = sqlite3.connect(
        DATABASE_NAME
    )

    connection.row_factory = sqlite3.Row

    return connection


# ==========================================
# CREATE TABLE
# ==========================================

def initialize_database():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS career_history (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            filename TEXT,

            job_description TEXT,

            skill_match REAL,

            semantic_match REAL,

            final_match REAL,

            readiness_score REAL,

            readiness_level TEXT,

            matched_skills TEXT,

            missing_skills TEXT,

            career_recommendations TEXT,

            created_at TIMESTAMP
                DEFAULT CURRENT_TIMESTAMP

        )
    """)

    connection.commit()

    connection.close()


# ==========================================
# SAVE ANALYSIS
# ==========================================

def save_analysis(
    filename,
    job_description,
    skill_match,
    semantic_match,
    final_match,
    readiness_score,
    readiness_level,
    matched_skills,
    missing_skills,
    career_recommendations
):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO career_history (

            filename,
            job_description,
            skill_match,
            semantic_match,
            final_match,
            readiness_score,
            readiness_level,
            matched_skills,
            missing_skills,
            career_recommendations

        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (

        filename,
        job_description,
        skill_match,
        semantic_match,
        final_match,
        readiness_score,
        readiness_level,
        matched_skills,
        missing_skills,
        career_recommendations

    ))

    connection.commit()

    analysis_id = cursor.lastrowid

    connection.close()

    return analysis_id