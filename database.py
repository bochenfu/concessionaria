import mysql.connector
from mysql.connector import Error


def get_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            port=3306,
            user="root",
            password="",
            database="concessionaria_db"
        )
        return conn

    except Error as e:
        print("Errore di connessione:", e)
        raise