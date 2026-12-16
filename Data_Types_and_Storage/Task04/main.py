import mysql.connector, requests
import sqlite3

students = [
    ("Aarav", "Math", 95), ("Sita", "Science", 88), ("Bikash", "English", 42),
    ("Anita", "Math", 76), ("Rohan", "Science", 63), ("Priya", "English", 91),
    ("Suman", "Math", 55), ("Nisha", "Science", 47), ("Kiran", "English", 82),
    ("Deepak", "Math", 69), ("Maya", "Science", 100), ("Ramesh", "English", 40),
    ("Sunita", "Math", 73), ("Anil", "Science", 58), ("Puja", "English", 85),
]


def assign_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def run(sql, values=()):
    try:
        cursor.execute(sql, values)
        conn.commit()
    except sqlite3.Error as e:
        print("Database error:", e)


def add_student(name, subject, score):
    cursor.execute("SELECT * FROM students WHERE name = ?", (name,))
    if cursor.fetchone():
        print(name, "already exists, skipped")
    else:
        run("INSERT INTO students (name, subject, score) VALUES (?, ?, ?)",
            (name, subject, score))


conn = sqlite3.connect(".\\Task04\\grades.db")
cursor = conn.cursor()
cursor.execute("DROP TABLE IF EXISTS students")
cursor.execute("""CREATE TABLE students (
    id INTEGER PRIMARY KEY, name TEXT, subject TEXT, score INTEGER, grade TEXT)""")

for name, subject, score in students:
    add_student(name, subject, score)
add_student("Sita", "Math", 70) 

cursor.execute("SELECT id, score FROM students")
for student_id, score in cursor.fetchall():
    run("UPDATE students SET grade = ? WHERE id = ?", (assign_grade(score), student_id))

run("DELETE FROM students WHERE score < 50")

cursor.execute("ALTER TABLE students ADD COLUMN passed BOOLEAN")
run("UPDATE students SET passed = (score >= 50)")

print("\nStudents per grade:")
cursor.execute("SELECT grade, COUNT(*) FROM students GROUP BY grade ORDER BY grade")
for grade, count in cursor.fetchall():
    print(grade, ":", count)
conn.commit()
conn.close()