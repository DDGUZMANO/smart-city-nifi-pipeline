import json
import random
import time
from datetime import datetime
import os
import uuid

def clean_input_directory(directory):
    for filename in os.listdir(directory):
        if filename.endswith(".json"):
            os.remove(os.path.join(directory, filename))

OUTPUT_DIR = "data/input"
os.makedirs(OUTPUT_DIR, exist_ok=True)
clean_input_directory(OUTPUT_DIR)

SENSOR_ID = "sensor_co2_01"
CITY = "Sevilla"

def generate_sensor_data():
    data = {
        "sensor_id": SENSOR_ID,
        "city": CITY,
        "timestamp": datetime.utcnow().isoformat(),
        "co2": random.choice([round(random.uniform(350, 900), 2), None, -50]),
        "temperature": random.choice([round(random.uniform(10, 40), 2), None, "N/A"])
    }
    return data

if __name__ == "__main__":
    while True:
        event = generate_sensor_data()
        filename = f"event_{uuid.uuid4()}.json"
        with open(os.path.join(OUTPUT_DIR, filename), "w") as f:
            json.dump(event, f)
        time.sleep(2)
