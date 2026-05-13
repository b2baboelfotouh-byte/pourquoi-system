import streamlit as st
import pandas as pd

st.title("‰Ÿ«„ Pourquoi - „—Õ»« »ﬂ")
st.write("«· ÿ»Ìﬁ Ì⁄„· »‰Ã«Õ ⁄·Ï Streamlit Cloud!")

# —«»ÿ «Œ »«— »Ì«‰«  «·„Œ“Ê‰ („‰ «·—Ê«»ÿ «· Ì √⁄ÿÌ Â«)
url = "https://docs.google.com/spreadsheets/d/e/2PACX-1vR4tUjdMv4rY_meyVWCwB7MYbSGMqBeMzQzXWvI1jNhna34oxOmpMwFPg-HGCmVO7gfLVbDQjCBCbEX/pub?output=csv&gid=1608796075"

try:
    df = pd.read_csv(url)
    st.success(" „  Õ„Ì· «·»Ì«‰«  »‰Ã«Õ!")
    st.dataframe(df)
except Exception as e:
    st.error(f"Œÿ√ ›Ì «· Õ„Ì·: {e}")