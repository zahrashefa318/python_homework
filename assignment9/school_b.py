import sqlite3

def add_student(cursor, name, age, major):
    try:
        cursor.execute("INSERT INTO Students (student_name, age, major) VALUES (?,?,?)", (name, age, major))
    except sqlite3.IntegrityError:
        print(f"{name} is already in the database.")

def add_course(cursor, name, instructor):
    try:
        cursor.execute("INSERT INTO Courses (course_name, teacher_name) VALUES (?,?)", (name, instructor))
    except sqlite3.IntegrityError:
        print(f"{name} is already in the database.")

with sqlite3.connect("../db/school.db") as conn:
    conn.execute("PRAGMA foreign_keys = 1") # This turns on the foreign key constraint
    cursor = conn.cursor()

    # Insert sample data into tables

    add_student(cursor, 'Jasmine', 20, 'Computer Science')  
    add_student(cursor, 'Pratik', 22, 'History')
    add_student(cursor, 'Carlos', 19, 'Biology')
    add_course(cursor, 'Math 101', 'Dr. Sanchez')
    add_course(cursor, 'English 101', 'Ms. Jones')
    add_course(cursor, 'Chemistry 101', 'Dr. Lee')

    conn.commit() 
    # If the with block ends without an exception, the with statement commits the transaction for you.
    # If an exception occurs, the transaction is rolled back.  The with statement does not close the connection.
    print("Sample data inserted successfully.")
    cursor.execute("SELECT * FROM Students WHERE student_name = 'Jasmine'")
    result = cursor.fetchall()
    for row in result:
        print(row)

def enroll_student(cursor, student, course):
    cursor.execute("SELECT * FROM Students WHERE student_name = ?", (student,)) # For a tuple with one element, you need to include the comma
    results = cursor.fetchall()
    if len(results) > 0:
        student_id = results[0][0]
    else:
        print(f"There was no student named {student}.")
        return
    cursor.execute("SELECT * FROM Courses WHERE course_name = ?", (course,))
    results = cursor.fetchall()
    if len(results) > 0:
        course_id = results[0][0]
    else:
        print(f"There was no course named {course}.")
        return
    cursor.execute("INSERT INTO Enrollment (student_id, course_id) VALUES (?, ?)", (student_id, course_id))

enroll_student(cursor, "Jasmine", "Math 101")
enroll_student(cursor, "Jasmine", "Chemistry 101")
enroll_student(cursor, "Pratik", "Math 101")
enroll_student(cursor, "Pratik", "English 101")
enroll_student(cursor, "Carlos", "English 101")
conn.commit() # more writes, so we have to commit to make them final!

result=cursor.execute("SELECT student_name,course_name FROM Students JOIN Enrollment ON Students.student_id=Enrollment.student_id JOIN Courses ON Enrollment.course_id=Courses.course_id")
for row in result:
    print(row)