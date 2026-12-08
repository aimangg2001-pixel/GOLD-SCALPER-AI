import streamlit as st
import pandas as pd
import MetaTrader5 as mt5

from mt5_connection import connect_to_mt5, disconnect_from_mt5
from strategy import ema_signal

st.set_page_title("GOLD-SCALPER-AI")
st.title("GOLD-SCALPER-AI")

if st.button("Connect MT5"):
    if connect_to_mt5():
        st.success("Connected to MetaTrader 5")
    else:
        st.error("Could not connect to MetaTrader 5")

if mt5.initialize():
    rates = mt5.copy_rates_from_pos("XAUUSD", mt5.TIMEFRAME_M5, 0, 100)
    if rates is not None:
        df = pd.DataFrame(rates)
        df["time"] = pd.to_datetime(df["time"], unit="s")
        df = df.rename(columns={"close": "close"})
        st.dataframe(df.tail(20), use_container_width=True)
        st.metric("Signal", ema_signal(df))

st.caption("Signal-only demo — no automatic live trades")
