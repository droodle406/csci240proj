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

def show(query, values=()):
	cursor = conn.cursor()
	cursor.execute(query,values)
	for row in cursor.fetchall():
		print(*row, sep=" | ")

def printplayers():
	show("SELECT * FROM Players")

def printbattles():
	show("SELECT * FROM Battles")

def playerbattles():
	username = input("Username: ")
	show("""SELECT b.battle_id, b.battle_date, b.map, l.kills, l.deaths FROM BattleLbs l JOIN Battles b ON l.battle_id = b.battle_id WHERE l.username = %s""", (username,))

def battleplayers():
	battle_id = input("Battle ID: ")
	show("SELECT username, kills, deaths FROM BattleLbs WHERE Battle_id = %s", (battle_id,))

def addplayer():
	battle_id = input("Battle ID: ")
	username = input("Username: ")
	kills = input("Kills: ")
	deaths = input("Deaths: ")
	cursor = conn.cursor()
	try:
		cursor.execute(
			"INSERT INTO BattleLbs (battle_id, username, kills, deaths) VALUES (%s, %s, %s, %s)", (battle_id, username, kills, deaths))
		conn.commit()
		print("Added")
	except mysql.connector.Error as e:
		print("Could not add:", e)

def removeplayer():
	battle_id = input("Battle ID: ")
	username = input("Username: ")
	cursor = conn.cursor()
	cursor.execute("DELETE FROM BattleLbs WHERE battle_id = %s AND username = %s", (battle_id, username))
	conn.commit()
	print(cursor.rowcount, "row(s) removed.")

while True:
	print("1) Show players \n2) Show battles \n3) Show battles a player was in \n4) Show players in a battle \n5) Add player to battle \n6) Remove player from a battle \nq) Quit")
	choice = input("Choice: ")
	if choice == "1":
		printplayers()
	elif choice == "2":
		printbattles()
	elif choice == "3":
		playerbattles()
	elif choice == "4":
		battleplayers()
	elif choice == "5":
		addplayer()
	elif choice == "6":
		removeplayer()
	elif choice == "q":
		break

conn.close()