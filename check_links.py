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

print("\n--- Quizzes with Sessions ---")
cur.execute("SELECT id, title, session_id FROM lms_quizzes")
quizzes = cur.fetchall()
for q in quizzes:
    print(q)

print("\n--- Sessions with Quizzes ---")
cur.execute("SELECT id, name, quiz_id FROM lms_sessions WHERE quiz_id IS NOT NULL")
sessions = cur.fetchall()
for s in sessions:
    print(s)

print("\n--- Recent Progress ---")
cur.execute("SELECT * FROM lms_session_progress ORDER BY created_at DESC LIMIT 5")
progress = cur.fetchall()
for p in progress:
    print(p)

cur.close()
conn.close()
