from kafka import KafkaProducer
import json
import time


def main():
    producer = KafkaProducer(
        bootstrap_servers="localhost:9092",
        value_serializer=lambda v: json.dumps(v, ensure_ascii=False).encode("utf-8")
    )

    try:
        for i in range(5):
            msg = {
                "title": f"테스트 기사 {i}",
                "content": f"이것은 Kafka 테스트용 콘텐츠 {i} 입니다.",
                "url": f"https://example.com/article/{i}"
            }

            # 브로커/토픽 문제가 있으면 여기서 예외가 납니다.
            future = producer.send("news.raw", msg)
            future.get(timeout=10)

            print("sent:", msg)
            time.sleep(1)
    finally:
        producer.flush()
        producer.close()


if __name__ == "__main__":
    main()
