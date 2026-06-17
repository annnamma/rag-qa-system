import sqlite3
from datetime import datetime

DB_NAME = "logs.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS query_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            query TEXT,
            answer TEXT,
            latency REAL,
            answer_found INTEGER,
            timestamp TEXT
        )
    """)

    conn.commit()
    conn.close()


def log_query(query, answer, latency):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    answer_found = 0 if (
    "not found" in answer.lower()
    or "unable to answer" in answer.lower()
    or "does not contain information" in answer.lower()
)      else 1
    cursor.execute("""
        INSERT INTO query_logs
        (query, answer, latency, answer_found, timestamp)
        VALUES (?, ?, ?, ?, ?)
    """, (
        query,
        answer,
        latency,
        answer_found,
        datetime.now().isoformat()
    ))

    conn.commit()
    conn.close()

def get_analytics():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Total queries
    cursor.execute("SELECT COUNT(*) FROM query_logs")
    total_queries = cursor.fetchone()[0]

    # Average latency
    cursor.execute("SELECT AVG(latency) FROM query_logs")
    avg_latency = cursor.fetchone()[0] or 0

    # Success count
    cursor.execute("SELECT COUNT(*) FROM query_logs WHERE answer_found = 1")
    success_count = cursor.fetchone()[0]

    failed_queries = total_queries - success_count

    success_rate = (
        (success_count / total_queries) * 100
        if total_queries > 0 else 0
    )

    conn.close()

    return {
        "total_queries": total_queries,
        "avg_latency": round(avg_latency, 2),
        "success_rate": round(success_rate, 2),
        "failed_queries": failed_queries
    }
