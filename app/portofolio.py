from contextlib import closing
from database import get_conn, current_holding

def get_cash():
    with closing(get_conn()) as conn:
        row = conn.execute("SELECT cash FROM cash WHERE id = 1").fetchone()
    return row[0]

def current_holding():
    with closing(get_conn()) as conn:
        row = conn.execute("Select symbol, amount From holdings").fetchall()
        if not row:
            return "No Holdings"
    return row[0][1]

