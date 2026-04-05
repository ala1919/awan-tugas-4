import paho.mqtt.client as mqtt
import time
import random
import json

broker = "localhost"
port = 1883
topic = "sensor/data"

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect(broker, port)

while True:
    data = {
        "suhu": random.randint(20, 30),
        "kelembaban": random.randint(60, 90)
    }

    message = json.dumps(data)
    client.publish(topic, message)

    print("Data dikirim:", message)

    time.sleep(60)