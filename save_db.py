from getpass import getpass
import psycopg2
from colours import counts

conn = psycopg2.connect(host="localhost", dbname="bincom",
                        user="postgres", password=getpass("DB password: "))
cur = conn.cursor()
cur.execute("DROP TABLE IF EXISTS colours")
cur.execute("CREATE TABLE colours (colour TEXT PRIMARY KEY, frequency INTEGER)")

for colour, frequency in counts.items():
    cur.execute("INSERT INTO colours (colour, frequency) VALUES (%s, %s)",
                (colour, frequency))

conn.commit()
cur.close()
conn.close()
print("Saved", len(counts), "colours")