import sqlite3

conn = sqlite3.connect('points.db')

cursor = conn.cursor()

query = """
    DELETE FROM points
    WHERE id = 4 OR id = 5;
"""

cursor.execute(query)
conn.commit()
conn.close()