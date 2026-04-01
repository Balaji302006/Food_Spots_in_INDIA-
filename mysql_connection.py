import mysql.connector
from mysql.connector import Error

class MySQLConnection:
    def __init__(self, host='localhost', user='root', password='password', database='eatzy_db'):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.connection = None

    def connect(self):
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            if self.connection.is_connected():
                print("Connected to MySQL database")
                return True
        except Error as e:
            print(f"Error connecting to MySQL: {e}")
            return False

    def disconnect(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("Disconnected from MySQL database")

    def execute_query(self, query, params=None):
        if not self.connection:
            print("No connection to MySQL")
            return None
        try:
            cursor = self.connection.cursor()
            cursor.execute(query, params)
            result = cursor.fetchall()
            self.connection.commit()
            cursor.close()
            return result
        except Error as e:
            print(f"Error executing query: {e}")
            return None

    def test_connection(self):
        return self.execute_query("SELECT 1") is not None