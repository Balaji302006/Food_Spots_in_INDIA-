from mysql_connection import MySQLConnection

def setup_mysql():
    conn = MySQLConnection()
    if conn.connect():
        try:
            with open("mysql_setup.sql", "r") as f:
                sql = f.read()

            # Split by semicolon and execute each statement
            statements = [stmt.strip() for stmt in sql.split(";") if stmt.strip()]

            for statement in statements:
                if statement:
                    print(f"Executing: {statement[:50]}...")
                    result = conn.execute_query(statement)
                    if result is None:
                        print(f"Failed to execute: {statement[:50]}")
                    else:
                        print("Success")

            print("MySQL setup completed successfully!")
        except Exception as e:
            print(f"Error during setup: {e}")
        finally:
            conn.disconnect()
    else:
        print("Failed to connect to MySQL. Please ensure MySQL server is running.")

if __name__ == "__main__":
    setup_mysql()