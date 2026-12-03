# ==========================================
# Combining *args, **kwargs & Unpacking
# ==========================================
# Standard Parameter Order in Python:
#   def func(positional, default="x", *args, keyword_only="y", **kwargs):
#
# Order rule (left to right):
#   1. Regular positional parameters       -> e.g., name
#   2. Default parameters                  -> e.g., role="Student"
#   3. *args (extra positional arguments)  -> packed into a tuple
#   4. Keyword-only parameters             -> must be passed by name (placed after *args)
#   5. **kwargs (extra keyword arguments)  -> packed into a dict


# 1. Combining positional, *args, keyword-only, and **kwargs
def student_summary(name, *scores, passed=True, **extra):
    print(f"Student: {name}")
    print(f"Scores: {scores}")
    print(f"Passed: {passed}")
    print(f"Extra info: {extra}")


scores = [98, 97, 88]
extra = {"city": "Jalandhar", "pincode": 144003}
student_summary("Rohan", *scores, passed=True, **extra)


# 2. Unpacking a list/tuple or dict into regular fixed parameters
def power(base, exp):
    return base ** exp


values = [2, 5]
print("\nPower (list unpacking):", power(*values))  # Same as power(2, 5)

params = {"base": 3, "exp": 4}
print("Power (dict unpacking):", power(**params))   # Same as power(base=3, exp=4)


# 3. Forwarding *args and **kwargs to another function (common in wrappers/decorators)
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"


def run_with_log(func, *args, **kwargs):
    print(f"\nCalling `{func.__name__}` with args={args}, kwargs={kwargs}")
    return func(*args, **kwargs)


result = run_with_log(greet, "Rohan", greeting="Welcome")
print("Result:", result)
