import json
import os
from datetime import datetime, timedelta
import paho.mqtt.client as mqtt
import requests
from kafka_messaging.kafka_client import send_to_kafka
from dotenv import load_dotenv

load_dotenv()


def on_message(client, userdata, message):
    payload = message.payload.decode("utf-8")
    print(f"Received MQTT message: {payload}")
    try:
        mqtt_data = json.loads(payload)
        sensor_type = mqtt_data.get("sensor_type")
        if sensor_type == "temperature":
            send_to_kafka(userdata['kafka_producer'], topic=os.getenv("KAFKA_TOPIC_FRIDGE_TEMPERATURE"), data=mqtt_data)
        elif sensor_type == "door":
            if mqtt_data.get("door_state") == "ON":
                return
            ingredient_upload_file = open(os.getenv("IMAGE_PATH"), "rb")
            response = requests.post(
                f"{os.getenv('API_BASE_URL')}/inventory/register",
                files={"ingredient_upload_file": ingredient_upload_file},
                data={
                    "added_date": datetime.utcnow(),
                    "expiration_date": datetime.utcnow() + timedelta(days=7)
                },
            )
            response.raise_for_status()
            ingredient_upload_file.close()
            print(f"API response: {response.status_code}, {response.text}")
    except Exception as e:
        print(f"Error processing MQTT message: {e}")


def start_mqtt_client(kafka_producer):
    client = mqtt.Client(userdata={"kafka_producer": kafka_producer})
    client.on_message = on_message
    client.connect(os.getenv("MQTT_BROKER_HOST"), int(os.getenv("MQTT_BROKER_PORT")))
    client.subscribe(os.getenv("MQTT_TOPIC_FRIDGE_TEMPERATURE"))
    client.subscribe(os.getenv("MQTT_TOPIC_FRIDGE_DOOR"))
    client.loop_forever()
