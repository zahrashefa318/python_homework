#---------Task 5-----------------------------
import sqlite3
import pandas as pd

with sqlite3.connect("../db/lesson.db") as conn:
    try:
        cursor=conn.cursor()
        sql_statement="SELECT  line_item_id, quantity, products.product_id, product_name, price FROM  line_items JOIN products ON line_items.product_id=products.product_id"
        df=pd.read_sql_query(sql_statement,conn)
        print(df.head())
        df["total"]=df["quantity"]*df["price"]
        print(df.head())
        summary_df=df.groupby("product_id",as_index=False).agg({"line_item_id":"count","total":"sum","product_name":"first"})
        print(summary_df.head())
        summary_df=summary_df.sort_values(by="product_name",ascending=True)
        summary_df.to_csv("order_summary.csv",index=False)
    except sqlite3.Error as e:
        print(f"Database error: {e}")
