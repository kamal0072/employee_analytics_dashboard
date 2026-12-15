import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

st.set_page_config(
    page_title=" Simple Employee Dashboard ",
    layout="wide"
)
st.title("Emplplyee Analytics Dashboard ")

# load dataset
@st.cache_data(ttl=600)
def load_dataset():
    return pd.read_csv("emp.csv", parse_dates=['joinig_date'])

df = load_dataset()

# st.dataframe(df[:8])

st.success(f"Data Loaded successfully {len(df)} employees")

# sidebar filters
st.sidebar.title("Dashboard Main Filter")

search = st.sidebar.text_input(
    "Search employee"
)

dept = st.sidebar.multiselect(
    "Department",
    sorted(df['department'].unique()),
    default=sorted(df['department'].unique())
)

cities = st.sidebar.multiselect(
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

high_performers = st.sidebar.toggle("Only high performers")



# st.dataframe(filtered_df)

# # apply filter -> This filter is not working having some issues
# filtered_df = df

# if search:
#     filtered_df = filtered_df[
#         filtered_df["name"].str.contains(
#             search,
#             case=False,
#             na=False
#         )
#     ]

# if dept:
#     filtered_df = filtered_df[
#         filtered_df['department'].isin(dept)
#     ]
# else:
#     filtered_df = filtered_df.iloc[0:0]


# if cities:
#     filtered_df = filtered_df[
#         filtered_df['city'].isin(cities)
#     ]


# this is working filter 
# apply filters
filtered_df = df.copy()

if search:
    filtered_df = filtered_df[
        filtered_df["name"].str.contains(search, case=False, na=False)
    ]

# multiselects: empty selection -> no rows (consistent for both)
filtered_df = filtered_df[filtered_df["department"].isin(dept)]
filtered_df = filtered_df[filtered_df["city"].isin(cities)]

if gender != "All":
    filtered_df = filtered_df[filtered_df["gender"] == gender]

if status != "All":
    # adjust the column name/values to match your CSV
    filtered_df = filtered_df[filtered_df["status"].str.lower() == status.lower()]

filtered_df = filtered_df[
    filtered_df["salary"].between(salary_range[0], salary_range[1])
]
filtered_df = filtered_df[
    filtered_df["age"].between(age_range[0], age_range[1])
]

# date filter (fix column name if yours is 'joining_date')
filtered_df = filtered_df[
    (filtered_df["joinig_date"].dt.date >= start_date)
    & (filtered_df["joinig_date"].dt.date <= end_date)
]

if high_performers:
    # adjust to your column, e.g. rating >= 4
    filtered_df = filtered_df[filtered_df["performance"] >= 4]

# display
st.subheader(f"Showing {len(filtered_df)} of {len(df)} employees")

if filtered_df.empty:
    st.warning("No employees match the selected filters.")
else:
    st.dataframe(filtered_df, use_container_width=True)


# Group by on Count 
group_by_count = st.sidebar.radio(
    "Select Group by Column",
    ['department', 'gender', 'status', 'city']
)
print(group_by_count)


if group_by_count:
    st.subheader(f"Count employee on the basis of {group_by_count[0]}")
    female_count = filtered_df.groupby(group_by_count).count()
    st.write(female_count['name'])


# sidebar for salary group by
emp_salary_group = st.sidebar.radio(
    "Salary agg value",
    ['sum', 'min', 'max']
)

if emp_salary_group:
    st.write(emp_salary_group)
    # Group by on Sum 
    group_by_sum = filtered_df.groupby("department")['salary'].sum().apply(lambda a : f"{a:,}").sort_values(ascending=True)
    st.subheader(f"Sum of salary on the basis of department")
    st.write(group_by_sum)


# # minimun salary by department
# group_by_min = filtered_df.groupby("department")['salary'].min().apply(lambda a : f"{a:,}").sort_values(ascending=True)
# st.subheader(f"min of salary on the basis of department")
# st.write(group_by_min)


# # maximum salary by department
# # Group by on Sum 
# group_by_max = filtered_df.groupby("department")['salary'].max().apply(lambda a : f"{a:,}").sort_values(ascending=True)
# st.subheader(f"max Salary on the basis of department")
# st.write(group_by_max)


st.divider()
# --------------------------------
# 4. KPI cards
# --------------------------------

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric(
        "Total Employee",
        f"{len(filtered_df):,f}",
        label_visibility="visible",
        border=True
    )

with col2 :
    st.metric(
        "Average Employee Salary",
        f"{filtered_df['salary'].mean():,f}",
        label_visibility="visible",
        border=True
    )


with col3:
    st.metric(
        "Average Employee age",
        f"{filtered_df['age'].mean():,f}" if f"{len(filtered_df)}" else 0,
        label_visibility="visible",
        border=True
    )

with col4:
    st.metric(
        "high Performance Employee ",
        f"{(filtered_df['performance']>4).sum():,f}",
        label_visibility="visible",
        border=True
    )


st.divider()





