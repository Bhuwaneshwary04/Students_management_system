import psycopg2
import openpyxl


def get_connection():
    return psycopg2.connect(
        dbname="studentdb",
        user="postgres",
        password="psql@123", 
        port="5432"
    )

def add_student(name, course, contact, city):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO students (name, course, contact, city) VALUES (%s, %s, %s, %s)",
                (name, course, contact, city))
    conn.commit()
    cur.close()
    conn.close()


def get_students():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM students ORDER BY student_id")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows


def delete_student(student_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM students WHERE student_id=%s", (student_id,))
    conn.commit()
    cur.close()
    conn.close()


def update_student(student_id, name, course, contact, city):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE students SET name=%s, course=%s, contact=%s, city=%s WHERE student_id=%s",
                (name, course, contact, city, student_id))
    conn.commit()
    cur.close()
    conn.close()


def search_student(keyword):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM students WHERE name ILIKE %s OR course ILIKE %s OR city ILIKE %s",
                (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%"))
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows


def export_to_excel():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM students ORDER BY student_id")
    students = cur.fetchall()
    cur.close()
    conn.close()

    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.append(["ID", "Name", "Course", "Contact", "City"])

    for s in students:
        sheet.append(s)

    workbook.save("students.xlsx")
    return True


def check_login(username, password):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
    result = cur.fetchone()
    cur.close()
    conn.close()
    return result
