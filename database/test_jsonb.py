
from shared import conn
from psycopg.types.json import Jsonb

try:
    # Create table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS employee_details (
            id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            user_id INTEGER REFERENCES users(id),
            extra_data JSONB NOT NULL,
            created_at TIMESTAMPTZ DEFAULT NOW()
        )
    """)

    # Python dictionary
    employee_data = {
        "skills": [
            "Python",
            "JavaScript",
            "React",
            "PostgreSQL"
        ],
        "experience": 3,
        "remote": True,
        "salary": 5000,
        "social_media": {
            "github": "johndoe",
            "linkedin": "john-doe"
        }
    }

    # Insert JSONB data
    conn.execute("""
        INSERT INTO employee_details (user_id, extra_data)
        VALUES (%s, %s)
    """, (1, Jsonb(employee_data)))

    # Retrieve JSONB data
    rows = conn.execute("""
        SELECT * FROM employee_details
    """).fetchall()

    for row in rows:
        print(row)

    conn.commit()

except Exception as e:
    print("Database error:", e)
    conn.rollback()

finally:
    conn.close()
