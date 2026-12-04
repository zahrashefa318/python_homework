
import sqlite3

#--------Task 3 ---------------------------------------------------------------
def populate_publishers(name,cursor):
    try:
        cursor.execute("INSERT INTO publishers (publisher_name) VALUES(?)",(name,))
    except sqlite3.IntegrityError :
        print(f"A publisher in the name of {name} is already present")

def populate_magazines(name,cursor,publisher_name):
    try:
        cursor.execute("SELECT * FROM publishers WHERE publisher_name=?",(publisher_name,))
        publisher_id=cursor.fetchone()
        if publisher_id:
            publisher_id=publisher_id[0]
        else:
            print(f"No publisher id for {publisher_name}")
            return
        cursor.execute("INSERT INTO magazines(magazine_name,publisher_id) VALUES (?,?)",(name,publisher_id))
    except sqlite3.IntegrityError:
        print(f"A magazine in the name of {name} is already present") 
    except sqlite3.Error as e:
        print(f"Database error:{e}")

def populate_subscibers(cursor,name,address):
    try:
        repeated_subscriber=cursor.execute("SELECT * FROM subscribers WHERE subscriber_name=? AND subscriber_address=? ",(name,address))
        repeated_subscriber=repeated_subscriber.fetchone()
        if repeated_subscriber:
            print(f"Same name and address are present for:{name},{address}")
            return
        else:
            cursor.execute("INSERT INTO subscribers(subscriber_name, subscriber_address) VALUES (?,?)",(name,address))
    except sqlite3.Error as e:
        print(f"Database error:{e}")

def populate_subscription(cursor,sub_name,mag_name,expiry_date):
    try:
        cursor.execute("SELECT subscriber_id FROM subscribers WHERE subscriber_name=?",(sub_name,))
        sub=cursor.fetchone()
        if sub is not None:
            sub_id=sub[0]
        else:
            print(f"Subscriber ID not found for : {sub_name}")
            return
        cursor.execute("SELECT magazine_id FROM magazines WHERE magazine_name =?",(mag_name,))
        mag=cursor.fetchone()
        if mag is not None:
            mag_id=mag[0]
        else:
            print(f"Magazine ID not found for : {mag_name}")
            return
        repeated_sub=cursor.execute("SELECT * FROM subscription WHERE subscriber_id = ? AND magazine_id =?",(sub_id,mag_id))
        repeated_sub=repeated_sub.fetchone()
        if repeated_sub:
            print(f"The same subscriber is already present to the same magazine : {sub_name} ,{mag_name}")
            return
        else:
            cursor.execute("INSERT INTO subscription (subscriber_id,magazine_id,expiration_date) VALUES (?,?,?)",(sub_id,mag_id,expiry_date))
    except sqlite3.Error as e:
        print(f"Database error: {e}")

publishers = ["Penguin Random House", "HarperCollins", "Oxford University Press"]
magazines = [
    ("Science Weekly", "Penguin Random House"),
    ("Tech Today", "HarperCollins"),
    ("Education World", "Oxford University Press")
]
subscribers = [
    ("Sara", "New York"),
    ("Ali", "Connecticut"),
    ("Mary", "Boston")
]
subscriptions = [
    ("Sara", "Science Weekly","2027-06-15"),
    ("Ali", "Tech Today","2027-09-20"),
    ("Mary", "Education World","2028-01-10")
]
#-------------Task 1------------------------------------------------
try:
    with sqlite3.connect("../db/magazines.db") as conn:
        cursor=conn.cursor()
        cursor.execute("PRAGMA foreign_keys = 1")
#----------------Task 2----------------------------------------------------
        cursor.execute("""CREATE TABLE IF NOT EXISTS publishers(
                                                                publisher_id INTEGER PRIMARY KEY,
                                                                publisher_name TEXT UNIQUE NOT NULL)""")
        cursor.execute("""CREATE TABLE IF NOT EXISTS magazines(
                                                                magazine_id INTEGER PRIMARY KEY,
                                                                magazine_name TEXT UNIQUE NOT NULL,
                                                                publisher_id INTEGER,
                                                                FOREIGN KEY (publisher_id) REFERENCES publishers(publisher_id))""")
        cursor.execute("""CREATE TABLE IF NOT EXISTS subscribers(
                                                                subscriber_id INTEGER PRIMARY KEY,
                                                                subscriber_name TEXT NOT NULL,
                                                                subscriber_address TEXT NOT NULL)""")
        cursor.execute("""CREATE TABLE IF NOT EXISTS subscription(
                                                                subscription_id INTEGER PRIMARY KEY,
                                                                expiration_date TEXT NOT NULL,
                                                                subscriber_id INTEGER,
                                                                magazine_id INTEGER,
                                                                FOREIGN KEY (subscriber_id) REFERENCES subscribers (subscriber_id),
                                                                FOREIGN KEY (magazine_id) REFERENCES magazines (magazine_id))""")        

        for i in range(3):
            populate_publishers(publishers[i],cursor)
            populate_magazines(magazines[i][0],cursor,magazines[i][1])
            populate_subscibers(cursor,subscribers[i][0],subscribers[i][1])
            populate_subscription(cursor,subscriptions[i][0],subscriptions[i][1],subscriptions[i][2])
        conn.commit()
#--------Task 4-----------------------------------------------------------------------
        subscribers=cursor.execute("SELECT * FROM subscribers").fetchall()
        magazines=cursor.execute("SELECT * FROM magazines ORDER BY magazine_name").fetchall()
        mag_result=cursor.execute("SELECT magazine_name, publisher_name FROM magazines JOIN publishers ON magazines.publisher_id=publishers.publisher_id WHERE publishers.publisher_id=1").fetchall()
        print(subscribers)
        print(magazines)
        print(mag_result)
        
except sqlite3.Error as e:
    print(f"An error occurred: {e}")


conn.close()

