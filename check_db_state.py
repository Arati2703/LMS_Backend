import psycopg2
import psycopg2.extras
import os
from dotenv import load_dotenv
from pathlib import Path

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / ".env")

conn = psycopg2.connect(
    host=os.getenv("POSTGRES_HOST"),
    port=os.getenv("POSTGRES_PORT"),
    dbname=os.getenv("POSTGRES_DB"),
    user=os.getenv("POSTGRES_USER"),
    password=os.getenv("POSTGRES_PASSWORD")
)

cur = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)

def check_table(table_name):
    print(f"\n--- Table: {table_name} ---")
    try:
        cur.execute(f"SELECT COUNT(*) FROM {table_name}")
        count = cur.fetchone()['count']
        print(f"Total Rows: {count}")
        
        cur.execute(f"SELECT * FROM {table_name} LIMIT 5")
        rows = cur.fetchall()
        for row in rows:
            print(row)
    except Exception as e:
        print(f"Error checking {table_name}: {e}")
        conn.rollback()

check_table("lms_session_progress")
check_table("lms_quiz_attempts")
check_table("lms_quizzes")
check_table("lms_sessions")

cur.close()
conn.close()
