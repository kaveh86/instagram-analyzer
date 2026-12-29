from instagram_analyzer.collector.media import get_all_media
from instagram_analyzer.storage.database import connect, create_tables, save_posts

posts = get_all_media()

conn = connect()
create_tables(conn)
save_posts(conn, posts)

count = conn.execute("SELECT COUNT(*) FROM posts").fetchone()[0]
conn.close()

print(f"Saved {len(posts)} posts. The database now has {count} posts.")