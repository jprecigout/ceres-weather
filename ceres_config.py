import utime
import ujson

class CeresConfig:

    def __init__(self, filename="secrets.json"):
        self._filename = filename
        self._data = None
        self.wifi_ssid = None
        self.wifi_password = None
        self.mqtt_url = None
        self.mqtt_client_id = None 
        self.mqtt_login = None
        self.mqtt_password = None
        self._load()


    def _load(self):
        """ Charge les paramètres de configuration depuis le fichier JSON """
        try:
            with open(self._filename, "r") as f:
                self._data = ujson.load(f)
                self.wifi_ssid = self._data["wifi"]["ssid"]
                self.wifi_password = self._data["wifi"]["password"]
                self.mqtt_url = self._data["mqtt"]["url"]
                self.mqtt_client_id = self._data["mqtt"]["client_id"]
                self.mqtt_login = self._data["mqtt"]["login"]
                self.mqtt_password = self._data["mqtt"]["password"]
                print(f"Configuration chargée depuis {self._filename}")
        except Exception as e:
            print(f"Erreur lors du chargement de la configuration: {e}")
            self._data = None