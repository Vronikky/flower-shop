import os
import psycopg2
from psycopg2.extras import RealDictCursor

DB_CONFIG = {
 "host": os.getenv("DB_HOST", "localhost"),
 "port": int(os.getenv("DB_PORT", 5432)),
 "dbname": os.getenv("DB_NAME", "flower_shop"),
 "user": os.getenv("DB_USER", "postgres"),
 "password": os.getenv("DB_PASSWORD", "postgres"),
}

#Возвращает новое подключение к БД.
def get_connection():
    return psycopg2.connect(**DB_CONFIG)

# ""SELECT → список словарей."""
def fetch_all(sql: str, params: tuple = ()):
    with get_connection() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(sql, params)
    return cur.fetchall()

# """INSERT/UPDATE/DELETE с коммитом."""
def execute(sql: str, params: tuple = ()):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, params)
            conn.commit()

# """Проверка, доступна ли БД (для fallback в демо-режиме)."""
def is_available() -> bool:
    try:
        with get_connection() as conn:
            return True
    except Exception:
        return False