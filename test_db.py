from backend.db import get_connection

try:
    connection = get_connection()

    if connection.is_connected():
        print("MySQL Connected Successfully!")
        print("Database: garment_shop_db")

    connection.close()

except Exception as error:
    print("Database Connection Failed!")
    print(error)