import mysql.connector
from mysql.connector import Error

class Database:
    def __init__(self):
        self.config = {
            'host': 'localhost',
            'user': 'root',
            'password': 'root',
            'database': 'family_expense_tracker'
        }

    def get_connection(self):
        try:
            conn = mysql.connector.connect(**self.config)
            return conn
        except Error as e:
            print(f"Error connecting to MySQL: {e}")
            # If database doesn't exist, try connecting without it to create it
            try:
                temp_config = self.config.copy()
                del temp_config['database']
                conn = mysql.connector.connect(**temp_config)
                cursor = conn.cursor()
                cursor.execute(f"CREATE DATABASE IF NOT EXISTS {self.config['database']}")
                conn.commit()
                cursor.close()
                conn.close()
                # Now try connecting again with the database
                return mysql.connector.connect(**self.config)
            except Error as e2:
                print(f"Failed to create database: {e2}")
                return None

    def execute_query(self, query, params=None):
        conn = self.get_connection()
        if conn:
            cursor = conn.cursor(dictionary=True)
            try:
                cursor.execute(query, params or ())
                if query.strip().upper().startswith("SELECT"):
                    result = cursor.fetchall()
                else:
                    conn.commit()
                    result = cursor.rowcount
                cursor.close()
                conn.close()
                return result
            except Error as e:
                print(f"Query error: {e}")
                if conn.is_connected():
                    cursor.close()
                    conn.close()
                return None
        return None

db = Database()
