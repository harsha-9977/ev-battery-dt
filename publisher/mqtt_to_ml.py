# publisher/mqtt_to_ml.py
import json, time
import requests
import paho.mqtt.client as mqtt

MQTT_HOST = "localhost"
MQTT_PORT = 1883
ML_API = "http://localhost:8000/predict"   # model API server

def on_connect(client, userdata, flags, rc):
    print("Connected to MQTT broker, rc:", rc)
    client.subscribe("battery/+/telemetry")
    print("Subscribed to battery/+/telemetry")

def on_message(client, userdata, msg):
    try:
        payload = json.loads(msg.payload.decode())
        # prepare model payload
        model_payload = {
            "pack_voltage": payload.get("pack_voltage"),
            "current": payload.get("current"),
            "temperature": payload.get("temperature"),
            "soc": payload.get("soc")
        }
        # call model API
        resp = requests.post(ML_API, json=model_payload, timeout=5)
        resp.raise_for_status()
        pred = resp.json().get("soh_pred")
        out_topic = msg.topic.replace("telemetry", "prediction")
        publish_payload = {
            "vehicle_id": payload.get("vehicle_id"),
            "timestamp": payload.get("timestamp"),
            "soh_pred": pred
        }
        # publish prediction
        client.publish(out_topic, json.dumps(publish_payload))
        print("Published prediction to", out_topic, publish_payload)
    except Exception as e:
        print("Error in on_message:", str(e))

def main():
    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect(MQTT_HOST, MQTT_PORT, 60)
    client.loop_forever()

if __name__ == "__main__":
    main()
