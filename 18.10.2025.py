import sqlite3

conn = sqlite3.connect('school.db')

cursor = conn.cursor()

cursor.execute("""
               CREATE TABLE IF NOT EXISTS students(
                    id INTEGER PRINARY REY,
                    name TEXT IF NOT NULL,
                    age INTEGER,
                    email TEXT
               )
               """)

conn.commit()

conn.close()



