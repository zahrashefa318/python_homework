import sqlite3
with sqlite3.connect("../db/school.db") as conn:
    cursor=conn.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS Students
                                                        (student_id INTEGER PRIMARY KEY,
                                                          student_name TEXT NOT NULL,
                                                          age INTEGER ,
                                                          major TEXT)""")
    cursor.execute("""CREATE TABLE IF NOT EXISTS Courses(
                                                        course_id INTEGER PRIMARY KEY,
                                                        course_name TEXT NOT NULL UNIQUE,
                                                        teacher_name TEXT)""")
    cursor.execute("""CREATE TABLE IF NOT EXISTS Enrollment(
                                                        enrollment_id INTEGER PRIMARY KEY,
                                                        student_id INTEGER,
                                                        course_id INTEGER,
                                                        FOREIGN KEY (student_id) REFERENCES Students (student_id),
                                                        FOREIGN KEY (course_id) REFERENCES Courses (course_id))""")
    print("Tables created successfully")