from flask import Flask, jsonify

app = Flask(__name__)

TRAILS = [
    {"id": 1, "name": "Ridge Loop", "difficulty": "moderate", "spots": 12},
    {"id": 2, "name": "Lakeside Path", "difficulty": "easy", "spots": 20},
    {"id": 3, "name": "Summit Trail", "difficulty": "hard", "spots": 8},
]

BOOKINGS = []


@app.get("/trails")
def list_trails():
    return jsonify(TRAILS)


@app.get("/bookings")
def list_bookings():
    return jsonify(BOOKINGS)


if __name__ == "__main__":
    app.run(debug=True)
