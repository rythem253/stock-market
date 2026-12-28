from strategy import action
from database import current_cash, get_conn
from contextlib import closing
from database import get_price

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
        conn.execute("Update cash SET cash = cash - ? WHERE id = 1 AND cash >= ?", (price, price))



#---------------MERGE FUNCTIONS--------------#

# Print on frontend
#
def decision():

    signal = action()

    if signal == "BUY":
        print("Bought 10 Stocks")
    else:
        print("HOLD")

    return signal

def update_holding():

    signal = action()

    if signal == "BUY":
        insert()
    elif signal == "SELL":
        subtract()

def update_cash():

    price = get_price()
    signal = action()

    if signal == "BUY":
        add_money(price)
    elif signal == "SELL":
        subtract_money(price)


#---------------MERGE FUNCTIONS--------------#
