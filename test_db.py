
# Program Name: City Survey - MySQL Connection Test

import mysql.connector
from getpass import getpass

try:
    password = getpass("Enter MySQL root password: ")

    connection = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password=password,
        database="city_survey_db",
        port=3306
    )

    if connection.is_connected():
        print("MySQL connection successful!")
        print("Connected Database: city_survey_db")

    connection.close()

except mysql.connector.Error as error:
    print("MySQL Connection Failed!")
    print("Error:", error)
