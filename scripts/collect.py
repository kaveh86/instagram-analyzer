from instagram_analyzer.collector.insights import get_post_insights
from instagram_analyzer.collector.media import get_all_media
from instagram_analyzer.storage.database import (
    connect,
    create_tables,
    save_insights,
    save_posts,
)

posts = get_all_media()

conn = connect()
create_tables(conn)
save_posts(conn, posts)

print(f"Getting insights for {len(posts)} posts...")
with_insights = 0
for post in posts:
    insights = get_post_insights(post["id"])
    if insights is not None:
        save_insights(conn, post["id"], insights)
        with_insights += 1
conn.commit()

print(f"Saved {len(posts)} posts, {with_insights} with insights.")

print("Top 3 posts by reach:")
rows = conn.execute("""
    SELECT p.timestamp, p.media_product_type, i.reach, i.shares, i.saved
    FROM posts p
    JOIN post_insights i ON i.post_id = p.id
    ORDER BY i.reach DESC
    LIMIT 3
""").fetchall()
for row in rows:
    print(row)

conn.close()