from kafka import KafkaConsumer, KafkaProducer
from collections import Counter
import re

# Connect to Kafka input topic
consumer = KafkaConsumer(
    "word-input",
    bootstrap_servers=[
        "localhost:29092",
        "localhost:39092",
        "localhost:49092"
    ],
    auto_offset_reset="earliest",
    group_id="word-count-group",
    value_deserializer=lambda x: x.decode("utf-8")
)

# Connect to Kafka output topic
producer = KafkaProducer(
    bootstrap_servers=[
        "localhost:29092",
        "localhost:39092",
        "localhost:49092"
    ],
    value_serializer=lambda x: x.encode("utf-8")
)

# Store word frequencies
word_counts = Counter()

print("Word Count Application Started")
print("Waiting for messages...")

try:
    for message in consumer:

        # Read incoming message
        text = message.value.lower()

        # Split text into individual words
        words = re.findall(r"\b[\w']+\b", text)

        # Count each word
        for word in words:
            word_counts[word] += 1

            # Prepare output
            result = f"{word}: {word_counts[word]}"

            # Send result to Kafka
            producer.send("word-counts", result)

            print(result)

        producer.flush()

except KeyboardInterrupt:
    print("Stopping Word Count Application")

finally:
    consumer.close()
    producer.close()