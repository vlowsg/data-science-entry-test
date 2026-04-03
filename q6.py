"""
Task 1
- Create a function that finds the first negative number in a list (lst).
- Return the first negative number if found, otherwise return "No negatives".
- Use a while loop to implement this.
"""

def find_first_negative(lst):
    # check whether lst is valid list
    if type(lst) == list:
        # if valid list, loop thru list with while loop
        i = 0
        while i < len(lst):
            # if list item is negative number, return item number and exit loop
            if lst[i] < 0:
                return lst[i]
                break
            # otherwise increment to next iteration
            else:
                i = i + 1
        # If loop thru all without exiting, then return "No negatives"
        return "No negatives"
    # if not list, return message "Invalid list"
    else:
        return "Invalid list"


# Task 2
# Invoke the function "find_first_negative" using the following scenario:
# - [3, 5, -1, 7, -2, 8]
print('Scenario 1: [3, 5, -1, 7, -2, 8]')
print(find_first_negative([3, 5, -1, 7, -2, 8]))

print()

# - [2, 10, 7, 0]
print('Scenario 2: [2, 10, 7, 0]')
print(find_first_negative([2, 10, 7, 0]))
