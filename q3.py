"""
Task 1
- Create a function that updates a dictionary (dct) with a new key-value pair.
- If the key already exists in dct, print the original value, then update its value.
- Return the updated dictionary.
"""

# Function with input dictionary variables dct, and variables key and value
def update_dictionary(dct, key, value):
    # if key exists in dct, print original value and replace it with value
    # and print updated dictionary
    if key in dct:
        print("key:", key, ", original value:", dct[key])
        dct[key] = value
        return dct
    # if key does not exists in dct, print message that it does not exists
    else:
        return "key does not exists in dictionary"


# Task 2
# Invoke the function "update_dictionary" using the following scenarios:
# - {}, "name", "Alice"
print('Scenario 1: {}, "name", "Alice"')
print(update_dictionary({}, "name", "Alice"))

print()

# - {"age": 25}, "age", 26
print('Scenario 2: {"age": 25}, "age", 26')
print(update_dictionary({"age": 25}, "age", 26))
