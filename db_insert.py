
import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        port=3006,
        user="root",
        password="1234",
        database="doctors_spot"
    )

    cursor = conn.cursor()

    query = """
    INSERT INTO students (id, name, course, city)
    VALUES (%s, %s, %s, %s)
    """

    students = [
        (1, "Amit Patil", "BTech", "Pune"),
        (2, "Priya Sharma", "BCA", "Mumbai"),
        (3, "Akash Shingare", "BTech", "Sangli")
    ]

    cursor.executemany(query, students)
    conn.commit()

    print(cursor.rowcount, "records inserted successfully")

    cursor.close()
    conn.close()

except mysql.connector.Error as error:
    print("Database Error:", error)
