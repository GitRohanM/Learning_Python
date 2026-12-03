# ==========================================
# Dictionary Comprehensions
# ==========================================
# A concise way to build or transform dictionaries using key: value expressions.
#
# Syntax:
#   1. Basic:       {key_expr: value_expr for item in iterable}
#   2. With filter: {key_expr: value_expr for item in iterable if condition}
#   3. With if-else:{key_expr: (val1 if cond else val2) for item in iterable}
#
# Tip: Use `.items()` when iterating over both keys and values of an existing dictionary.


# 1. Building a dictionary from a list (word -> length)
words = ["apple", "kiwi", "banana"]
lengths = {word: len(word) for word in words}
print("Word lengths:", lengths)


# 2. Conditional `if-else` in the value expression
even_odd = {val: "even" if val % 2 == 0 else "odd" for val in range(1, 6)}
print("Even/Odd map:", even_odd)


# 3. Filtering an existing dictionary using `.items()`
prices = {"tea": 20, "coffee": 50, "juice": 80}
expensive = {item: price for item, price in prices.items() if price > 30}
print("Expensive items:", expensive)


# 4. Normal loop vs Dictionary Comprehension
scores = {"Rohan": 82, "Manav": 45, "Sid": 67, "Aman": 38}

# Normal loop
pass_students_loop = {}
for student, marks in scores.items():
    if marks >= 40:
        pass_students_loop[student] = marks

# Dictionary comprehension (cleaner & shorter)
pass_students_comp = {name: marks for name, marks in scores.items() if marks >= 40}

print("Passed (loop):", pass_students_loop)
print("Passed (comprehension):", pass_students_comp)
