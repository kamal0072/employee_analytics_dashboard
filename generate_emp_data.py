from sqlalchemy import create_engine
import pandas as pd
import numpy as np
np.random.seed(42)

TOTAL_RECORDS = 500_000
dept = [
    "IT", "HR", "Sales", 'Marketing', "Accouting", "Finance",
    'operation', "management"
]
cities = [
    "Delhi", "noida", "ghaziabad", "delhi", 'Chennai', "Hyderabd",
    "Banglore"
    ]
genders = ['male', "female", "others"]
status = ["Active", 'Inactive']
df  =pd.DataFrame(
    {
        'employee_id' : np.arange(1, TOTAL_RECORDS+1),

        'name' : [
            f"Employee_{i}" for i in range(1, TOTAL_RECORDS+1)
        ],
        "age" : np.random.randint(21, 61, TOTAL_RECORDS),
        'gender' : np.random.choice(genders, TOTAL_RECORDS),
        "department" : np.random.choice(
            dept, TOTAL_RECORDS
        ),
        "city" : np.random.choice(
            cities, TOTAL_RECORDS
        ),
        "salary" : np.random.randint(
            20000, 150000, TOTAL_RECORDS
        ),
        "experience" : np.random.randint(
            0, 35, TOTAL_RECORDS
        ),
        "status" : np.random.choice(
           status,  TOTAL_RECORDS
        ),
        'joinig_date' : pd.to_datetime(
            np.random.choice(
                pd.date_range("2025-01-01", "2027-12-31"), TOTAL_RECORDS
            )
        ),
        'performance' : np.random.randint(
            1, 6, TOTAL_RECORDS
        )
    }
)

# how to store in csv
# df.to_csv('emp.csv', index=False)
# print("Csv data stored....")


# how to store in json
# df.to_json('emp.json', orient='records', indent=4)
# print("created...")
# df.to_html()


# how to store in database
# install below library to store in excel
#  pip install openpyxl
# df.to_excel("emp.xlsx", sheet_name="emp", index=False)
# print("Stored in excel")


# install below library to store in db
# pip install pandas sqlalchemy pymysql
# user = 'root'
# password = 'root'
# host = 'localhost'       # or IP address / remote endpoint
# port = 3306              # default MySQL port
# database = 'emp_dashboard'

# # 3. Create SQLAlchemy engine
# engine = create_engine(f"mysql+pymysql://{user}:{password}@{host}:{port}/{database}")

# # 4. Store DataFrame into a MySQL table
# df.to_sql(
#     name='emp_dash',   # Target table name
#     con=engine,           # Connection engine
#     if_exists='replace',  # Options: 'fail', 'replace', 'append'
#     index=False           # Prevents writing the DataFrame index as a column
# )
# print("created.....")