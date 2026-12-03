# ==========================================
# *args & **kwargs - Practice Questions
# ==========================================

# Q1. Write a function that multiplies any number of positional arguments.
def multiply(*nums):
    product = 1
    for num in nums:
        product *= num
    return product


nums = [5, 5]
print("Q1:", multiply(*nums))


# Q2. Write a function that returns the longest word from any number of words.
def longest(*words):
    # `default=None` safely avoids ValueError if no words are passed
    return max(words, key=len, default=None)


words = ["Rohan", "Sidhant", "Roh", "Ashok Kumar Shoki"]
print("Q2:", longest(*words))


# Q3. Write a function that prints all key -> value pairs passed as keyword arguments.
def print_profile(**kwargs):
    for key, value in kwargs.items():
        print(f"{key} -> {value}")


profile = {"name": "Rohan", "age": 28, "marks": 98}
print("Q3:")
print_profile(**profile)


# Q4. Unpack a 2-element list into a function taking (base, exp) and return base ** exp.
def power(base, exp):
    return base ** exp


values = [2, 5]
print("Q4:", power(*values))


# Q5. Combine a name, variable scores (*scores), and extra details (**extra).
#     Print the name, average score (if scores are provided), and extra details.
def describe(name, *scores, **extra):
    print(name)
    if scores:  # Guard against ZeroDivisionError when no scores are passed
        print(f"Average: {round(sum(scores) / len(scores), 2)}")
    print(extra)


scores = [98, 97, 88]
extra = {"city": "Jalandhar", "Pincode": 144003}
print("Q5:")
describe("Rohan", *scores, **extra)
