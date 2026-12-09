from database import get_connection

try:
    connection = get_connection()
    print("Connection successful!")

    connection.close()

except Exception as e:
    print(f"Connection failed: {e}")