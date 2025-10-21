# This script checks a website's status and writes it into PostgreSQL
import psycopg2
import requests
import time

conn = psycopg2.connect(
    host="localhost",
    port=5432,
    dbname="postgres",
    user="postgres",
    password="mysecretpassword"
)
cur = conn.cursor()

# Create table if it doesn't exist
cur.execute("""
CREATE TABLE IF NOT EXISTS site_status(
    url TEXT,
    status INT,
    checked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

url = "https://logicand.space"

while True:
    try:
        response = requests.get(url)
        cur.execute("INSERT INTO site_status(url, status) VALUES (%s, %s);", (url, response.status_code))
        conn.commit()
        print(f"{url} -> {response.status_code}")
    except Exception as e:
        print(f"Error checking {url}: {e}")

    time.sleep(30)  # wait one hour before next check
