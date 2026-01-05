from kafka import KafkaConsumer
import json
import re

consumer = KafkaConsumer(
    "news.summary",
    bootstrap_servers="localhost:9092",
    value_deserializer=lambda v: json.loads(v.decode("utf-8")),
    auto_offset_reset="latest",
    enable_auto_commit=True,
)

for msg in consumer:
    item = msg.value

    # 문장 끝에서 줄바꿈 (., ?, ! 기준)
    raw_summary = item["summary"]
    pretty_summary = re.sub(r'([.!?])\s*', r'\1\n', raw_summary).strip()

    print("===== 요약 뉴스 =====")
    print("제목:", item["title"])
    print("요약:")
    print(pretty_summary)
    print("링크:", item["url"])
    print()