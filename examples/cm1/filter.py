"""CM1: which rows are kept? Run: python filter.py"""
rows = [
    {"city": "Toulouse", "bikes": "250"},
    {"city": "Lyon", "bikes": ""},
    {"city": "Lille", "bikes": "90"},
]
kept = []
for row in rows:
    if row["bikes"] == "":            # missing value
        continue
    if int(row["bikes"]) > 100:       # try without int(): what happens?
        kept.append(row["city"])
print(kept)
