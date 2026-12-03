# ==========================================
# Generator Expressions
# ==========================================
# Uses parentheses `()` instead of square brackets `[]`.
#
# Syntax:
#   (expression for item in iterable)
#   (expression for item in iterable if condition)
#
# Key Points:
#   - Does NOT create a tuple (there is no "tuple comprehension").
#   - Evaluates lazily: generates one value at a time on demand instead of storing
#     the entire sequence in memory -> very memory-efficient for large datasets.
#   - A generator can only be iterated ONCE; once exhausted, it is empty.


# 1. Creating a generator expression
nums = [1, 2, 3, 4, 5]
sq_gen = (num * num for num in nums)

print("Generator object:", sq_gen)
print("Values from generator:", list(sq_gen))
print("After exhaustion:", list(sq_gen))  # Empty because it was already consumed


# 2. Passing directly to built-in functions (no extra brackets needed)
total_squares = sum(num * num for num in nums)
print("Sum of squares:", total_squares)

words = ["apple", "kiwi", "banana", "fig"]
longest_len = max(len(word) for word in words)
print("Longest word length:", longest_len)


# 3. Creating an actual tuple using `tuple(...)`
sq_tuple = tuple(num * num for num in nums)
print("Tuple of squares:", sq_tuple)
