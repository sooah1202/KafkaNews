from kafka import KafkaProducer, KafkaConsumer
import json

consumer = KafkaConsumer(
    "news.raw",
    bootstrap_servers="localhost:9092",
    group_id="news-summary-worker",
    value_deserializer=lambda v: json.loads(v.decode("utf-8")),
    auto_offset_reset="earliest",  # 필요하면 "latest"로
    enable_auto_commit=True,
)

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v, ensure_ascii=False).encode("utf-8")
)

def fake_summarize(title, content):
    text = (content or "")[:50]
    return f"[요약] {text}..."

if __name__ == "__main__":
    print("start consuming...")
    try:
        for msg in consumer:
            article = msg.value
            title = article.get("title", "")
            content = article.get("content", "")

            summary = fake_summarize(title, content)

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
