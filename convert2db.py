import pandas as pd
import sqlite3

df = pd.read_csv("./data/sales_data.csv")

# Convert "Date" to Datetime
df['Date'] = pd.to_datetime(df['Date'], format='%Y-%m-%d')

# Store in SQLite
conn = sqlite3.connect("./data/sales_data.db")
df.to_sql("sales_data", conn, index=False, if_exists="replace")
conn.close()
