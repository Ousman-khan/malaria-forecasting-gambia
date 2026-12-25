"""Generate a fictional monthly panel for software tests. No study files are read."""
import csv
import math
import random
from pathlib import Path

SEED = 2026
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
HEADER = ["District", "Year", "Month", "Total_cases", "Min_tem", "Max_temp",
          "Total_rainfall", "Rel_humidity", "Pop_Size"]


def rows():
    rng = random.Random(SEED)
    for district in range(1, 42):
        population = rng.randint(15000, 95000)
        amplitude = rng.uniform(10, 90)
        phase = rng.uniform(-0.4, 0.4)
        previous = 0
        for year in range(2013, 2022):
            size = round(population * 1.015 ** (year - 2013))
            for month, label in enumerate(MONTHS, 1):
                angle = 2 * math.pi * (month - 8) / 12 + phase
                wet = (1 + math.cos(angle)) / 2
                low = 20 + 4 * math.cos(angle) + rng.uniform(-2, 2)
                high = low + rng.uniform(7, 13)
                rain = max(0, 180 * wet ** 3 + rng.uniform(-20, 20))
                humidity = 36 + 45 * wet + rng.uniform(-7, 7)
                signal = amplitude * ((1 + math.cos(angle - 1)) / 2) ** 3
                count = max(0, round(0.35 * previous + signal + rng.gauss(0, 6)))
                previous = count
                yield [f"SYN_{district:02d}", year, label, count, round(low, 2),
                       round(high, 2), round(rain, 2), round(humidity, 2), size]


def generate(destination):
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(HEADER)
        writer.writerows(rows())


if __name__ == "__main__":
    path = Path(__file__).resolve().parents[1] / "Data/Synthetic/synthetic_malaria.csv"
    if path.exists():
        raise SystemExit("Synthetic CSV already exists. Move it before regenerating.")
    generate(path)
    print(path)
