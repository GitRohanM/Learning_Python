# ==========================================
# *args (Variable Positional Arguments)
# ==========================================
# Allows a function to accept any number of positional arguments.
#
# Syntax:
#   def func(*args):
#       ...
#
# Key Points:
#   - Inside the function, `args` is a `tuple` containing all extra positional arguments.
#   - The word `args` is just a convention; the `*` operator is what does the packing
#     (you can use descriptive names like `*nums`, `*names`, `*words`).
#   - At a function call, `*iterable` UNPACKS a list/tuple into separate positional arguments.


# 1. Accepting any number of numbers and summing them
def add(*args):
    print("Received args tuple:", args)
    total = 0
    for num in args:
        total += num
    return total


print("Sum (direct args):", add(1, 2, 3, 4, 6))


# 2. Using a descriptive parameter name (`*names`)
def show_names(*names):
    for name in names:
        print("Hello", name)


show_names("Rohan", "Sidhant", "Harsh", "H")


# 3. Unpacking a list into `*args` at the call site
numbers = [10, 20, 30]
print("Sum (unpacked list):", add(*numbers))
