import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

st.set_page_config(
    page_title=" Simple Employee Dashboard ",
    page_icon = """<i class="fa-solid fa-phone"></i>""",
    layout="wide"
)
st.title("Emplplyee Analytics Dashboard ")

# load dataset
@st.cache_data(ttl=600)
def load_dataset():
    return pd.read_csv("emp.csv")
df = load_dataset()

st.dataframe(df[:8])
st.success(f"Data Loaded successfully {len(df)} employees")

