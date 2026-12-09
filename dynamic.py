import os
from dotenv import load_dotenv
import mysql.connector
from flask import Flask, render_template, request, redirect, url_for, abort

load_dotenv()
app = Flask(__name__)

MESSAGES = {
    "added": "Battle added",
    "updated": "Battle updated",
    "deleted": "Battle deleted",
    "blocked": "Can't delete: players are recorded in this battle. Remove them first.",
    "joined": "Player added to battle",
}

def get_conn():
    return mysql.connector.connect(
        host=os.getenv("SQL_HOST"),
        user=os.getenv("SQL_USER"),
        password=os.getenv("SQL_PWD"),
        database=os.getenv("SQL_DB"))

def get_leaders(cursor):
    cursor.execute("SELECT username FROM Leaders")
    return [r[0] for r in cursor.fetchall()]

# READ (and CREATE, when the form's GET variables are present)
@app.route("/")
def battles():
    conn = get_conn()
    cursor = conn.cursor()
    message = MESSAGES.get(request.args.get("msg"), "")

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
            return redirect(url_for("battles", msg="added"))
        except mysql.connector.Error as e:
            message = "Could not add battle: " + str(e)

    cursor.execute("SELECT battle_id, leader_username, battle_date, map, rally "
                   "FROM Battles ORDER BY battle_id")
    rows = cursor.fetchall()
    leaders = get_leaders(cursor)
    cursor.close()
    conn.close()
    return render_template("battles.html", rows=rows, leaders=leaders, message=message)

# UPDATE
@app.route("/edit/<int:battle_id>", methods=["GET", "POST"])
def edit(battle_id):
    conn = get_conn()
    cursor = conn.cursor()
    message = ""

    if request.method == "POST":
        try:
            cursor.execute(
                "UPDATE Battles SET leader_username = %s, battle_date = %s, "
                "map = %s, rally = %s WHERE battle_id = %s",
                (request.form["leader"], request.form["battle_date"],
                 request.form["map"], request.form["rally"], battle_id))
            conn.commit()
            cursor.close()
            conn.close()
            return redirect(url_for("battles", msg="updated"))
        except mysql.connector.Error as e:
            message = "Could not update battle: " + str(e)

    cursor.execute("SELECT battle_id, leader_username, battle_date, map, rally "
                   "FROM Battles WHERE battle_id = %s", (battle_id,))
    row = cursor.fetchone()
    if row is None:
        cursor.close()
        conn.close()
        abort(404)
    leaders = get_leaders(cursor)
    cursor.close()
    conn.close()
    return render_template("edit.html", row=row, leaders=leaders, message=message)

# DELETE
@app.route("/delete/<int:battle_id>", methods=["POST"])
def delete(battle_id):
    conn = get_conn()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM Battles WHERE battle_id = %s", (battle_id,))
        conn.commit()
        msg = "deleted"
    except mysql.connector.Error:
        msg = "blocked"
    cursor.close()
    conn.close()
    return redirect(url_for("battles", msg=msg))

@app.route("/players")
def players():
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("SELECT username, timezone, playerrank FROM Players ORDER BY username")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("players.html", rows=rows)

def add_to_battle(cursor, conn, battle_id, username, kills, deaths):
    """Insert a bridge-table row. Returns an error message, or None on success."""
    try:
        cursor.execute(
            "INSERT INTO BattleLbs (battle_id, username, kills, deaths) "
            "VALUES (%s, %s, %s, %s)", (battle_id, username, kills, deaths))
        conn.commit()
        return None
    except mysql.connector.IntegrityError as e:
        if e.errno == 1062:
            return "That player is already recorded in that battle."
        return "Could not add: " + str(e)
    except mysql.connector.Error as e:
        return "Could not add: " + str(e)

@app.route("/player/<username>", methods=["GET", "POST"])
def player(username):
    conn = get_conn()
    cursor = conn.cursor()
    message = MESSAGES.get(request.args.get("msg"), "")

    if request.method == "POST":
        error = add_to_battle(cursor, conn, request.form["battle_id"], username,
                              request.form["kills"], request.form["deaths"])
        if error is None:
            cursor.close()
            conn.close()
            return redirect(url_for("player", username=username, msg="joined"))
        message = error

    cursor.execute("SELECT username, timezone, playerrank FROM Players WHERE username = %s",
                   (username,))
    who = cursor.fetchone()
    if who is None:
        cursor.close()
        conn.close()
        abort(404)
    cursor.execute(
        "SELECT b.battle_id, b.battle_date, b.map, l.kills, l.deaths "
        "FROM BattleLbs l JOIN Battles b ON l.battle_id = b.battle_id "
        "WHERE l.username = %s ORDER BY b.battle_id", (username,))
    rows = cursor.fetchall()
    cursor.execute("SELECT battle_id, battle_date, map FROM Battles ORDER BY battle_id")
    all_battles = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("player.html", who=who, rows=rows,
                           all_battles=all_battles, message=message)

@app.route("/battle/<int:battle_id>", methods=["GET", "POST"])
def battle(battle_id):
    conn = get_conn()
    cursor = conn.cursor()
    message = MESSAGES.get(request.args.get("msg"), "")

    if request.method == "POST":
        error = add_to_battle(cursor, conn, battle_id, request.form["username"],
                              request.form["kills"], request.form["deaths"])
        if error is None:
            cursor.close()
            conn.close()
            return redirect(url_for("battle", battle_id=battle_id, msg="joined"))
        message = error

    cursor.execute("SELECT battle_id, leader_username, battle_date, map, rally "
                   "FROM Battles WHERE battle_id = %s", (battle_id,))
    info = cursor.fetchone()
    if info is None:
        cursor.close()
        conn.close()
        abort(404)
    cursor.execute(
        "SELECT p.username, p.playerrank, l.kills, l.deaths "
        "FROM BattleLbs l JOIN Players p ON l.username = p.username "
        "WHERE l.battle_id = %s ORDER BY p.username", (battle_id,))
    rows = cursor.fetchall()
    cursor.execute("SELECT username FROM Players ORDER BY username")
    all_players = [r[0] for r in cursor.fetchall()]
    cursor.close()
    conn.close()
    return render_template("battle.html", info=info, rows=rows,
                           all_players=all_players, message=message)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
