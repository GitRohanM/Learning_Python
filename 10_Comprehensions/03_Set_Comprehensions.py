# ==========================================
# Set Comprehensions
# ==========================================
# Works just like a list comprehension, but uses curly braces `{}` (without `key: value`)
# and produces a `set`.
#
# Syntax:
#   {expression for item in iterable}
#   {expression for item in iterable if condition}
#
# Key Points:
#   - Automatically removes duplicate values.
#   - Unordered (do not rely on element order).
#   - Useful when you only care about unique results.


# 1. Unique word lengths (duplicates like len("kiwi") == 4 are kept once)
words = ["apple", "kiwi", "banana", "pear", "fig"]
unique_lengths = {len(word) for word in words}
print("Unique word lengths:", unique_lengths)


# 2. Removing duplicates while transforming (case-insensitive unique names)
raw_names = ["Rohan", "rohan", "Manav", "MANAV", "Sid"]
unique_names = {name.capitalize() for name in raw_names}
print("Unique names:", unique_names)


# 3. Unique squares from numbers containing negatives and duplicates
nums = [-3, -2, -1, 0, 1, 2, 3]
unique_squares = {num * num for num in nums}
print("Unique squares:", unique_squares)


# 4. Filtering with `if` (unique first letters of names longer than 3 chars)
names = ["Rohan", "Roh", "Manav", "Sid", "Meera"]
first_letters = {name[0] for name in names if len(name) > 3}
print("Unique starting letters:", first_letters)
