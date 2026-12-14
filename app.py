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

# sidebar filters
st.sidebar.title("Dashboard Main Filter")

search = st.sidebar.text_input("Searchj employee") 

dept = st.sidebar.multiselect(
    "Department",
    sorted(df['department'].unique()),
    default=sorted(df['department'].unique())
)

citie = st.sidebar.multiselect(
    "Cities",
    sorted(df['city'].unique()),
    default=sorted(df['city'].unique())
)

gender = st.sidebar.selectbox(
    "Gender",
    ["All"] + sorted(df['gender'].unique())
)

status = st.sidebar.radio(
    "Employee Status",
    ['All', "Active", "InActive"]
)

# Salary Range In sideBar
min_salary = int(df['salary'].min())
max_salary = int(df['salary'].max())

salary_range = st.sidebar.slider(
    "Salary Range",
    min_salary,
    max_salary,
    (min_salary, max_salary)
)


# Age Range In sideBar
min_age = int(df['age'].min())
max_age = int(df['age'].max())

age_range = st.sidebar.slider(
    "Age Range",
    min_age,
    max_age,
    (min_age, max_age)
)


start_date = st.sidebar.date_input(
    "Joining date from",
    value=date(2015, 1, 1)
)

end_date = st.sidebar.date_input(
    "Joining date to",
    value=date(2026, 12, 31)
)

show_active = st.sidebar.toggle(
    'Only hight Performers'
)
