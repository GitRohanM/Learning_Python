# ==========================================
# List Comprehensions
# ==========================================
# A concise way to create lists in a single line instead of writing a multi-line for loop.
#
# Syntax:
#   1. Basic:       [expression for item in iterable]
#   2. With filter: [expression for item in iterable if condition]
#   3. With if-else:[expr_if_true if condition else expr_if_false for item in iterable]
#   4. Nested loop: [expression for outer in iterable1 for inner in iterable2]
#
# Note:
#   - Put `if` at the END to filter items out.
#   - Put `if ... else ...` BEFORE `for` to transform every item conditionally.


# 1. Basic transformation (square every number)
nums = [1, 2, 3, 4, 5]
sq_nums = [num * num for num in nums]
print("Squares:", sq_nums)


# 2. Filtering with `if` (keep names longer than 3 characters)
names = ["Rohan", "Roh", "Manav", "Sid"]
valid_names = [name for name in names if len(name) > 3]
print("Valid names:", valid_names)


# 3. Conditional expression with `if-else` (label even / odd)
labels = ["even" if num % 2 == 0 else "odd" for num in nums]
print("Even/Odd:", labels)


# 4. Nested loop vs Nested List Comprehension (combining two lists into pairs)
chars = ["a", "b", "c", "d"]
digits = [1, 2, 3, 4]

# Normal nested loop
pairs_loop = []
for ch in chars:
    for num in digits:
        pairs_loop.append((ch, num))

# Same logic using a nested list comprehension (outer loop first, inner loop second)
pairs_comp = [(ch, num) for ch in chars for num in digits]
print("Pairs (comprehension):", pairs_comp)


# 5. Flattening a 2D list
matrix = [[1, 2], [3, 4]]
flattened = [val for row in matrix for val in row]
print("Original 2D list:", matrix)
print("Flattened list:", flattened)
