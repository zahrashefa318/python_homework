import pandas as pd
import sqlite3
from lesson import df
with sqlite3.connect("../db/practice.db") as conn:
    df.to_sql("Sales",conn,if_exists="replace",index=False)
    result=pd.read_sql_query("SELECT * FROM Sales WHERE product_name='Sausages';",conn)
    print(result)
conn.close()