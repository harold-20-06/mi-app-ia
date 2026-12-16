import psycopg2

conn = psycopg2.connect(
    dbname="notas_db",
    user="postgres",
    password="123456",
    host="localhost",
    port="5433",
    client_encoding="UTF8"
)

cur = conn.cursor()
cur.execute("SELECT * FROM estudiantes")
for fila in cur.fetchall():
    print(fila)

cur.close()
conn.close()