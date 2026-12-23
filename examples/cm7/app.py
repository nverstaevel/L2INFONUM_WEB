"""CM7: the same data as a page and as a JSON API. Run: python app.py"""
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

DATA = [                                # invented data
    {"branch": "north", "year": 2024, "loans": 120},
    {"branch": "north", "year": 2025, "loans": 150},
    {"branch": "south", "year": 2025, "loans": 90},
]


@app.route("/")
def home():
    return render_template("chart.html")


@app.route("/api/loans")                # try ?branch=south, ?branch=South, ?year=2025, ?year=abc
def api_loans():
    branch = request.args.get("branch", "north")
    rows = [r for r in DATA if r["branch"] == branch]

    year = request.args.get("year", type=int)       # None if absent
    if year is not None:
        rows = [r for r in rows if r["year"] == year]

    if not rows:
        return jsonify(error="No data"), 404
    return jsonify(rows)


if __name__ == "__main__":
    app.run(debug=True)
