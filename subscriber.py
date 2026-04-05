import paho.mqtt.client as mqtt

broker = "localhost"
port = 1883
topic = "sensor/data"

def on_message(client, userdata, msg):
    print("Data diterima:", msg.payload.decode())

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect(broker, port)

client.subscribe(topic)
client.on_message = on_message

print("Menunggu data...")
client.loop_forever()