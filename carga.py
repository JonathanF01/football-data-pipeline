import json
import os
from datetime import date

import psycopg2
from dotenv import load_dotenv

load_dotenv()

with open("data/standings_PL.json", encoding="utf-8") as f:
    data = json.load(f)

codigo = data["competition"]["code"]
hoy = date.today()
tabla = data["standings"][0]["table"]

conn = psycopg2.connect(
    host=os.getenv("DB_HOST", "localhost"),
    port=os.getenv("DB_PORT", "5433"),
    dbname=os.getenv("DB_NAME", "football"),
    user=os.getenv("DB_USER", "football"),
    password=os.getenv("DB_PASSWORD", "football"),
)

sql = """
INSERT INTO standings (
    competition_code, snapshot_date, team_id, team_name, position,
    played_games, won, draw, lost, points,
    goals_for, goals_against, goal_difference
) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
ON CONFLICT (competition_code, snapshot_date, team_id) DO UPDATE SET
    position = EXCLUDED.position,
    played_games = EXCLUDED.played_games,
    won = EXCLUDED.won,
    draw = EXCLUDED.draw,
    lost = EXCLUDED.lost,
    points = EXCLUDED.points,
    goals_for = EXCLUDED.goals_for,
    goals_against = EXCLUDED.goals_against,
    goal_difference = EXCLUDED.goal_difference
"""

with conn, conn.cursor() as cur:
    for fila in tabla:
        cur.execute(sql, (
            codigo, hoy, fila["team"]["id"], fila["team"]["name"],
            fila["position"], fila["playedGames"], fila["won"],
            fila["draw"], fila["lost"], fila["points"],
            fila["goalsFor"], fila["goalsAgainst"], fila["goalDifference"],
        ))

conn.close()
print(f"Cargadas {len(tabla)} filas")