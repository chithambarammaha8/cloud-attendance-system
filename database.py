import os
import mysql.connector

def get_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="flask_user",
        password=os.getenv("DB_PASSWORD"),
        database="cloud_attendance"
    )

    return connection