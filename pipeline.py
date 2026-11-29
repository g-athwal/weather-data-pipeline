import subprocess
import json
import sqlite3
from datetime import datetime

with open("cities.json", "r") as file:
    cities = json.load(file)

connection = sqlite3.connect("us_weather.db")
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS city_weather (
        timestamp TEXT,
        city TEXT,
        lat REAL,
        lon REAL,
        temp_f REAL,
        humidity_pct REAL,
        wind_mph REAL
    )
""")

now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

for city in cities:
    lat = city["lat"]
    lon = city["lon"]

    # URL split up to prevent corrupted hyperlink formatting
    url = "https://" + "api" + "." + "open-meteo" + ".com/v1/forecast?latitude=" + str(lat) + "&longitude=" + str(lon) + "&current=temperature_2m,relative_humidity_2m,wind_speed_10m"

    raw_json = subprocess.check_output(["curl", "-s", url], text=True)
    data = json.loads(raw_json)
    curr = data["current"]

    temp_f = round((curr["temperature_2m"] * 9/5) + 32, 1)
    hum = curr["relative_humidity_2m"]
    wind_mph = round(curr["wind_speed_10m"] * 0.621371, 1)

    cursor.execute(
        "INSERT INTO city_weather VALUES (?, ?, ?, ?, ?, ?, ?)",
        (now, city["name"], lat, lon, temp_f, hum, wind_mph)
    )
    print(f"{city['name']:<18} | {temp_f:>5}°F | Humidity: {hum:>3}% | Wind: {wind_mph:>4} mph")

connection.commit()
connection.close()
print(f"\nSaved {len(cities)} cities successfully to us_weather.db!")
