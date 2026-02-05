from database.models import connect

def add_stat(platform):
    conn = connect()
    cur = conn.cursor()
    cur.execute("INSERT INTO stats (platform) VALUES (?)", (platform,))
    conn.commit()
    conn.close()

def total_downloads():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM stats")
    count = cur.fetchone()[0]
    conn.close()
    return count