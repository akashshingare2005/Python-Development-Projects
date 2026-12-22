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

    # Read data from the first table
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    print("Records fetched:", len(students))

    # Insert data into the second table
    query = """
    INSERT IGNORE INTO students_copy
    (id, name, course, city)
    VALUES (%s, %s, %s, %s)
    """

    cursor.executemany(query, students)
    conn.commit()

    print("Records inserted:", cursor.rowcount)

    # Display records from the second table
    cursor.execute("SELECT * FROM students_copy")

    print("\nData in students_copy:")

    for student in cursor.fetchall():
        print(student)

    cursor.close()
    conn.close()

    print("\nRead and insert operation completed successfully!")

except mysql.connector.Error as error:
    print("Database Error:", error)