import network
import time
from machine import Pin
import dht
from umqtt.simple import MQTTClient
import ujson

from ceres_config import CeresConfig
from ceres_network import CeresNetwork

# Initialisation capteur et LED
sensor = dht.DHT11(Pin(15))
led = Pin("LED", Pin.OUT)

# --- PROGRAMME PRINCIPAL ---

# Chargement de la configuration
config = CeresConfig()

# Broker MQTT
broker = CeresNetwork(config.wifi_ssid, config.wifi_password, config.mqtt_url, config.mqtt_client_id)

while True:
    try:
        sensor.measure()
        t = sensor.temperature()
        h = sensor.humidity()
        
        # Envoi des données
        payload = {
            "temperature": t,
            "humidity": h,
            "sensor_id": "DHT11_001",
            "thing_hostname": "ceres-weather-potager"
        }

        payload_json = ujson.dumps(payload)
        
        broker.publish("pollen/sensors", payload_json)
        
    except Exception as e:
        print("Erreur:", e)
        # Tenter de se reconnecter si le lien est perdu
        
    time.sleep(10) # Pause de 10 secondes