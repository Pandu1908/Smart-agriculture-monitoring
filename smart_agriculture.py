"""
Project: IoT Smart Agriculture Monitoring System
Author: B.Kavya
Description:
Simulates IoT sensor data for smart farming, analyzes field conditions,
and recommends irrigation and cooling actions.
"""

import random
import time
from datetime import datetime

# Threshold Values
MIN_SOIL_MOISTURE = 40
MAX_TEMPERATURE = 35
MAX_HUMIDITY = 80


def generate_sensor_data():
    """Generate simulated IoT sensor readings."""
    return {
        "time": datetime.now().strftime("%H:%M:%S"),
        "soil_moisture": random.randint(20, 80),
        "temperature": round(random.uniform(20, 45), 1),
        "humidity": round(random.uniform(30, 90), 1)
    }


def analyze_data(data):
    """Analyze sensor readings and generate recommendations."""
    actions = []

    if data["soil_moisture"] < MIN_SOIL_MOISTURE:
        actions.append("Water Pump: ON")
    else:
        actions.append("Water Pump: OFF")

    if data["temperature"] > MAX_TEMPERATURE:
        actions.append("Cooling Fan: ON")
    else:
        actions.append("Cooling Fan: OFF")

    if data["humidity"] > MAX_HUMIDITY:
        actions.append("Humidity Alert")

    return actions


def display_data(data, actions):
    print("\n-----------------------------")
    print(f"Time           : {data['time']}")
    print(f"Soil Moisture  : {data['soil_moisture']}%")
    print(f"Temperature    : {data['temperature']}°C")
    print(f"Humidity       : {data['humidity']}%")
    print("\nRecommended Actions:")
    for action in actions:
        print("-", action)


def main():
    print("=== IoT Smart Agriculture Monitoring System ===")

    for cycle in range(5):
        sensor_data = generate_sensor_data()
        actions = analyze_data(sensor_data)
        display_data(sensor_data, actions)
        time.sleep(2)

    print("\nMonitoring Completed Successfully.")


if __name__ == "__main__":
    main()
