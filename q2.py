# Task 1
#  - Create a function that searches for all occurrences of a value (find_val) in a given list (lst) and replaces them with another value (replace_val).

# Function with input list variables lst, and variables find_val and replace_val
def find_and_replace(lst, find_val, replace_val):
    if type(lst) == list:
	    # Loop thru items in list variable lst
        for i in range(len(lst)):
            # If list item matches find_val value, replace it with replace_val value
            if lst[i] == find_val:
                lst[i] = replace_val
        # return the modified list
        return lst
    else:
        return "Invalid list"

# Task 2
# Invoke the function "find_and_replace" using the following scenarios:
# - [1, 2, 3, 4, 2, 2], 2, 5
print("Scenario 1: [1, 2, 3, 4, 2, 2], 2, 5")
print(find_and_replace([1, 2, 3, 4, 2, 2], 2, 5))

print()

# - ["apple", "banana", "apple"], "apple", "orange"
print('Scenario 2: ["apple", "banana", "apple"], "apple", "orange"') 
print(find_and_replace(["apple", "banana", "apple"], "apple", "orange"))

print()

# test invalid list
print("Scenario 3: 1, 2, 5")
print(find_and_replace(1, 2, 3))