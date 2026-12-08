import MetaTrader5 as mt5
from datetime import datetime


def connect_to_mt5():
    """Connect to a running MetaTrader 5 terminal."""
    if not mt5.initialize():
        print("MT5 initialization failed")
        print("Error:", mt5.last_error())
        return False
    return True


def disconnect_from_mt5():
    """Shut down the MT5 connection."""
    mt5.shutdown()


def get_account_info():
    """Return account information as a dictionary."""
    account = mt5.account_info()
    if account is None:
        return None
    return account._asdict()


def get_symbol_rates(symbol="XAUUSD", timeframe=mt5.TIMEFRAME_M5, count=500):
    """Get recent OHLCV rates."""
    rates = mt5.copy_rates_from_pos(symbol, timeframe, 0, count)
    if rates is None:
        return None
    return rates
