import os
import pymysql
from dotenv import load_dotenv

# Load .env variables
load_dotenv()

# Read credentials from environment
db_user = os.getenv("DB_USER")
db_password = os.getenv("DB_PASSWORD")
db_host = os.getenv("DB_HOST", "localhost")
db_name = os.getenv("DB_NAME")

try:
    # Connect to MySQL
    connection = pymysql.connect(
        host=db_host,
        user=db_user,
        password=db_password,
        database=db_name
    )

    print("✅ Connection successful!")

    # Optional: test a query
    with connection.cursor() as cursor:
        cursor.execute("SHOW TABLES;")
        tables = cursor.fetchall()
        print("Tables in the database:", tables)

except pymysql.MySQLError as e:
    print("❌ Connection failed!")
    print(e)

finally:
    if 'connection' in locals():
        connection.close()
