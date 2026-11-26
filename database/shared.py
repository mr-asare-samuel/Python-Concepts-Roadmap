import psycopg
from psycopg.rows import dict_row


conn = psycopg.connect(
        host="localhost",
        port=5432,
        dbname="Study_db",
        user="postgres",
        password="Asare56743",
        row_factory=dict_row
    )