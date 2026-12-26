from strategy import action


def decision():

    signal = action()

    if signal == "BUY":
        print("Bought 10 Stocks")
    else:
        print("HOLD")

    return signal
