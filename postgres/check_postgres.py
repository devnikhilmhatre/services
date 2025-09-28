#!/usr/bin/env python3

import psycopg2

def check_postgres():
    try:
        conn = psycopg2.connect(
            host="localhost",
            port=5432,
            database="test",
            user="test",
            password="test",
            connect_timeout=3
        )
        conn.close()
        print("SUCCESS")
    except Exception as e:
        print("FAILED")

if __name__ == "__main__":
    check_postgres()