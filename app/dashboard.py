import streamlit as st
from database import get_price
from portofolio import get_cash, current_holding
from trading import decision


# ---------- Page setup ----------
st.set_page_config(page_title="Stock Exchange", layout="centered")

st.title("Welcome to Stock Exchange")
st.caption("Let the algorithm do the work!")
st.divider()


# ---------- Dashboard ----------
@st.fragment(run_every="2s")
def dashboard():
    grid = st.grid(2)

    grid.metric("Price", f"${get_price()}", border=True)
    grid.metric("Available Cash", f"${get_cash()}", border=True)
    grid.metric("Holdings", f"{current_holding()}", border=True)
    grid.metric("Decision", f"{decision()}", border=True)


# ---------- Render ----------
dashboard()
