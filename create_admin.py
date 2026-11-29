# Program Name: City Survey - Create First Admin Account

import mysql.connector
from getpass import getpass
from dotenv import load_dotenv
from werkzeug.security import generate_password_hash
import os

# Load database configuration
load_dotenv()

connection = None
cursor = None

try:
    # Collect admin details
    full_name = input("Enter Admin Name: ").strip()
    email = input("Enter Admin Email: ").strip().lower()

    password = getpass("Create Admin Password: ")
    confirm_password = getpass("Confirm Admin Password: ")

    # Validate input
    if not full_name or not email or not password:
        print("Error: All fields are required.")

    elif len(password) < 8:
        print("Error: Password must contain at least 8 characters.")

    elif password != confirm_password:
        print("Error: Passwords do not match.")

    else:
        # Hash password
        hashed_password = generate_password_hash(password)

        # Connect to MySQL
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME"),
            port=int(os.getenv("DB_PORT", 3306))
        )

        cursor = connection.cursor()

        # Check whether email already exists
        cursor.execute(
            "SELECT user_id FROM users WHERE email = %s",
            (email,)
        )

        existing_user = cursor.fetchone()

        if existing_user:
            print("Error: This email is already registered.")
        else:
            # Create Admin account
            query = """
                INSERT INTO users (full_name, email, password, role)
                VALUES (%s, %s, %s, %s)
            """

            cursor.execute(
                query,
                (full_name, email, hashed_password, "admin")
            )

            connection.commit()

            print("\nAdmin account created successfully!")
            print("Admin Email:", email)

except mysql.connector.Error as error:
    print("Database Error:", error)

finally:
    if cursor:
        cursor.close()

    if connection and connection.is_connected():
        connection.close()
