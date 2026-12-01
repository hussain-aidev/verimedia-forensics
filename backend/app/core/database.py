"""
Relational Database Architecture & Connection Management
SQLite3 with WAL mode + thread-local connections to eliminate all locking errors.
"""

import sqlite3
import threading
import os
from pathlib import Path
from typing import Any
from .config import settings

DB_FILE = Path(settings.DATABASE_URL.replace("sqlite:///", ""))

# Thread-local storage for per-thread connections
_local = threading.local()


def get_db_connection() -> sqlite3.Connection:
    """
    Returns a thread-local SQLite connection.
    One connection per thread — eliminates 'database is locked' errors.
    WAL mode allows multiple readers + one writer simultaneously.
    """
    if not hasattr(_local, "conn") or _local.conn is None:
        DB_FILE.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(str(DB_FILE), check_same_thread=False, timeout=60.0)
        conn.row_factory = sqlite3.Row
        # WAL mode: best for concurrent web server access
        conn.execute("PRAGMA journal_mode=WAL;")
        # Give writers 60 seconds before failing
        conn.execute("PRAGMA busy_timeout=60000;")
        # Faster writes
        conn.execute("PRAGMA synchronous=NORMAL;")
        # Keep connections alive (reduce open/close overhead)
        conn.execute("PRAGMA cache_size=-32000;")
        _local.conn = conn
    return _local.conn


def close_db_connection():
    """Closes the thread-local connection if open."""
    if hasattr(_local, "conn") and _local.conn:
        try:
            _local.conn.close()
        except Exception:
            pass
        _local.conn = None


def get_fresh_connection() -> sqlite3.Connection:
    """
    Returns a NEW standalone connection (not thread-local).
    Use this for one-off admin tasks like init_db().
    Always close() it after use.
    """
    DB_FILE.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(DB_FILE), timeout=60.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA busy_timeout=60000;")
    conn.execute("PRAGMA synchronous=NORMAL;")
    return conn


# Track whether init has run to avoid double-init on --reload
_db_initialized = False


def init_db():
    """
    Initializes database schema with proper relational tables, indexes, and constraints.
    Inserts default investigator user for guest evaluation.
    Safe to call multiple times — uses CREATE IF NOT EXISTS and INSERT OR IGNORE.
    """
    global _db_initialized
    if _db_initialized:
        return
    _db_initialized = True

    conn = get_fresh_connection()
    cursor = conn.cursor()

    try:
        # 1. Users Table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            hashed_password TEXT NOT NULL,
            full_name TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'user',
            is_active INTEGER NOT NULL DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """)

        # 2. Uploaded Media Table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS media (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            filename TEXT NOT NULL,
            stored_path TEXT NOT NULL,
            media_type TEXT NOT NULL,
            file_size_kb REAL NOT NULL,
            sha256_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """)

        # 3. Forensic Analysis Jobs & Results Table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS analysis_jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            job_uuid TEXT UNIQUE NOT NULL,
            media_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            status TEXT NOT NULL DEFAULT 'completed',
            final_classification TEXT NOT NULL,
            synthetic_probability REAL NOT NULL,
            confidence_score REAL NOT NULL,
            risk_tier TEXT NOT NULL,
            stream_results_json TEXT NOT NULL,
            evidence_summary TEXT NOT NULL,
            report_pdf_path TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """)

        # 4. Audit & Security Logs Table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS audit_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            action TEXT NOT NULL,
            ip_address TEXT,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """)

        # Create Indexes
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_media_user ON media(user_id);")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_jobs_uuid ON analysis_jobs(job_uuid);")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_jobs_user ON analysis_jobs(user_id);")

        # Insert default investigator user (id=1) for seamless local exploration
        cursor.execute("""
        INSERT OR IGNORE INTO users (id, email, hashed_password, full_name, role)
        VALUES (1, 'investigator@verimedia.local', 'pbkdf2_sha256$default_investigator_hash', 'Lead Forensic Investigator', 'admin');
        """)

        conn.commit()
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()
