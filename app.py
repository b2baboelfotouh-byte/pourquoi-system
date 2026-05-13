import streamlit as st
import pandas as pd

st.title("Pourquoi System - Dashboard")

INVENTORY_URL = "https://docs.google.com/spreadsheets/d/e/2PACX-1vR4tUjdMv4rY_meyVWCwB7MYbSGMqBeMzQzXWvI1jNhna34oxOmpMwFPg-HGCmVO7gfLVbDQjCBCbEX/pub?output=csv&gid=1608796075"

st.write("Loading inventory data...")

try:
    df = pd.read_csv(INVENTORY_URL)
    st.success("Data loaded successfully!")
    st.dataframe(df)
except Exception as e:
    st.error(f"Error: {e}")
