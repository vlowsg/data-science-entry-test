"""
Task 1
- Create a function that reverses a given string (s).
- s must be a string.
- Return the reversed string.
"""

def string_reverse(s):
    if type(s) == str:
        return s[::-1]
    else:
        return "input parameter is not a string"


# Task 2
# Invoke the function "string_reverse" using the following scenarios:
# - "Hello World"
print('Scenario 1: "Hello World"')
print(string_reverse("Hello World"))

print()

# - "Python"
print('Scenario 2: "Python"')
print(string_reverse("Python"))

print()

# test passing a non-string value as input parameter
print('Scenario 3: 123')
print(string_reverse(123))