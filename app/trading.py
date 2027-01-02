from strategy import action
from database import get_conn
from contextlib import closing
from database import get_price
from portofolio import get_cash, current_holding

def insert():
    with closing(get_conn()) as conn, conn:
        conn.execute("Update holdings SET amount = amount + 1")

def subtract():
    with closing(get_conn()) as conn, conn:
        conn.execute("Update holdings SET amount = amount - 1")

def add_money(price):
    with closing(get_conn()) as conn, conn:
        conn.execute("Update cash SET cash = cash - ? WHERE id = 1 AND cash >= ?", (price, price))

def subtract_money(price):
    with closing(get_conn()) as conn, conn:
        conn.execute("Update cash SET cash = cash + ? WHERE id = 1 AND cash >= ?", (price, price))


# Print on frontend
#
def decision():

    curr_cash = get_cash()
    signal = action()
    price = get_price()
    curr_holding = current_holding()

    if signal == "BUY":
        if curr_cash < price:
            print("...Insufficient funds...")
        else:
            print("Bought 1 Stock")
            insert()
            add_money(price)
    elif signal == "SELL":
        if curr_holding < 1:
            print("...Not enough stocks...")
        else:
            print("SELL")
            subtract()
            subtract_money(price)

    return signal
