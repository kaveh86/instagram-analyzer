import sqlite3

from instagram_analyzer.analysis.data import load_posts
from instagram_analyzer.storage.database import create_tables, save_insights, save_posts

FAKE_POSTS = [
    {
        "id": "1", "caption": "first", "media_type": "VIDEO",
        "media_product_type": "REELS", "timestamp": "2026-01-06T15:00:00+0000",
        "like_count": 10, "comments_count": 1, "permalink": "https://example.com/1",
    },
    {
        "id": "2", "caption": "second", "media_type": "IMAGE",
        "media_product_type": "FEED", "timestamp": "2026-01-09T15:00:00+0000",
        "like_count": 5, "comments_count": 0, "permalink": "https://example.com/2",
    },
]


def make_db(tmp_path):
    db_path = tmp_path / "test.db"
    conn = sqlite3.connect(db_path)
    create_tables(conn)
    save_posts(conn, FAKE_POSTS)
    save_insights(conn, "1", {
        "reach": 200, "views": 300, "saved": 4, "shares": 10,
        "total_interactions": 25, "reels_skip_rate": 30.5,
    })
    conn.commit()
    conn.close()
    return db_path


def test_load_posts_keeps_post_without_insights(tmp_path):
    posts = load_posts(make_db(tmp_path))
    assert len(posts) == 2
    feed = next(p for p in posts if p["id"] == "2")
    assert feed["reach"] is None


def test_new_metric_is_saved_under_short_name(tmp_path):
    posts = load_posts(make_db(tmp_path))
    reel = next(p for p in posts if p["id"] == "1")
    assert reel["skip_rate"] == 30.5
    assert reel["reach"] == 200


def test_saving_posts_twice_makes_no_copies(tmp_path):
    db_path = make_db(tmp_path)
    conn = sqlite3.connect(db_path)
    save_posts(conn, FAKE_POSTS)
    count = conn.execute("SELECT COUNT(*) FROM posts").fetchone()[0]
    conn.close()
    assert count == 2


def test_create_tables_adds_new_columns_to_old_table(tmp_path):
    conn = sqlite3.connect(tmp_path / "old.db")
    conn.execute("""
        CREATE TABLE post_insights (
            post_id TEXT PRIMARY KEY, reach INTEGER, views INTEGER,
            saved INTEGER, shares INTEGER, total_interactions INTEGER,
            collected_at TEXT
        )
    """)
    create_tables(conn)
    columns = {row[1] for row in conn.execute("PRAGMA table_info(post_insights)")}
    conn.close()
    assert "skip_rate" in columns
    assert "avg_watch_time_ms" in columns