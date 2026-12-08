import pandas as pd


def ema_signal(df):
    """Return BUY, SELL, or HOLD based on EMA crossover."""
    if len(df) < 22:
        return "HOLD"

    ema_fast = df["close"].ewm(span=9, adjust=False).mean()
    ema_slow = df["close"].ewm(span=21, adjust=False).mean()

    if ema_fast.iloc[-1] > ema_slow.iloc[-1] and ema_fast.iloc[-2] <= ema_slow.iloc[-2]:
        return "BUY"
    if ema_fast.iloc[-1] < ema_slow.iloc[-1] and ema_fast.iloc[-2] >= ema_slow.iloc[-2]:
        return "SELL"
    return "HOLD"
