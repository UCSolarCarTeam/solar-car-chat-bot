import json

with open("documents.json", "r", encoding="utf-8") as f:
    documents = json.load(f)

print(documents)