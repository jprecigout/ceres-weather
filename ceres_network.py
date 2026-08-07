import network, socket, re
from umqtt.simple import MQTTClient


class CeresNetwork:

    def __init__(self, ssid, password, mqtt_url, mqtt_client_id):
        self.ssid = ssid
        self.password = password
        self.mqtt_url = mqtt_url
        self.mqtt_client_id = mqtt_client_id
        self.mqtt_client = None
        self._connect()

    
    def _connect_wifi(self):
        """ Connexion au réseau Wifi """
        wlan = network.WLAN(network.STA_IF)
        wlan.active(True)
        if not wlan.isconnected():
            print('Connecting to network...')
            wlan.connect(self.ssid, self.password)
            while not wlan.isconnected():
                pass
        print('Network config:', wlan.ifconfig())
    
    def _connect_mqtt(self):
        """ Récupération de l'adresse IP du broker MQTT si necessaire """
        mqtt_ip = self.mqtt_url
        is_ip = bool(re.match(r'^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$', self.mqtt_url))
        if not is_ip :
            mqtt_ip = socket.getaddrinfo(self.mqtt_url, 1883)[0][-1][0]

        client = MQTTClient(self.mqtt_client_id, mqtt_ip)
        try:
            client.connect()
            print("Connected to MQTT broker at:", self.mqtt_url, "(", mqtt_ip, ")")
            self.mqtt_client = client
        except Exception as e:
            print("Failed to connect to MQTT broker:", e)
            return None
        
    def _connect(self):
        """ Connexion au réseau Wifi et au broker MQTT """
        self._connect_wifi()
        self._connect_mqtt()

    def _ensure_connected(self):
        """Reconnecte WiFi et MQTT si nécessaire."""
        wlan = network.WLAN(network.STA_IF)
        if not wlan.isconnected():
            print("WiFi perdu, reconnexion...")
            self._connect_wifi()
            self._connect_mqtt()
        if self.mqtt_client is None:
            self._connect_mqtt()

    def publish(self, topic, payload):
        """ Publie un message sur le broker MQTT """
        self._ensure_connected()
        if self.mqtt_client:
            try:
                self.mqtt_client.publish(topic, payload)
                print(f"Published to {topic}: {payload}")
            except Exception as e:
                print("Failed to publish MQTT message:", e)
        else:
            print("MQTT client not connected, cannot publish message.")
    