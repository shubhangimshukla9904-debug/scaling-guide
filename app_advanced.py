
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

st.set_page_config(layout="wide")
st.title("Advanced Silicon Supply Chain Intelligence Dashboard")

# Load data
supply = pd.read_csv("silicon_supply_chain.csv", parse_dates=["date"])
macro = pd.read_csv("macro_commodities.csv", parse_dates=["date"])

# Aggregate silicon cost index
silicon_cost = supply.groupby("date")["production_cost"].mean().reset_index()
data = silicon_cost.merge(macro, on="date")

# Ratio Charts
st.header("Ratio Analysis")
data["Silicon_Crude_Ratio"] = data["production_cost"] / data["crude_oil"]
data["Silicon_Copper_Ratio"] = data["production_cost"] / data["copper"]

st.line_chart(data.set_index("date")[["Silicon_Crude_Ratio","Silicon_Copper_Ratio"]])

# Candlestick Chart
st.header("Candlestick – Silicon Cost Index")
ohlc = data.copy()
ohlc["open"] = ohlc["production_cost"].shift(1)
ohlc["high"] = ohlc["production_cost"].rolling(3).max()
ohlc["low"] = ohlc["production_cost"].rolling(3).min()
ohlc["close"] = ohlc["production_cost"]

fig = go.Figure(data=[go.Candlestick(
    x=ohlc["date"],
    open=ohlc["open"],
    high=ohlc["high"],
    low=ohlc["low"],
    close=ohlc["close"]
)])
st.plotly_chart(fig, use_container_width=True)

# Lag Correlation
st.header("Lag Correlation (Copper vs Silicon)")
lags = range(0,6)
lag_corr = [
    data["production_cost"].corr(data["copper"].shift(l)) for l in lags
]
lag_df = pd.DataFrame({"Lag (months)":lags,"Correlation":lag_corr})
st.bar_chart(lag_df.set_index("Lag (months)"))
