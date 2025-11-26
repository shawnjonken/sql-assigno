import mysql.connector

#connect to mysql server

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Bygrace254$",
)

#create cursor object
cursor =conn.cursor()

#create a new database

database_name="SalesDB"
cursor.execute(f"CREATE DATABASE IF NOT EXISTS {database_name}")

print (f"database'{database_name}' created successfully!")

#close connection
cursor.close()
conn.close()