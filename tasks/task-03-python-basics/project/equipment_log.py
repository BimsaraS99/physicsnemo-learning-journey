"""Read machine temperatures and report the ones above their limit."""

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIMITS = {"motor-01": 90.0, "pump-01": 80.0, "fan-01": 70.0}  # deg C


def is_too_hot(machine, temperature):
    """Return True if the temperature is above the machine's limit."""
    return temperature > LIMITS[machine]


def load_readings(path):
    """Return the good readings, and how many were missing."""
    readings = []
    missing = 0
    with open(path, newline="") as file:
        for row in csv.DictReader(file):
            if row["temperature"] == "":
                missing += 1
            else:
                row["temperature"] = float(row["temperature"])
                readings.append(row)
    return readings, missing


def highest_by_machine(readings):
    """Return a dictionary with the highest temperature of each machine."""
    highest = {}
    for row in readings:
        machine = row["machine"]
        temperature = row["temperature"]

        if machine not in highest or temperature > highest[machine]:
            highest[machine] = temperature
    return highest


readings, missing = load_readings(HERE / "readings.csv")
print(f"Good readings: {len(readings)}, missing: {missing}")

alarms = 0
for row in readings:
    if is_too_hot(row["machine"], row["temperature"]):
        alarms += 1
        print(f"ALARM {row['time']} {row['machine']} {row['temperature']} deg C")
print(f"Alarms: {alarms}")

for machine, temperature in highest_by_machine(readings).items():
    print(f"Highest {machine}: {temperature} deg C")