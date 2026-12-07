import sqlite3
#Task 1--------------------------------------------------------------------
with sqlite3.connect("../db/lesson.db") as conn:
    cursor=conn.cursor()
    query="""SELECT o.order_id,
            ROUND(SUM(li.quantity * p.price),2) AS total_price
            FROM orders as o
            JOIN line_items as li ON o.order_id=li.order_id
            JOIN products as p ON li.product_id=p.product_id
            GROUP BY o.order_id
            ORDER BY o.order_id LIMIT 5;"""
    result=cursor.execute(query).fetchall()
    print(result)
#Task 2-------------------------------------------------------------------
query2="""SELECT co.customer_name,ROUND(AVG(i.total_price),2) AS average_total_price
            FROM customers AS co
            LEFT JOIN(
                    SELECT o.customer_id AS customer_id_b, SUM(li.quantity * p.price) as total_price
                    FROM orders as o
                    JOIN line_items as li ON o.order_id=li.order_id
                    JOIN products as p ON li.product_id=p.product_id
                    GROUP BY customer_id_b, o.order_id
                    ) AS i
            ON co.customer_id=i.customer_id_b
            GROUP BY co.customer_name,co.customer_id;

                   """
result2=cursor.execute(query2).fetchall()
print(result2)
conn.close()
#-----Task 3-----------------------------------------------------------------
with sqlite3.connect("../db/lesson.db") as conn:
    try:
        cursor=conn.cursor()
        conn.execute("PRAGMA foreign_keys = 1")
        customer_id=cursor.execute("SELECT customer_id  FROM customers WHERE customer_name='Perez and Sons';").fetchone()[0]
        employee_id=cursor.execute("SELECT employee_id FROM employees WHERE  first_name='Miranda' AND last_name='Harris' ;").fetchone()[0]
        least_expensive_product_rows=cursor.execute("SELECT product_id FROM products ORDER BY price ASC LIMIT 5;").fetchall()
        least_expensive_product_ids=[row[0] for row in least_expensive_product_rows]
        cursor.execute("INSERT INTO orders (customer_id,employee_id) VALUES (?,?);",(customer_id,employee_id))
        order_id=cursor.lastrowid
        for id in least_expensive_product_ids:
            cursor.execute("INSERT INTO line_items (order_id,product_id,quantity) VALUES (?,?,?);",(order_id,id,10))
        conn.commit()

        order_items=cursor.execute("SELECT order_id,li.line_item_id,li.quantity,p.product_name FROM line_items AS li JOIN products as p ON li.product_id=p.product_id WHERE order_id=? ",(order_id,)).fetchall()
        print(order_items)
        
    except sqlite3.Error as e:
        print(f"Database error:{e}")
        conn.rollback()
conn.close()

#-------Task 4 --------------------------------------------------------------------------
with sqlite3.connect("../db/lesson.db") as conn:
    cursor=conn.cursor()
    best_employees=cursor.execute("SELECT e.employee_id,(e.first_name || ' ' || e.last_name) AS employee_name,COUNT(o.order_id) AS order_count FROM employees AS e JOIN orders AS o ON e.employee_id=o.employee_id GROUP BY e.employee_id HAVING COUNT(o.order_id) > 5 ").fetchall()
    print(best_employees)
