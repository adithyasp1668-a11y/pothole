from flask import Flask, request, jsonify
import sqlite3
from database import init_db

app = Flask(__name__)
init_db()

@app.route("/report", methods=["POST"])
def report_hazard():
    data = request.json
    lat = data["latitude"]
    lon = data["longitude"]
    hazards = data["hazards"]

    conn = sqlite3.connect("hazards.db")
    c = conn.cursor()

    for h in hazards:
        c.execute(
            "INSERT INTO hazards (latitude, longitude, confidence) VALUES (?, ?, ?)",
            (lat, lon, h["confidence"])
        )

    conn.commit()
    conn.close()

    return jsonify({"status": "reported"})


@app.route("/hazards", methods=["GET"])
def get_hazards():
    conn = sqlite3.connect("hazards.db")
    c = conn.cursor()

    c.execute("SELECT * FROM hazards")
    rows = c.fetchall()

    data = []
    for r in rows:
        data.append({
            "id": r[0],
            "latitude": r[1],
            "longitude": r[2],
            "confidence": r[3]
        })

    conn.close()
    return jsonify(data)


if __name__ == "__main__":
    app.run(debug=True)
