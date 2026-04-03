"""
Task 1
- Create a function to check if the number (num) is divisible by another number (divisor).
- Both num and divisor must be numeric.
- Return True if num is divisible by divisor, False otherwise.
"""

def check_divisibility(num, divisor):
    # if both are numbers
    if (type(num) == int or type(num) == float) and (type(divisor) == int or type(divisor) == float):
        # check if divisor is 0 will return False so as to avoid division error
        if divisor == 0: 
            return False
        # otherwise return boolean value of whether num is divisible by divisor
        else:
            return num % divisor == 0
    # if num or divisor not numbers
    else:
        print("Invalid number(s)")
        return False


# Task 2
# Invoke the function "check_divisibility" using the following scenarios:
# - 10, 2
print('Scenario 1: 10, 2')
print(check_divisibility(10, 2))

print()

# - 7, 3
print('Scenario 2: 7, 3')
print(check_divisibility(7, 3))

print()

# test input invalid numbers
print('Scenario 3: "x", 1')
print(check_divisibility("x", 1))