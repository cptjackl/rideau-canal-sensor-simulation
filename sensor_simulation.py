import json
import random
import time
from datetime import datetime, timezone

SEND_INTERVAL_SECONDS = 10

LOCATIONS = {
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

def generate_reading(sensor_id, config):
    ice_thickness = max(0.0, config["ice_thickness_cm"] + random.uniform(-0.5, 0.5))
    surface_temperature = config["surface_temperature_c"] + random.uniform(-0.3, 0.3)
    snow_accumulation = max(0.0, config["snow_accumulation_cm"] + random.uniform(-0.2, 0.2))
    external_temperature = config["external_temperature_c"] + random.uniform(-0.5, 0.5)

    return {
    "timestamp": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
    "sensor_id": sensor_id,
    "location": config["location"],
    "ice_thickness_cm": round(ice_thickness, 1),
    "surface_temperature_c": round(surface_temperature, 1),
    "snow_accumulation_cm": round(snow_accumulation, 1),
    "external_temperature_c": round(external_temperature, 1),
    }