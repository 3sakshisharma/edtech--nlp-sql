import sqlite3

conn = sqlite3.connect("edtech.db")
cursor = conn.cursor()

# Tables
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    grade TEXT,
    created_at TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS courses (
    id INTEGER PRIMARY KEY,
    name TEXT,
    category TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS enrollments (
    id INTEGER PRIMARY KEY,
    student_id INTEGER,
    course_id INTEGER,
    enrolled_at TEXT
)
""")

# Seed Data
students = [
(1,"Amit","A","2024-01-01"),
(2,"Riya","B","2024-01-02"),
(3,"Rahul","A","2024-01-03"),
(4,"Sneha","C","2024-01-04"),
(5,"Karan","B","2024-01-05"),
(6,"Anjali","A","2024-01-06"),
(7,"Vikas","C","2024-01-07"),
(8,"Neha","B","2024-01-08"),
(9,"Arjun","A","2024-01-09"),
(10,"Pooja","B","2024-01-10")
]

courses = [
(1,"Python Basics","Programming"),
(2,"Data Science","AI"),
(3,"Machine Learning","AI"),
(4,"Web Development","Programming"),
(5,"SQL Mastery","Database")
]

enrollments = [
(1,1,1,"2024-02-01"), (2,2,1,"2024-03-01"),
(3,3,2,"2024-02-15"), (4,4,3,"2024-03-20"),
(5,5,4,"2024-01-25"), (6,6,5,"2024-02-10"),
(7,7,1,"2024-02-05"), (8,8,2,"2024-03-12"),
(9,9,3,"2024-04-01"), (10,10,4,"2024-02-18"),
(11,1,2,"2024-03-01"), (12,2,3,"2024-02-22"),
(13,3,4,"2024-01-30"), (14,4,5,"2024-03-05"),
(15,5,1,"2024-02-14"), (16,6,2,"2024-03-11"),
(17,7,3,"2024-02-28"), (18,8,4,"2024-01-19"),
(19,9,5,"2024-03-25"), (20,10,1,"2024-02-09")
]

cursor.executemany("INSERT OR IGNORE INTO students VALUES (?,?,?,?)", students)
cursor.executemany("INSERT OR IGNORE INTO courses VALUES (?,?,?)", courses)
cursor.executemany("INSERT OR IGNORE INTO enrollments VALUES (?,?,?,?)", enrollments)

conn.commit()
conn.close()

print("Database created & seeded ✅")