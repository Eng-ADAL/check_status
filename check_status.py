# This script checks a website's status and writes it into PostgreSQL
import psycopg2
import requests
import time

print("Check status service starting...", flush=True)

def get_connection():
    attempts = 0
    # Keep trying until it works
    while True:
        try:
            return psycopg2.connect(
                host="postgres",
                port=5432,
                dbname="status_db",
                user="postgres",
                password="mysecretpassword"
            )
        except Exception:
            attempts += 1
            print("Waiting for DB...")
            time.sleep(2)
            # after 40 attempts raise error
            if attempts > 40:
                raise Exception("DB never became ready")


conn = get_connection()
cur = conn.cursor()

# Create table if it doesn't exist
cur.execute("""
CREATE TABLE IF NOT EXISTS site_status(
    url TEXT,
    status INT,
    checked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# URL part
url = "https://logicand.space"

while True:
    try:
        response = requests.get(url)
        cur.execute("INSERT INTO site_status(url, status) VALUES (%s, %s);", (url, response.status_code))
        conn.commit()
        print(f"{url} -> {response.status_code}")
    except Exception as e:
        print(f"Error checking {url}: {e}")
    print("LOOP RUNNING", flush=True)
    time.sleep(5)  # wait one hour before next check

