# ==========================================
# Reading & Writing JSON Files - dump() and load()
# ==========================================
# Remember the difference:
#   dumps / loads  -> work with JSON STRINGS ("s" = string)
#   dump  / load   -> work directly with FILES
#
# Best Practices:
#   - Always use `with open(...)` so the file closes automatically.
#   - Pass `encoding="utf-8"` for consistent text handling across platforms.
#   - Use `indent=4` when writing files meant to be read by humans.

import json
from pathlib import Path

# Save files inside this `13_JSON` folder regardless of where the script is run from
BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "student.json"


# 1. Writing a Python dict to a JSON file (`json.dump`)
student = {
    "name": "Rohan",
    "age": 24,
    "city": "Jalandhar",
    "subjects": ["Python", "C++", "Java"],
    "scores": {"Python": 97, "C++": 95, "Java": 90},
}

with open(DATA_FILE, "w", encoding="utf-8") as f:
    json.dump(student, f, indent=4)

print(f"Saved data to {DATA_FILE.name}")


# 2. Reading a JSON file back into Python (`json.load`)
with open(DATA_FILE, "r", encoding="utf-8") as f:
    loaded_student = json.load(f)

print("\nLoaded from file:")
print(loaded_student)
print("Python score:", loaded_student["scores"]["Python"])


# 3. Updating a JSON file (read -> modify -> write back)
loaded_student["scores"]["SQL"] = 92
loaded_student["subjects"].append("SQL")

with open(DATA_FILE, "w", encoding="utf-8") as f:
    json.dump(loaded_student, f, indent=4)

print("\nUpdated student.json with SQL score:")
with open(DATA_FILE, "r", encoding="utf-8") as f:
    print(json.load(f))
