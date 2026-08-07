

# Abstract class do not instantiate directly, use one of the child classes instead
class AbstractSensor:
    def __init__(self, thing_id, mqtt_client, sensor_id, pin):
        pass

    def read_value(self):
        raise NotImplementedError("Subclasses must implement read_value method")