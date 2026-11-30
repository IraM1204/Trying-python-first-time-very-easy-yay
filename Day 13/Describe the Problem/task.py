def my_function():
    for i in range(1, 20):
        if i == 20:
            print("You got it")


my_function()

# Describe the Problem - Write your answers as comments:
# 1. What is the for loop doing?
# Going through the numbers in the range of 1-20, that is actually 1-19 (not including 20).
# 2. When is the function meant to print "You got it"?
# The message is to be printed when the one of the numbers being looped in the range matches 20.
# 3. What are your assumptions about the value of i?
# The range does not include the last value, i.e. 20, thus the value of i is from 1-19, i.e., 1, 2, 3, 4, 5, 6,
# 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18 and 19 but NOT 20.

# FIX:
def my_function():
    for i in range(1, 21):
        if i == 20:
            print("You got it")


my_function()

