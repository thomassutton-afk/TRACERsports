import sqlite3

conn = sqlite3.connect("nba_elo.db")
ids = (42365, 42368, 173518)
conn.execute("DELETE FROM schedule_predictions WHERE schedule_id IN (?,?,?)", ids)
conn.execute("DELETE FROM schedule WHERE schedule_id IN (?,?,?)", ids)
for table in ("season_projections", "team_history", "team_aliases", "teams"):
    n = conn.execute(f"DELETE FROM {table} WHERE team_id = 'nba_0031'").rowcount
    print(table, n)
conn.commit()