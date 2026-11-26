from shared import conn

try:
    # create employee profile table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS employee_profile (
        id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
        user_id INTEGER,
        role TEXT NOT NULL,
        department TEXT NOT NULL,
        created_at DATE,
        is_active BOOLEAN DEFAULT TRUE,
        FOREIGN KEY (user_id) REFERENCES users(id));
    """)

     # Insert employee
    # conn.execute("""
    #     INSERT INTO employee_profile
    #     (user_id, role, department, created_at, is_active)
    #     VALUES (%s, %s, %s, CURRENT_DATE, TRUE)
    # """, (1, 'Frontend Developer', 'Engineering'))


    rows = conn.execute("""
    SELECT * FROM employee_profile
    """).fetchall()

    # Display results
    for row in rows:
        print(row)

    # Save changes
    conn.commit()


except Exception as e:
    print("Database error:", e)

    if 'conn' in locals():
        conn.rollback()

finally:
    if 'conn' in locals():
        conn.close()

