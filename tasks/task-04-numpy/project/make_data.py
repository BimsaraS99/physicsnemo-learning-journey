"""Make motor_day.csv: one made-up day of motor data, one reading per minute.

SPOILER: this file shows what is wrong with the motor. Do Task 04 first.
"""

from pathlib import Path

import numpy as np

rng = np.random.default_rng(0)
minutes = np.arange(1440)
hour = minutes // 60

# Motor load in percent: night, morning, lunch, afternoon, evening
load = np.select([hour < 6, hour < 12, hour < 13, hour < 18], [20.0, 70.0, 40.0, 70.0], 50.0)

# Newton's law of cooling plus heating from the load. The cooling rate drops at 14:00.
k = np.where(minutes < 840, 0.05, 0.035)
temperature = np.empty(1440)
temperature[0] = 25 + 0.6 * load[0]
for i in range(1439):
    change = -k[i] * (temperature[i] - 25) + 0.05 * 0.6 * load[i]
    temperature[i + 1] = temperature[i] + change

load = load + rng.normal(0, 0.5, 1440)
temperature = temperature + rng.normal(0, 0.3, 1440)

with open(Path(__file__).resolve().parent / "motor_day.csv", "w", newline="\n") as file:
    file.write("minute,load,temperature\n")
    for m in minutes:
        missing = 180 <= m < 190 or m in (500, 777, 1100)  # sensor gaps
        text = "" if missing else f"{temperature[m]:.1f}"
        file.write(f"{m},{load[m]:.1f},{text}\n")
