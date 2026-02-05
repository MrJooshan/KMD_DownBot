from datetime import date
from database.db import connect

def check_limit(user_id, max_limit):
    conn = connect()
    cur = conn.cursor()
    today = str(date.today())

    cur.execute(
        "SELECT count FROM limits WHERE user_id=? AND day=?",
        (user_id, today)
    )
    row = cur.fetchone()

    if row and row[0] >= max_limit:
        return False

    if row:
        cur.execute(
            "UPDATE limits SET count=count+1 WHERE user_id=? AND day=?",
            (user_id, today)
        )
    else:
        cur.execute(
            "INSERT INTO limits VALUES (?,?,1)",
            (user_id, today)
        )

    conn.commit()
    conn.close()
    return True