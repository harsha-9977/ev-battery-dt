# publisher/publish_sim.py
import json, time, random
import paho.mqtt.client as mqtt
from datetime import datetime

client = mqtt.Client()
client.connect("localhost", 1883, 60)   # broker on localhost:1883

vehicle_id = "vehicle_001"

def gen_payload():
    payload = {
      "timestamp": datetime.utcnow().isoformat(),
      "vehicle_id": vehicle_id,
      "pack_voltage": round(300 + random.uniform(-2,2), 3),
      "current": round(random.uniform(-50, 50), 3),
      "temperature": round(25 + random.uniform(-5,5), 2),
      "soc": round(random.uniform(10,90), 2),
      "soh": round(95 + random.uniform(-5, 0), 2)
    }
    return payload

topic = f"battery/{vehicle_id}/telemetry"

print("Publishing to", topic)
while True:
    p = gen_payload()
    client.publish(topic, json.dumps(p))
    print("sent", p)
    time.sleep(1)
