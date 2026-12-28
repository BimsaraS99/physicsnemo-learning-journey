"""Analyse one day of motor data with NumPy, without loops."""

from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
LIMIT = 90.0  # deg C
ALARM_DIFFERENCE = 8.0  # deg C above the expected temperature

data = np.genfromtxt(HERE / "motor_day.csv", delimiter=",", skip_header=1)
load = data[:, 1]  # all rows, column 1
temperature = data[:, 2]  # all rows, column 2
print("Data shape:", data.shape)
print("Missing readings:", np.sum(np.isnan(temperature)))
print(f"Average: {np.nanmean(temperature):.1f} deg C")

# Find the highest temperature, and the minute when it happened
highest = np.nanmax(temperature)
hottest_minute = np.nanargmax(temperature)
print(f"Highest: {highest:.1f} deg C at {hottest_minute // 60:02d}:{hottest_minute % 60:02d}")

# Count the minutes above LIMIT
minutes_above = np.sum(temperature > LIMIT)
print("Minutes above the limit:", minutes_above)

# Reshape each array to 24 hours x 60 minutes, then average each hour
hourly_temperature = np.nanmean(temperature.reshape(24, 60), axis=1)
hourly_load = np.nanmean(load.reshape(24, 60), axis=1)

# Calculate the expected temperature for each hour from hourly_load,
# then how far hourly_temperature is above it
difference = hourly_temperature - (25 + 0.6 * hourly_load)

suspicious_hours = np.where(difference > ALARM_DIFFERENCE)[0]
print("Suspicious hours:", suspicious_hours)
