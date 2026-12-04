# ==========================================
# Nested JSON & Working with Dataclasses
# ==========================================
# Real-world JSON (like API responses) usually contains nested dicts and lists.
# Custom Python objects (including dataclasses) are not directly JSON-serializable,
# so we convert them to dicts first (e.g., using `asdict()`).

import json
from dataclasses import asdict, dataclass


# 1. Parsing nested JSON (typical API response structure)
api_response = """
{
    "course": "Learning Python",
    "students": [
        {"name": "Rohan", "marks": 82, "city": "Jalandhar"},
        {"name": "Manav", "marks": 45, "city": "Amritsar"},
        {"name": "Sid", "marks": 67, "city": "Ludhiana"},
        {"name": "Aman", "marks": 38, "city": "Jalandhar"}
    ]
}
"""

data = json.loads(api_response)
print("Course:", data["course"])

# Extract passing students using a list comprehension
passed = [s["name"] for s in data["students"] if s["marks"] >= 40]
print("Passed students:", passed)


# 2. Serializing a Dataclass to JSON and reading it back
@dataclass
class User:
    name: str
    age: int
    skills: list[str]


user = User(name="Rohan", age=24, skills=["Python", "JSON"])

# Dataclass -> dict (`asdict`) -> JSON string (`json.dumps`)
user_json = json.dumps(asdict(user), indent=4)
print("\nDataclass as JSON:")
print(user_json)

# JSON string -> dict (`json.loads`) -> Dataclass (`User(**...)`)
reconstructed_user = User(**json.loads(user_json))
print("\nReconstructed Dataclass:", reconstructed_user)
print("Equal to original?", reconstructed_user == user)
