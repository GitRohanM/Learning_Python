# ==========================================
# Comprehensions - Practice Questions
# ==========================================

# Q1. Create a list of squares from a list of numbers.
nums = [1, 2, 3, 4, 5]
sq_nums = [num * num for num in nums]
print("Q1:", sq_nums)


# Q2. Filter names whose length is greater than 3.
names = ["Rohan", "Roh", "Manav", "Sid"]
valid_names = [name for name in names if len(name) > 3]
print("Q2:", valid_names)


# Q3. Create a dictionary mapping each word to its length.
words = ["apple", "kiwi", "banana"]
lengths = {word: len(word) for word in words}
print("Q3:", lengths)


# Q4. Convert all strings in a list to uppercase.
letters = ["a", "b", "c"]
upper_letters = [val.upper() for val in letters]
print("Q4:", upper_letters)


# Q5. Flatten a 2D list (matrix) into a single 1D list.
mat = [[1, 2], [3, 4], [5]]
flattened = [num for row in mat for num in row]
print("Q5:", flattened)


# Q6. Convert words longer than 4 characters to uppercase.
fruits = ["apple", "kiwi", "banana", "fig"]
new_words = [word.upper() for word in fruits if len(word) > 4]
print("Q6:", new_words)


# Q7. Create a dictionary marking numbers 1 to 5 as "even" or "odd".
even_odd = {val: "even" if val % 2 == 0 else "odd" for val in range(1, 6)}
print("Q7:", even_odd)


# Q8. Filter items from a price dictionary where price is greater than 30.
prices = {"tea": 20, "coffee": 50, "juice": 80}
expensive = {item: price for item, price in prices.items() if price > 30}
print("Q8:", expensive)


# Q9. Generate all (x, y) pairs for x, y in range(3) where x != y.
pairs = [(x, y) for x in range(3) for y in range(3) if x != y]
print("Q9:", pairs)


# Q10. Filter students who scored at least 40 (normal loop vs dict comprehension).
scores = {"Rohan": 82, "Manav": 45, "Sid": 67, "Aman": 38}

# Normal loop
pass_students = {}
for student, marks in scores.items():
    if marks >= 40:
        pass_students[student] = marks

# Comprehension
passed = {name: marks for name, marks in scores.items() if marks >= 40}

print("Q10 (loop):", pass_students)
print("Q10 (comp):", passed)


# Q11. Mark each student as "pass" (>= 40) or "fail", and get passing students sorted by marks (high to low).
student_status = {name: "pass" if marks >= 40 else "fail" for name, marks in scores.items()}
print("Q11 (status):", student_status)

sorted_passed = [
    name
    for name, marks in sorted(scores.items(), key=lambda item: item[1], reverse=True)
    if marks >= 40
]
print("Q11 (sorted passed):", sorted_passed)
