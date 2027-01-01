"""Student Management System - BCA project (Python + SQLite)."""
import sqlite3

DB = "students.db"

def connect():
    conn = sqlite3.connect(DB)
    conn.execute("""CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL, roll_no TEXT UNIQUE NOT NULL,
        course TEXT NOT NULL, semester INTEGER NOT NULL,
        email TEXT, marks REAL DEFAULT 0)""")
    return conn

def add_student(conn, name, roll_no, course, semester, email="", marks=0):
    conn.execute("INSERT INTO students(name,roll_no,course,semester,email,marks) VALUES(?,?,?,?,?,?)",
                 (name, roll_no, course, semester, email, marks)); conn.commit()

def list_students(conn):
    return conn.execute("SELECT id,name,roll_no,course,semester,email,marks FROM students ORDER BY id").fetchall()

def search_students(conn, keyword):
    q = f"%{keyword}%"
    return conn.execute("SELECT id,name,roll_no,course,semester,email,marks FROM students WHERE name LIKE ? OR roll_no LIKE ?", (q, q)).fetchall()

def update_marks(conn, roll_no, marks):
    cur = conn.execute("UPDATE students SET marks=? WHERE roll_no=?", (marks, roll_no)); conn.commit(); return cur.rowcount

def delete_student(conn, roll_no):
    cur = conn.execute("DELETE FROM students WHERE roll_no=?", (roll_no,)); conn.commit(); return cur.rowcount

def show(rows):
    if not rows: print("No students found."); return
    for r in rows: print(f"ID:{r[0]} | {r[1]} | Roll:{r[2]} | {r[3]} Sem {r[4]} | {r[5]} | Marks:{r[6]}")

def main():
    conn = connect()
    while True:
        print("\n1 Add  2 List  3 Search  4 Update marks  5 Delete  6 Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            add_student(conn, input("Name: "), input("Roll no: "), input("Course: "),
                        int(input("Semester: ")), input("Email: "), float(input("Marks: ") or 0)); print("Added.")
        elif choice == "2": show(list_students(conn))
        elif choice == "3": show(search_students(conn, input("Search name/roll: ")))
        elif choice == "4": print("Updated." if update_marks(conn, input("Roll no: "), float(input("Marks: "))) else "Not found.")
        elif choice == "5": print("Deleted." if delete_student(conn, input("Roll no: ")) else "Not found.")
        elif choice == "6": break
        else: print("Invalid choice.")
    conn.close()

if __name__ == "__main__":
    main()
