"""
Task 1
- Create a function that would swap the value of x and y using only x and y as variables.
- x and y must be numeric.
- Return -1 if x and y is not numeric, and
- print the swapped values if both x and y are numeric.
"""

# Function with input variables x and y
def swap(x, y):
    # if both are numbers, will swap the values of x and y
    if (type(x) == int or type(x) == float) and (type(y) == int or type(y) == float):
        x, y = y, x
        # print swapped values
        print("x is", x, "and y is", y)
        return x, y
    # if not numbers, will return -1
    else:
        print("Invalid number(s)")    
        return -1

# Task 2
# Invoke the function "swap" with values: "Apple", 10
print('Scenario 1: "Apple", 10')
print(swap("Apple", 10))

print()

# Invoke the function "swap" with values: 9, 17
print("Scenario 2: 9, 17")
print(swap(9, 17))