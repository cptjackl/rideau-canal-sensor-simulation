import json
import random
import time
import os
from dotenv import load_dotenv
from datetime import datetime, timezone
from azure.iot.device import IoTHubDeviceClient, Message

load_dotenv()

time_interval = 10

DOWS_LAKE_CONNECTION_STRING = os.getenv("DOWS_LAKE_CONNECTION_STRING")
FIFTH_AVENUE_CONNECTION_STRING = os.getenv("FIFTH_AVENUE_CONNECTION_STRING")
NAC_CONNECTION_STRING = os.getenv("NAC_CONNECTION_STRING")

locations = {
    "dows-lake": {
        "location": "Dow's Lake",
        "ice_thickness_cm": 32.0,
        "surface_temperature_c": -4.0,
        "snow_accumulation_cm": 8.0,
        "external_temperature_c": -6.0,
    },
    "fifth-avenue": {
        "location": "Fifth Avenue",
        "ice_thickness_cm": 28.0,
        "surface_temperature_c": -1.5,
        "snow_accumulation_cm": 6.0,
        "external_temperature_c": -5.0,
    },
    "nac": {
        "location": "NAC",
        "ice_thickness_cm": 25.0,
        "surface_temperature_c": -0.5,
        "snow_accumulation_cm": 10.0,
        "external_temperature_c": -4.0,
    },
}

def generate_reading(location):
    ice_thickness = max(0.0, location["ice_thickness_cm"] + random.uniform(-0.5, 0.5))
    surface_temperature = location["surface_temperature_c"] + random.uniform(-0.3, 0.3)
    snow_accumulation = max(0.0, location["snow_accumulation_cm"] + random.uniform(-0.2, 0.2))
    external_temperature = location["external_temperature_c"] + random.uniform(-0.5, 0.5)

    return {
        "timestamp": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "location": location["location"],
        "ice_thickness_cm": round(ice_thickness, 1),
        "surface_temperature_c": round(surface_temperature, 1),
        "snow_accumulation_cm": round(snow_accumulation, 1),
        "external_temperature_c": round(external_temperature, 1),
    }

def send_message(client, reading):
    client.connect()
    message = Message(json.dumps(reading))
    message.content_encoding = "utf-8"
    message.content_type = "application/json"
    client.send_message(message)
    client.disconnect()

def main():
    dows_lake_client = IoTHubDeviceClient.create_from_connection_string(DOWS_LAKE_CONNECTION_STRING)
    fifth_avenue_client = IoTHubDeviceClient.create_from_connection_string(FIFTH_AVENUE_CONNECTION_STRING)
    nac_client = IoTHubDeviceClient.create_from_connection_string(NAC_CONNECTION_STRING)


    for _ in range(100):  # Simulate 100 readings for each location
        for location in locations.values():
            reading = generate_reading(location)
            print(json.dumps(reading))
            if location["location"] == "Dow's Lake":
                send_message(dows_lake_client, reading)
            elif location["location"] == "Fifth Avenue":
                send_message(fifth_avenue_client, reading)
            elif location["location"] == "NAC":
                send_message(nac_client, reading)
        time.sleep(time_interval)

main()