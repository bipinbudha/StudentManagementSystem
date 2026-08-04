import sqlite3

class Database:
    def __init__(self, db_name="students.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                roll INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                gender TEXT NOT NULL,
                contact TEXT NOT NULL,
                course TEXT NOT NULL
            )
        """)
        self.conn.commit()

    def add_student(self, roll, name, email, gender, contact, course):
        self.cursor.execute(
            "INSERT INTO students VALUES (?, ?, ?, ?, ?, ?)",
            (roll, name, email, gender, contact, course)
        )
        self.conn.commit()

    def fetch_all(self):
        self.cursor.execute("SELECT * FROM students")
        return self.cursor.fetchall()

    def update_student(self, roll, name, email, gender, contact, course):
        self.cursor.execute("""
            UPDATE students 
            SET name=?, email=?, gender=?, contact=?, course=?
            WHERE roll=?
        """, (name, email, gender, contact, course, roll))
        self.conn.commit()

    def delete_student(self, roll):
        self.cursor.execute("DELETE FROM students WHERE roll=?", (roll,))
        self.conn.commit()

    def search_student(self, search_by, query):
        valid_columns = {"Roll No": "roll", "Name": "name"}
        column = valid_columns.get(search_by, "name")
        
        self.cursor.execute(f"SELECT * FROM students WHERE {column} LIKE ?", (f"%{query}%",))
        return self.cursor.fetchall()

    def __del__(self):
        self.conn.close()