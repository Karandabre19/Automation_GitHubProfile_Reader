import sqlite3

conn = sqlite3.connect('github_profiles.db')
cursor = conn.cursor()
cursor.execute('SELECT * FROM github_profiles')
rows = cursor.fetchall()

print('Database contents:')
for row in rows:
    print(row)

conn.close()
