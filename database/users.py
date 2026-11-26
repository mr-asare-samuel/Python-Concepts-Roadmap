from shared import conn

try:
    
    # Create users table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS IF NOT EXISTS users (
            id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            email TEXT UNIQUE NOT NULL,
            address TEXT,
            username TEXT,
            active BOOLEAN NOT NULL DEFAULT TRUE
        )
    """)

    # Add age column
    conn.execute("""
        ALTER TABLE users
        ADD COLUMN IF NOT EXISTS age INTEGER
        CHECK (age >= 0)
    """)

    # Add created_at column
    conn.execute("""
        ALTER TABLE users
        ADD COLUMN IF NOT EXISTS created_at
        TIMESTAMPTZ NOT NULL DEFAULT now()
    """)

    # Insert one user
    # conn.execute(
    #     """
    #     INSERT INTO users (email, address, username, age)
    #     VALUES (%s, %s, %s, %s)
    #     """,
    #     ('test@gmail.com', 'high street road', 'johndoe', 35)
    # )

    # Bulk insert
    users = [
        ('janedoe@gmail.com', 'main street road', 'janedoe', 28),
        ('michael@gmail.com', 'accra central', 'michael23', 24),
        ('sarah@gmail.com', 'spintex road', 'sarahj', 31),
        ('david@gmail.com', 'east legon', 'davidk', 27),
        ('emily@gmail.com', 'high street road', 'emilyrose', 22),
        ('kwame@gmail.com', 'tema community 5', 'kwame99', 35),
        ('ama@gmail.com', 'madina road', 'amaofficial', 29),
        ('richard@gmail.com', 'osu oxford street', 'richardb', 40),
        ('grace@gmail.com', 'dansoman road', 'gracek', 26)
    ]

    # with conn.cursor() as cur:
    #     cur.executemany(
    #         """
    #         INSERT INTO users (email, address, username, age)
    #         VALUES (%s, %s, %s, %s)
    #         """,
    #         users
    #     )

    # Fetch all users
    rows = conn.execute(
        "SELECT * FROM users"
    ).fetchall()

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
