
import mysql.connector

# Database connection
con = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="0683",
    database="student_db"
)

cur = con.cursor()

# Add student
def add_student():
    sid = int(input("Enter Student ID: "))
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course: ")
    email = input("Enter Email: ")
    marks = float(input("Enter Marks: "))

    query = """
    INSERT INTO students
    VALUES (%s, %s, %s, %s, %s, %s)
    """
    values = (sid, name, age, course, email, marks)

    cur.execute(query, values)
    con.commit()
    print("Student added successfully!")


# View all students
def view_students():
    cur.execute("SELECT * FROM students")
    records = cur.fetchall()

    for student in records:
        print(student)


# Search student
def search_student():
    sid = int(input("Enter Student ID: "))

    cur.execute(
        "SELECT * FROM students WHERE student_id=%s",
        (sid,)
    )
    student = cur.fetchone()

    if student:
        print(student)
    else:
        print("Student not found!")


# Update student
def update_student():
    sid = int(input("Enter Student ID: "))

    name = input("Enter New Name: ")
    age = int(input("Enter New Age: "))
    course = input("Enter New Course: ")
    email = input("Enter New Email: ")
    marks = float(input("Enter New Marks: "))

    query = """
    UPDATE students
    SET name=%s, age=%s, course=%s,
        email=%s, marks=%s
    WHERE student_id=%s
    """

    values = (name, age, course, email, marks, sid)

    cur.execute(query, values)
    con.commit()

    if cur.rowcount > 0:
        print("Student updated successfully!")
    else:
        print("Student not found or no changes made.")


# Delete student
def delete_student():
    sid = int(input("Enter Student ID: "))

    cur.execute(
        "DELETE FROM students WHERE student_id=%s",
        (sid,)
    )
    con.commit()

    if cur.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found!")


# Main menu
while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    try:
        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            print("Thank you!")
            break

        else:
            print("Invalid choice!")

    except (ValueError, mysql.connector.Error) as e:
        con.rollback()
        print("Error:", e)

cur.close()
con.close()
