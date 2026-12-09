import os
from dotenv import load_dotenv
import mysql.connector
from flask import Flask, render_template, request, redirect, url_for

load_dotenv()
app = Flask(__name__)

def get_conn():
    return mysql.connector.connect(
        host=os.getenv("SQL_HOST"),
        user=os.getenv("SQL_USER"),
        password=os.getenv("SQL_PWD"),
        database=os.getenv("SQL_DB"))

@app.route("/")
def battles():
    conn = get_conn()
    cursor = conn.cursor()
    message = ""

    # If the form sent its GET variables, do the insert
    if request.args.get("leader"):
        try:
            cursor.execute(
                "INSERT INTO Battles (leader_username, battle_date, map, rally) "
                "VALUES (%s, %s, %s, %s)",
                (request.args.get("leader"), request.args.get("battle_date"),
                 request.args.get("map"), request.args.get("rally")))
            conn.commit()
            cursor.close()
            conn.close()
            return redirect(url_for("battles", added=1))
        except mysql.connector.Error as e:
            message = "Could not add battle: " + str(e)

    if request.args.get("added"):
        message = "Battle added"

    cursor.execute("SELECT battle_id, leader_username, battle_date, map, rally "
                   "FROM Battles ORDER BY battle_id")
    rows = cursor.fetchall()
    cursor.execute("SELECT username FROM Leaders")
    leaders = [r[0] for r in cursor.fetchall()]
    cursor.close()
    conn.close()
    return render_template("battles.html", rows=rows, leaders=leaders, message=message)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
