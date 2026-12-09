import os
from dotenv import load_dotenv
import mysql.connector

load_dotenv()

conn = mysql.connector.connect(
	host=os.getenv("SQL_HOST"),
	user=os.getenv("SQL_USER"),
	password=os.getenv("SQL_PWD"),
	database=os.getenv("SQL_DB"))

print("Connected")

def display():
	cursor = conn.cursor()
	cursor.execute("SELECT * FROM Players")
	for row in cursor.fetchall():
		print(row)

def insert():
	username = input("Username: ")
	timezone = input("Timezone: ")
	company = input("Company: ")
	rank = input("Rank: ")
	cursor = conn.cursor()
	cursor.execute("INSERT INTO Players (username, timezone, company, playerrank) VALUES (%s, %s, %s, %s)", (username, timezone, company, rank))
	conn.commit()

def update():
	username = input("Username to update: ")
	rank = input("New rank: ")
	cursor = conn.cursor()
	cursor.execute("UPDATE Players SET playerrank = %s WHERE username = %s", (rank, username))
	conn.commit()
	print(cursor.rowcount,"row(s) updated")

def delete ():
	username = input("Username to delete: ")
	cursor = conn.cursor()
	cursor.execute("DELETE FROM Players WHERE username =%s", (username,))
	conn.commit()
	print(cursor.rowcount, "row(s) deleted")

while True:
	print("\n1) Display 2) Insert 3) Update 4) Delete q) Quit")
	choice = input("Choice: ")
	if choice == "1":
		display()
	elif choice == "2":
		insert()
	elif choice == "3":
		update()
	elif choice == "4":
		delete()
	elif choice == "q":
		break

conn.close()
