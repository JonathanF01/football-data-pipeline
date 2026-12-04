import os
import requests
from dotenv import load_dotenv
import json

load_dotenv()
TOKEN = os.getenv("FOOTBALL_DATA_TOKEN")
URL = "https://api.football-data.org/v4/competitions/PL/standings"

resp = requests.get(URL, headers={"X-Auth-Token": TOKEN}, timeout=30)
resp.raise_for_status()
data = resp.json()

tabla = data["standings"][0]["table"]
for fila in tabla[:5]:
    print(fila["position"], fila["team"]["name"], fila["points"])


with open("data/standings_PL.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Guardado en data/standings_PL.json")