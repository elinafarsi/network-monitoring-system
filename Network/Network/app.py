from flask import Flask, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

def db():
    conn = sqlite3.connect("network.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/alerts")
def alerts():
    c = db()
    rows = c.execute("SELECT * FROM alerts ORDER BY id DESC").fetchall()
    return jsonify([dict(r) for r in rows])

@app.route("/traffic")
def traffic():
    c = db()
    rows = c.execute("""
        SELECT time, SUM(size) as total
        FROM packets
        GROUP BY time
        ORDER BY time DESC LIMIT 20
    """).fetchall()
    return jsonify([dict(r) for r in rows])

if __name__ == "__main__":
    app.run(debug=True)
