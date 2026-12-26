from contextlib import closing
from database import get_conn

SHORT = 9
LONG = 21
ROWS_PER_BAR = 30   # 30 rows x 2 seconds = 1 minute

last_bar_id = None


def get_prices():
    with closing(get_conn()) as conn:
        rows = conn.execute(
            "SELECT id, price FROM prices WHERE id % ? = 0 ORDER BY id DESC LIMIT 100",
            (ROWS_PER_BAR,)
        ).fetchall()
    return list(reversed(rows))


def ema(prices, period):
    k = 2 / (period + 1)
    value = sum(prices[:period]) / period
    values = [value]

    for price in prices[period:]:
        value = price * k + value * (1 - k)
        values.append(value)

    return values


def action():
    global last_bar_id

    rows = get_prices()

    if len(rows) < LONG + 1:
        return "HOLD"

    # Only act once per new 1-minute price
    bar_id = rows[-1][0]
    if bar_id == last_bar_id:
        return "HOLD"
    last_bar_id = bar_id

    prices = [r[1] for r in rows]
    short = ema(prices, SHORT)
    long = ema(prices, LONG)

    if short[-2] <= long[-2] and short[-1] > long[-1]:
        return "BUY"
    if short[-2] >= long[-2] and short[-1] < long[-1]:
        return "SELL"
    return "HOLD"
