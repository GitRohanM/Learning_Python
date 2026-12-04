# ==========================================
# JSON - Practice Questions
# ==========================================

import json
from pathlib import Path

BASE_DIR = Path(__file__).parent
STUDENTS_FILE = BASE_DIR / "students.json"


# Q1. Convert a Python dictionary to a pretty-printed JSON string with sorted keys.
profile = {"name": "Rohan", "age": 24, "city": "Jalandhar", "marks": 95}
pretty = json.dumps(profile, indent=4, sort_keys=True)
print("Q1:\n" + pretty)


# Q2. Parse a JSON string of products and get names of items costing more than 500.
products_json = """
[
    {"item": "Mouse", "price": 450},
    {"item": "Keyboard", "price": 1200},
    {"item": "USB Cable", "price": 200},
    {"item": "Headphones", "price": 1800}
]
"""
products = json.loads(products_json)
expensive_items = [p["item"] for p in products if p["price"] > 500]
print("\nQ2 (items > 500):", expensive_items)


# Q3. Save a list of student dicts to `students.json`, read it back,
#     and print the names of students who scored at least 40.
students = [
    {"name": "Rohan", "marks": 82},
    {"name": "Manav", "marks": 45},
    {"name": "Sid", "marks": 67},
    {"name": "Aman", "marks": 38},
]

with open(STUDENTS_FILE, "w", encoding="utf-8") as f:
    json.dump(students, f, indent=4)

with open(STUDENTS_FILE, "r", encoding="utf-8") as f:
    loaded_students = json.load(f)

passed_names = [s["name"] for s in loaded_students if s["marks"] >= 40]
print("\nQ3 (passed students):", passed_names)


# Q4. Read `students.json`, add a new student ("Harsh", 76), save it back,
#     and calculate the updated class average.
with open(STUDENTS_FILE, "r", encoding="utf-8") as f:
    records = json.load(f)

records.append({"name": "Harsh", "marks": 76})

with open(STUDENTS_FILE, "w", encoding="utf-8") as f:
    json.dump(records, f, indent=4)

average_marks = sum(s["marks"] for s in records) / len(records)
print(f"\nQ4 (total students: {len(records)}, average marks: {average_marks:.2f})")


# Q5. Write a helper function that safely parses a JSON string and returns
#     `None` instead of crashing if the JSON is invalid.
def safe_parse_json(text: str) -> dict | list | None:
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return None


print("\nQ5 (valid):", safe_parse_json('{"status": "ok"}'))
print("Q5 (invalid):", safe_parse_json("{status: ok}"))
