# STRINGS IN PYTHON
# Strings are immutable objects in Python. Once a string is created, it cannot be changed. 
# Any operation that modifies a string will create a new string object.
# Strings can be created using single quotes, double quotes or triple quotes. 
# Triple quotes are used for multi-line strings. 
# Strings can be concatenated using the + operator and repeated using the * operator. 
# Strings can be indexed and sliced using square brackets. 
# Strings have many built-in methods that can be used to manipulate them.   

# Create a string using single quotes
    # Order_For = 'John Doe'
    # Customer_Order = "Pizza, Burger, Coke"
    # print(f"Order_For: {Order_For}, Customer_Order: {Customer_Order}")

# Output: Order_For: John Doe, Customer_Order: Pizza, Burger, Coke

##################################################################################################################

# Create a string using triple quotes
    # Order_For = '''John Doe'''  
    # print(f"Order_For: {Order_For}")  

# Output: Order_For: John Doe

####################################################################################################################

# Create a multi-line string using triple quotes
    # Order_For = '''John Doe
    # Customer_Order = Pizza, Burger, Coke'''
    # print(f"Order_For: {Order_For}")

# Output: Order_For: John Doe
#         Customer_Order = Pizza, Burger, Coke

######################################################################################################################

# Indexing and slicing strings
#Rule: The first character of a string has index 0, the second character has index 1, and so on.
#Trick: The last character of a string has index -1, the second last character has index -2, and so on.

    # Order_For = 'John Doe'
    # print(f"First character: {Order_For[0]}")
    # print(f"Last character: {Order_For[-1]}")
    # print(f"Substring: {Order_For[0:4]}")
    # print(f"Substring: {Order_For[5:]}")
    # print(f"reversed string: {Order_For[::-1]}")

# Output:
# First character: J   
# Last character: e
# Substring: John
# Substring: Doe
# reversed string: eoD nhoJ

# Explanation: The first character of the string is accessed using index 0, 
# the last character is accessed using index -1, 
# and a substring is obtained by slicing the string from index 0 to 4 (excluding index 4).
# and a substring is obtained by slicing the string from index 5 to the end of the string.
# The reversed string is obtained by slicing the string with a step of -1, which means that the string is traversed from the end to the beginning.

########################################################################################################################

# Encoding and decoding strings
# Strings can be encoded to bytes using the encode() method and decoded back to strings using the decode() method.
    # Order_For = 'John Doe'
    # encoded_string = Order_For.encode('utf-8')
    # print(f"Encoded string: {encoded_string}")

    # decoded_string = encoded_string.decode('utf-8')
    # print(f"Decoded string: {decoded_string}")    



########################################################################################################################

# String tricks and tips
# Strings can be concatenated using the + operator and repeated using the * operator.

# Example of strings concatenation and repetition
    # Order_For = 'John' + ' ' + 'Doe'
    # print(f"Order_For: {Order_For}")

# output: Order_For: John Doe

# Output: Order_For: John Doe

    # order_For = ('John' + ' ' ) * 3
    # print(f"order_For: {order_For}")

# Output: order_For: John John John



#  python ".\python\01 Data Types In Python\03_Strings.py"