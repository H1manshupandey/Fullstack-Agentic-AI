# Integers
# Addition


    # x = 5
    # y = 10
    # total = x + y
    # print(f"x: {x}, y: {y}, total: {total}")

# Output: x: 5, y: 10, total: 15

################################################################################################

# Subtraction
    # x = 10
    # y = 5  
    # total = x - y
    # print(f"x: {x}, y: {y}, total: {total}")

# Output: x: 10, y: 5, total: 5

#################################################################################################

# Division
    # x = 7
    # y = 4
    # total = x / y
    # print(f"x: {x}, y: {y}, total: {total}")

# Output: x: 7, y: 4, total: 1.75

# Division with floor
    # x = 7
    # y = 4
    # total = x // y
    # print(f"x: {x}, y: {y}, total: {total}")

# Output: x: 7, y: 4, total: 1

# # Division with modulus (remainder)
    # x = 7
    # y = 4
    # total = x % y
    # print(f"x: {x}, y: {y}, total: {total}")

# Output: x: 7, y: 4, total: 3

####################################################################################################

# Exponentiation
    # x = 2
    # y = 3
    # total = x ** y
    # print(f"x: {x}, y: {y}, total: {total}")

# Output: x: 2, y: 3, total: 8

# Multiplication
    # x = 5
    # y = 10
    # total = x * y
    # print(f"x: {x}, y: {y}, total: {total}")

# Output: x: 5, y: 10, total: 50

#######################################################################################################

# Write big numbers in python using underscores for better readability.
    # large_number = 1_000_000_000
    # print(large_number)

###########################################################################################################

# Booleans (uppercase True and False)
    # x = True
    # y = False
    # print(f"x: {x}, y: {y}")

# Boolean operators (and, or, not)
    # x = True
    # y = False
    # print(f"x and y: {x and y}")
    # print(f"x or y: {x or y}")
    # print(f"not x: {not x}")

# Output:
# x and y: False
# x or y: True
# not x: False

# Boolean Upcasting (int to bool)
    # x = 1
    # y = 0
    # print(f"x: {x}, y: {y}")
    # print(f"bool(x): {bool(x)}, bool(y): {bool(y)}") 

# Output:
# x: 1, y: 0
# bool(x): True, bool(y): False

# Boolean Upcasting addition and subtraction of boolean values (True = 1, False = 0)
    # x = True
    # y = False
    # print(f"x: {x}, y: {y}")
    # print(f"x + y: {x + y}")
    # print(f"x - y: {x - y}")

# Output:
# x: True, y: False
# x + y: 1
# x - y: 1

# Boolean Upcasting addition and subtraction of boolean values  with integers (True = 1, False = 0)
    # x = 5
    # y = False
    # print(f"x: {x}, y: {y}")
    # print(f"x + y: {x + y}")
    # print(f"x - y: {x - y}")

# Output:
# x: 5, y: False
# x + y: 6
# x - y: 4

##########################################################################################################################

# And, Or, Not Operators with Boolean Values and conditions

    # x = True
    # y = False
    # print(f"x and y: {x and y}")
    # print(f"x or y: {x or y}")
    # print(f"not x: {not x}")

##########################################################################################################################

# Arithmetics with big numbers or decimal numbers can lead to precision issues. Use the decimal module for precise calculations.
    # ideal_number = 95.5
    # Current_number = 95.49999999999999
    # print(f"Ideal number: {ideal_number}")
    # print(f"Current number: {Current_number}")
    # print(f"Difference: {ideal_number - Current_number}")

# Output:
# Ideal number: 95.5
# Current number: 95.49999999999999
# Difference: { Difference: 1.4210854715202004e-14}  That is: 0.0000000000000111022302462515654033307826863671875

# >> This is a precision issue with floating point numbers in python. Use the decimal module for precise calculations.

#########################################################################################################################################
#Extra System Information: (Sys.FloatInfo)
# import sys
# print(f"Max float: {sys.float_info.max}")
# print(f"Min float: {sys.float_info.min}")

# Fractions and Decimals are used for precise calculations. Use the fractions module for fractions and the decimal module for decimals.
# import fractions
# import decimal
#example of fractions
    # x = fractions.Fraction(1, 3)
    # y = fractions.Fraction(2, 3)
    # print(f"x: {x}, y: {y}")
    # print(f"x + y: {x + y}")
    # print(f"x - y: {x - y}")
    # print(f"x * y: {x * y}")
    # print(f"x / y: {x / y}")

#  python ".\python\01 Data Types In Python\02_Numbers_Booleans_Operators.py"