📚 STUDENTS RECORD MANAGEMENT SYSTEM

A simple GUI-based Python application to manage student details with full database support.

✅ Features:

✔ Add new students
✔ Update student details
✔ Delete records
✔ Search by name/course/city
✔ Export all records to Excel (students.xlsx)
✔ User login authentication
✔ PostgreSQL database
✔ Clean and simple Tkinter UI

🛠️ TECHNOLOGIES USED:
Component ➡️ Technology
Programming Language : Python
GUI Framework : Tkinter
Database : PostgreSQL
Libraries : psycopg2, openpyxl

📌 REQUIREMENTS:

Install dependencies:

pip install psycopg2
pip install openpyxl

✅ Database Setup
1️.Create PostgreSQL Database
CREATE DATABASE studentdb;

2️.Create Required Tables
CREATE TABLE students(
student_id SERIAL PRIMARY KEY,
name VARCHAR(100),
course VARCHAR(100),
contact VARCHAR(20),
city VARCHAR(50)
);

CREATE TABLE users(
user_id SERIAL PRIMARY KEY,
username VARCHAR(50) UNIQUE,
password VARCHAR(50)
);

INSERT INTO users(username,password) VALUES ('admin','1234');

▶️ How to Run:
python app.py

🔺First you will see Login window
🔺Use: Username: admin — Password: 1234
🔺After login → Main management window opens

📤 Export to Excel
Click Export to Excel after that a file named students.xlsx will be created in your project folder.

📸 SCREENSHOTS:

### 🔐 Login Window

![Login](screenshots/login.png)

### 🏫 Dashboard

![Dashboard](screenshots/dashboard.png)

### 📤 Exported Excel File

![Excel Export](screenshots/export_excel.png)

📁 PROJECT STRUCTURE

student_management/
│── app.py → Main GUI application
│── database.py → Database connection & queries
│── students.xlsx → Exported Excel file
│── screenshots/ → Images for README
│── README.md

👤 AUTHOR:
bhuwaneshwary wagh  
Computer Science Student
