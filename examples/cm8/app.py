"""CM8: bug hunt 2, before and after, and the exam-style question. Run: python app.py"""
from flask import Flask, jsonify, render_template

app = Flask(__name__)

DATA = [                                # invented data
    {"branch": "north", "year": 2024, "loans": 120},
    {"branch": "north", "year": 2025, "loans": 150},
    {"branch": "south", "year": 2025, "loans": 90},
]


@app.route("/broken")                   # two mistakes: one here, one in broken.html
def broken():
    day = "Monday"
    render_template("broken.html", day=day)


@app.route("/repaired")
def repaired():
    day = "Monday"
    return render_template("repaired.html", day=day)


@app.route("/api/best")
def api_best():
    row = max(DATA, key=lambda r: r["loans"])
    return jsonify(row)


if __name__ == "__main__":
    app.run(debug=True)
