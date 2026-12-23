"""CM6: parameters, forms, session. Run: python app.py"""
from flask import Flask, render_template, request, session

app = Flask(__name__)
app.secret_key = "change-me"            # needed to use session

HOTELS = [                              # invented data
    {"city": "LYON", "name": "Hotel Rhone", "price": 85},
    {"city": "LYON", "name": "Hotel Bellevue", "price": 120},
    {"city": "NICE", "name": "Hotel Azur", "price": 70},
]
CITIES = ["LYON", "NICE", "PARIS"]


@app.route("/")                         # try /?city=lyon&limit=100, then /?limit=two
def search():
    city = request.args.get("city", "").strip().upper()
    limit = request.args.get("limit", 100, type=int)
    print("city:", city, "limit:", limit)       # look at the terminal

    lines = []
    for hotel in HOTELS:
        if hotel["city"] == city and hotel["price"] <= limit:
            lines.append(f"{hotel['name']}  {hotel['price']} euros")
    results = "\n".join(lines)

    if city == "":
        message = "Type a city."
    elif city not in CITIES:
        message = "Unknown city."
    elif results == "":
        message = "No hotel at this price. Try a higher price."
    else:
        message = ""
    return render_template("search.html", city=city, limit=limit,
                           message=message, results=results)


@app.route("/basket", methods=["GET", "POST"])
def basket():
    items = session.get("basket", [])           # empty the first time
    if request.method == "POST":
        item = request.form.get("item", "").strip()
        if item and item not in items:
            items = items + [item]              # a new list
            session["basket"] = items           # saved
    text = ", ".join(items) if items else "empty"
    return render_template("basket.html", text=text)


@app.route("/comment")                  # type <script>alert(1)</script>: shown as text
def comment():
    return render_template("comment.html", comment=request.args.get("comment", ""))


if __name__ == "__main__":
    app.run(debug=True)
