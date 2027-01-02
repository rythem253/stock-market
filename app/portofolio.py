from contextlib import closing
from database import get_conn, current_holding

def get_cash():
    with closing(get_conn()) as conn:
        row = conn.execute("SELECT cash FROM cash WHERE id = 1").fetchone()
    return row[0]

def current_holding():
    with closing(get_conn()) as conn:                                # open the database, close it afterwards
        row = conn.execute("SELECT amount FROM holdings").fetchone() # get the first row's amount
    return row[0] if row else 0                                      # return the number, or 0 if no row
