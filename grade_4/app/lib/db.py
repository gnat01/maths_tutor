from __future__ import annotations

import sqlite3
import secrets
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DB_PATH = ROOT / 'data' / 'app.db'


def get_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with get_conn() as conn:
        conn.executescript(
            '''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                passcode TEXT NOT NULL,
                role TEXT NOT NULL,
                display_name TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS progress (
                user_id INTEGER NOT NULL,
                problem_id TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'not_started',
                hints_used INTEGER NOT NULL DEFAULT 0,
                points_earned INTEGER NOT NULL DEFAULT 0,
                last_answer TEXT,
                reasoning_score REAL,
                updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
                PRIMARY KEY (user_id, problem_id),
                FOREIGN KEY (user_id) REFERENCES users(id)
            );

            CREATE TABLE IF NOT EXISTS user_sessions (
                token TEXT PRIMARY KEY,
                user_id INTEGER NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            );
            '''
        )
        users = [
            ('dad', '4242', 'parent', 'Dad'),
            ('s', '1111', 'student', 'S'),
            ('test', '9999', 'test', 'Test User'),
        ]
        for username, passcode, role, display_name in users:
            conn.execute(
                'INSERT OR IGNORE INTO users (username, passcode, role, display_name) VALUES (?, ?, ?, ?)',
                (username, passcode, role, display_name),
            )


def authenticate(username: str, passcode: str):
    with get_conn() as conn:
        row = conn.execute(
            'SELECT * FROM users WHERE username = ? AND passcode = ?',
            (username.strip(), passcode.strip()),
        ).fetchone()
    return row


def create_session(user_id: int) -> str:
    token = secrets.token_urlsafe(24)
    with get_conn() as conn:
        conn.execute(
            'INSERT INTO user_sessions (token, user_id) VALUES (?, ?)',
            (token, user_id),
        )
    return token


def user_from_session(token: str):
    with get_conn() as conn:
        row = conn.execute(
            '''
            SELECT u.*
            FROM user_sessions s
            JOIN users u ON u.id = s.user_id
            WHERE s.token = ?
            ''',
            (token,),
        ).fetchone()
    return row


def delete_session(token: str) -> None:
    with get_conn() as conn:
        conn.execute('DELETE FROM user_sessions WHERE token = ?', (token,))


def user_stats(user_id: int) -> dict[str, int]:
    with get_conn() as conn:
        row = conn.execute(
            '''
            SELECT
                COUNT(*) AS attempted,
                COALESCE(SUM(points_earned), 0) AS total_points,
                COALESCE(SUM(CASE WHEN status = 'solved_cleanly' THEN 1 ELSE 0 END), 0) AS clean_solves,
                COALESCE(SUM(CASE WHEN status = 'solved_with_hints' THEN 1 ELSE 0 END), 0) AS hinted_solves,
                COALESCE(SUM(CASE WHEN status = 'submitted_for_review' THEN 1 ELSE 0 END), 0) AS awaiting_review,
                COALESCE(SUM(CASE WHEN status = 'needs_revision' THEN 1 ELSE 0 END), 0) AS needs_revision
            FROM progress
            WHERE user_id = ?
            ''',
            (user_id,),
        ).fetchone()
    return dict(row)


def leaderboard(limit: int = 10):
    with get_conn() as conn:
        rows = conn.execute(
            '''
            SELECT u.display_name, u.role, COALESCE(SUM(p.points_earned), 0) AS total_points
            FROM users u
            LEFT JOIN progress p ON p.user_id = u.id
            GROUP BY u.id
            ORDER BY total_points DESC, u.display_name ASC
            LIMIT ?
            ''',
            (limit,),
        ).fetchall()
    return rows


def get_progress(user_id: int, problem_id: str):
    with get_conn() as conn:
        row = conn.execute(
            'SELECT * FROM progress WHERE user_id = ? AND problem_id = ?',
            (user_id, problem_id),
        ).fetchone()
    return row


def save_progress(
    user_id: int,
    problem_id: str,
    status: str,
    hints_used: int,
    points_earned: int,
    last_answer: str | None = None,
    reasoning_score: float | None = None,
) -> None:
    with get_conn() as conn:
        conn.execute(
            '''
            INSERT INTO progress (user_id, problem_id, status, hints_used, points_earned, last_answer, reasoning_score)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(user_id, problem_id) DO UPDATE SET
                status = excluded.status,
                hints_used = excluded.hints_used,
                points_earned = excluded.points_earned,
                last_answer = excluded.last_answer,
                reasoning_score = excluded.reasoning_score,
                updated_at = CURRENT_TIMESTAMP
            ''',
            (user_id, problem_id, status, hints_used, points_earned, last_answer, reasoning_score),
        )


def topic_progress_counts(user_id: int) -> dict[str, int]:
    with get_conn() as conn:
        row = conn.execute(
            '''
            SELECT
                COALESCE(SUM(CASE WHEN status IN ('solved_cleanly', 'solved_with_hints', 'submitted_for_review') THEN 1 ELSE 0 END), 0) AS solved_like,
                COALESCE(SUM(CASE WHEN status = 'solved_cleanly' THEN 1 ELSE 0 END), 0) AS clean
            FROM progress
            WHERE user_id = ?
            ''',
            (user_id,),
        ).fetchone()
    return dict(row)


def progress_map(user_id: int) -> dict[str, sqlite3.Row]:
    with get_conn() as conn:
        rows = conn.execute(
            'SELECT * FROM progress WHERE user_id = ?',
            (user_id,),
        ).fetchall()
    return {row['problem_id']: row for row in rows}


def submitted_for_review():
    with get_conn() as conn:
        rows = conn.execute(
            '''
            SELECT p.*, u.display_name, u.username
            FROM progress p
            JOIN users u ON u.id = p.user_id
            WHERE p.status = 'submitted_for_review'
            ORDER BY p.updated_at DESC
            '''
        ).fetchall()
    return rows
