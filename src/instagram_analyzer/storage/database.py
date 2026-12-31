import sqlite3
from datetime import datetime, timezone
from pathlib import Path

DB_PATH = Path("data") / "instagram.db"
NEW_INSIGHT_COLUMNS = {
    "avg_watch_time_ms": "INTEGER",
    "total_watch_time_ms": "INTEGER",
    "skip_rate": "REAL",
    "reposts": "INTEGER",
}

def connect():
    DB_PATH.parent.mkdir(exist_ok=True)
    return sqlite3.connect(DB_PATH)


def create_tables(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS posts (
            id TEXT PRIMARY KEY,
            caption TEXT,
            media_type TEXT,
            media_product_type TEXT,
            timestamp TEXT,
            like_count INTEGER,
            comments_count INTEGER,
            permalink TEXT,
            collected_at TEXT
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS post_insights (
            post_id TEXT PRIMARY KEY REFERENCES posts(id),
            reach INTEGER,
            views INTEGER,
            saved INTEGER,
            shares INTEGER,
            total_interactions INTEGER,
            collected_at TEXT
        )
    """)
    existing = {row[1] for row in conn.execute("PRAGMA table_info(post_insights)")}
    for name, col_type in NEW_INSIGHT_COLUMNS.items():
        if name not in existing:
            conn.execute(f"ALTER TABLE post_insights ADD COLUMN {name} {col_type}")
    conn.commit()


def save_posts(conn, posts):
    now = datetime.now(timezone.utc).isoformat()
    rows = []
    for post in posts:
        rows.append((
            post["id"],
            post.get("caption"),
            post.get("media_type"),
            post.get("media_product_type"),
            post.get("timestamp"),
            post.get("like_count"),
            post.get("comments_count"),
            post.get("permalink"),
            now,
        ))

    conn.executemany("""
        INSERT INTO posts (id, caption, media_type, media_product_type,
                           timestamp, like_count, comments_count, permalink, collected_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(id) DO UPDATE SET
            caption = excluded.caption,
            like_count = excluded.like_count,
            comments_count = excluded.comments_count,
            collected_at = excluded.collected_at
    """, rows)
    conn.commit()


def save_insights(conn, post_id, insights):
    now = datetime.now(timezone.utc).isoformat()
    conn.execute("""
        INSERT INTO post_insights (post_id, reach, views, saved, shares,
                                   total_interactions, avg_watch_time_ms,
                                   total_watch_time_ms, skip_rate, reposts,
                                   collected_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(post_id) DO UPDATE SET
            reach = excluded.reach,
            views = excluded.views,
            saved = excluded.saved,
            shares = excluded.shares,
            total_interactions = excluded.total_interactions,
            avg_watch_time_ms = excluded.avg_watch_time_ms,
            total_watch_time_ms = excluded.total_watch_time_ms,
            skip_rate = excluded.skip_rate,
            reposts = excluded.reposts,
            collected_at = excluded.collected_at
    """, (
        post_id,
        insights.get("reach"),
        insights.get("views"),
        insights.get("saved"),
        insights.get("shares"),
        insights.get("total_interactions"),
        insights.get("ig_reels_avg_watch_time"),
        insights.get("ig_reels_video_view_total_time"),
        insights.get("reels_skip_rate"),
        insights.get("reposts"),
        now,
    ))