from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers="localhost:9092"
)

messages = [
    "This is Aryan Suryavanshi",
    "Studying in SPPU"
]

for message in messages:
    producer.send(
        "college-topic",
        message.encode("utf-8")
    )
    print("Sent:", message)

producer.flush()

print("All messages sent successfully!")

producer.close()