# db_connector.py
import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="trisha16veer10*",
        database="goeats_db"
    )
