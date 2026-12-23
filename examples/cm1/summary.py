"""CM1: summarise a list, then write a JSON file. Run: python summary.py"""
import json

books = [
    {"title": "Emma", "pages": 400},
    {"title": "Dune", "pages": 600},
    {"title": "Candide", "pages": 150},
]
average = sum(b["pages"] for b in books) / len(books)
shortest = min(books, key=lambda b: b["pages"])
longest = max(books, key=lambda b: b["pages"])
ranking = sorted(books, key=lambda b: b["pages"], reverse=True)
long_ones = [b for b in books if b["pages"] > 300]

print("Average:", round(average, 1))
print("Shortest:", shortest["title"])
print("Longest:", longest["title"])
print("Ranking:", [b["title"] for b in ranking])
print("More than 300 pages:", [b["title"] for b in long_ones])

with open("summary.json", "w", encoding="utf-8") as f:
    json.dump({"average": average, "longest": longest}, f, indent=2)
