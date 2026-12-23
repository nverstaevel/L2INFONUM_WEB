"""CM5: routes, templates, JSON and a mistake. Run: python app.py"""
from flask import Flask, jsonify, render_template

app = Flask(__name__)


@app.route("/")
def home():
    return "Hello, web!"


@app.route("/books")                    # try /Books and /books/ : 404
def books():
    return "All books"


@app.route("/hello/<name>")             # try /hello/ana
def hello(name):
    return render_template("hello.html", name=name.title())


@app.route("/branch")                   # phone is not given: an empty hole
def branch():
    return render_template("branch.html", city="Toulouse", hours="10 to 18")


@app.route("/room/<number>")            # exercise: /room/12 and /room/B3
def room(number):
    return render_template("room.html", number=number)


@app.route("/api/info")
def info():
    return jsonify(city="Toulouse", books=1200)


@app.route("/hours")                    # wrong on purpose: read the error, then repair it
def hours():
    day = "Monday"
    return "Open on " + dya


if __name__ == "__main__":
    app.run(debug=True)
