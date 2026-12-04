CREATE TABLE IF NOT EXISTS standings (
    competition_code TEXT    NOT NULL,
    snapshot_date    DATE    NOT NULL,
    team_id          INTEGER NOT NULL,
    team_name        TEXT    NOT NULL,
    position         INTEGER NOT NULL,
    played_games     INTEGER,
    won              INTEGER,
    draw             INTEGER,
    lost             INTEGER,
    points           INTEGER,
    goals_for        INTEGER,
    goals_against    INTEGER,
    goal_difference  INTEGER,
    PRIMARY KEY (competition_code, snapshot_date, team_id)
);