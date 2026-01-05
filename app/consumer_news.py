from kafka import KafkaProducer, KafkaConsumer
import json
import time
import news_summarizer

consumer = KafkaConsumer(
    "news.raw",
    bootstrap_servers="localhost:9092",
    group_id="news-summary-worker",
    value_deserializer=lambda v: json.loads(v.decode("utf-8")),
    auto_offset_reset="earliest",
    enable_auto_commit=True,
)

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v, ensure_ascii=False).encode("utf-8")
)

if __name__ == "__main__":
    print("start consuming...")
    try:
        for msg in consumer:
            article = msg.value
            title = article.get("title", "")
            content = article.get("content", "")
            url = article.get("url", "")

            summary = news_summarizer.summarize_article(title, content, url)

            time.sleep(30)

            out = {
                "title": title,
                "summary": summary,
                "url": article.get("url", "")
            }

            producer.send("news.summary", out)
            print("summary sent:", out)
    finally:
        producer.flush()
        producer.close()
        consumer.close()
