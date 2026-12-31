import sqlite3

DB_PATH = "data/instagram.db"


def load_posts(db_path=DB_PATH):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    rows = conn.execute("""
        SELECT p.*, i.reach, i.views, i.saved, i.shares, i.total_interactions, i.avg_watch_time_ms, i.total_watch_time_ms, i.skip_rate, i.reposts
        FROM posts p
        LEFT JOIN post_insights i ON i.post_id = p.id
    """).fetchall()
    conn.close()
    return [dict(row) for row in rows]


if __name__ == "__main__":
    posts = load_posts()
    print(f"Loaded {len(posts)} posts")
    print("Columns:", list(posts[0].keys()))
    print(posts[0])