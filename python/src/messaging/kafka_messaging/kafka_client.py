import json
import os
from dotenv import load_dotenv
from kafka.producer import KafkaProducer

load_dotenv()


def init_kafka_producer():
    try:
        producer = KafkaProducer(
            bootstrap_servers=[os.getenv('KAFKA_BOOTSTRAP_SERVERS')],
            value_serializer=lambda v: json.dumps(v).encode('utf-8')
        )
        print("Kafka producer initialized.")
        return producer
    except Exception as e:
        print(f"Error initializing Kafka producer: {e}")
        return None


def send_to_kafka(producer, topic, data):
    if producer:
        try:
            producer.send(topic, value=data)
            producer.flush()
            print(f"Data sent to Kafka topic {topic}: {data}")
        except Exception as e:
            print(f"Error sending data to Kafka: {e}")
