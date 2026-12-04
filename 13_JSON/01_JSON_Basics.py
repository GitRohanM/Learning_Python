# ==========================================
# JSON Basics - dumps() and loads()
# ==========================================
# JSON (JavaScript Object Notation) is a lightweight text format used for
# storing data and exchanging data between programs / APIs.
#
# Python <-> JSON Type Mapping:
#   dict          <->  object   {"key": "value"}
#   list / tuple  <->  array    [1, 2, 3]
#   str           <->  string   "hello"   (JSON always uses double quotes)
#   int / float   <->  number   42, 3.14
#   True / False  <->  true / false
#   None          <->  null
#
# Key Functions (for strings -> notice the "s"):
#   json.dumps(obj)      -> Python object  --> JSON string (Serialization)
#   json.loads(json_str) -> JSON string    --> Python object (Deserialization)

import json


# 1. Converting a Python dictionary to a JSON string (dumps)
student = {
    "name": "Rohan",
    "age": 24,
    "is_passed": True,
    "skills": ["Python", "SQL", "Git"],
    "nickname": None,
}

json_str = json.dumps(student)
print("Compact JSON string:")
print(json_str)
print("Type:", type(json_str))


# 2. Pretty-printing JSON with `indent` and `sort_keys`
pretty_json = json.dumps(student, indent=4, sort_keys=True)
print("\nPretty JSON string:")
print(pretty_json)


# 3. Converting a JSON string back into a Python dictionary (loads)
raw_json = '{"name": "Manav", "marks": 88, "active": true, "city": "Jalandhar"}'
parsed_data = json.loads(raw_json)

print("\nParsed Python dict:")
print(parsed_data)
print("Type:", type(parsed_data))
print("Student name:", parsed_data["name"])


# 4. Handling invalid JSON safely with `json.JSONDecodeError`
bad_json = "{'name': 'Sid'}"  # Invalid JSON: single quotes are not allowed

try:
    json.loads(bad_json)
except json.JSONDecodeError as err:
    print(f"\nInvalid JSON caught safely: {err}")
