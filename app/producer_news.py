from kafka import KafkaProducer
import json
import time
import feedparser

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v, ensure_ascii=False).encode("utf-8")
)

RSS_FEEDS = [
    "https://news.google.com/rss?hl=ko&gl=KR&ceid=KR:ko",
]

def fetch_articles():
    articles = []
    for url in RSS_FEEDS:
        feed = feedparser.parse(url)
        source_title = feed.feed.get("title", "")
        for entry in feed.entries:
            articles.append({
                "title": entry.get("title", ""),
                "content": entry.get("description", ""),
                "url": entry.get("link", ""),
                "source": source_title,
                "published_at": str(entry.get("pubDate", "")),
            })
    return articles

def main():
    while True:
        articles = fetch_articles()
        for art in articles:
            producer.send("news.raw", art)
            print("sent:", art["title"])
            time.sleep(0.2)
        producer.flush()
        # 10분마다 한 번씩 가져오고 싶다 가정
        time.sleep(600)

if __name__ == "__main__":
    main()
