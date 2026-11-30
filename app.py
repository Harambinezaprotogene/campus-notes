import os
import sqlite3
from flask import Flask, request, jsonify

app = Flask(__name__)
DB = "notes.db"


def get_db():
    conn = sqlite3.connect(DB)
    conn.execute("CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, title TEXT, body TEXT)")
    return conn


@app.route("/notes/<note_id>")
def get_note(note_id):
    conn = get_db()
    row = conn.execute("SELECT id, title, body FROM notes WHERE id = ?", (note_id,)).fetchone()
    if row is None:
        return jsonify({"error": "not found"}), 404
    return jsonify({"id": row[0], "title": row[1], "body": row[2]})


@app.route("/notes", methods=["POST"])
def add_note():
    data = request.get_json()
    conn = get_db()
    conn.execute("INSERT INTO notes (title, body) VALUES (?, ?)", (data["title"], data["body"]))
    conn.commit()
    return jsonify({"status": "created"}), 201


if __name__ == "__main__":
    app.run(host=os.environ.get("HOST", "127.0.0.1"), port=5000, debug=os.environ.get("FLASK_DEBUG") == "1")


    # 1. Hardcoded secret (near the top, after app = Flask(__name__))
app.config["SECRET_KEY"] = "supersecret123"

# 2. SQL query built by joining text (inside a route)
query = "SELECT * FROM notes WHERE id = " + note_id
cursor.execute(query)

# 3. Debug mode on (at the very bottom)
app.run(debug=True)