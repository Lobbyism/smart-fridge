from kafka_messaging.kafka_client import init_kafka_producer
from mqtt_messaging.mqtt_client import start_mqtt_client
from dotenv import load_dotenv

load_dotenv()


def main():
    kafka_producer = init_kafka_producer()
    start_mqtt_client(kafka_producer)


if __name__ == "__main__":
    main()
