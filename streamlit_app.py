import streamlit as st
import yfinance as yf
import plotly.graph_objects as go
from logic import detect_sd_zones

st.set_page_config(page_title="S&D Assistant", layout="centered")

st.title("📱 S&D Mobile Assistant")

# Pair Selection & Data
pair = st.selectbox("Select Asset", ["EURUSD=X", "XAUUSD=X", "BTC-USD"])
data = yf.download(pair, period="3d", interval="1h")

if not data.empty:
    zones = detect_sd_zones(data)
    
    # Charting
    fig = go.Figure(data=[go.Candlestick(x=data.index, open=data['Open'], high=data['High'], low=data['Low'], close=data['Close'])])
    
    for z in zones:
        color = "rgba(0, 255, 0, 0.2)" if z['type'] == 'DEMAND' else "rgba(255, 0, 0, 0.2)"
        fig.add_shape(type="rect", x0=z['time'], y0=z['bottom'], x1=data.index[-1], y1=z['top'], fillcolor=color, line_width=0)
    
    fig.update_layout(margin=dict(l=0, r=0, t=0, b=0), height=400)
    st.plotly_chart(fig, use_container_width=True)

    # Mobile Risk Calculator
    st.divider()
    balance = st.number_input("Balance", value=1000)
    risk = st.slider("Risk %", 0.5, 3.0, 1.0)
    sl_pips = st.number_input("SL Pips", value=20)
    
    lot_size = (balance * (risk/100)) / (sl_pips * 10)
    st.metric("Recommended Lots", f"{lot_size:.2f}")