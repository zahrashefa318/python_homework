import sqlite3
import pandas as pd
with sqlite3.connect("../db/lesson.db") as conn:
    cursor=conn.cursor()
    result="SELECT customer_name,Orders.order_id,product_name from Customers JOIN Orders ON Customers.customer_id=Orders.customer_id JOIN Line_items ON Orders.order_id=Line_items.order_id JOIN Products ON Line_items.product_id=Products.product_id;"
    df=pd.read_sql_query(result,conn)
    print(df)
