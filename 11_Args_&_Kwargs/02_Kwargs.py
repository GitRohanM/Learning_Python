# ==========================================
# **kwargs (Variable Keyword Arguments)
# ==========================================
# Allows a function to accept any number of keyword (`key=value`) arguments.
#
# Syntax:
#   def func(**kwargs):
#       ...
#
# Key Points:
#   - Inside the function, `kwargs` is a `dict` mapping argument names (str) to values.
#   - The word `kwargs` is just a convention; the `**` operator is what does the packing
#     (you can use descriptive names like `**extra`, `**details`).
#   - At a function call, `**my_dict` UNPACKS dictionary key-value pairs as keyword arguments.


# 1. Passing keyword arguments directly
def show_details(**kwargs):
    print("Received kwargs dict:", kwargs)
    for key, value in kwargs.items():
        print(f"{key}: {value}")


show_details(name="Rohan", age=24, city="Jalandhar")


# 2. Passing a dictionary as a positional arg vs unpacking it with `**`
def show_info(data, **kwargs):
    print("Positional dict (data):", data)
    print("Unpacked keyword args (kwargs):", kwargs)


data1 = {
    "name": "Rohan",
    "age": 24,
}
data2 = {
    "name": "Manav",
    "age": 25,
}

# `data1` is passed as a single positional argument; `**data2` is unpacked into kwargs
show_info(data1, **data2)
