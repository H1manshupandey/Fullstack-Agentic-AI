# Tuples are immutable objects in Python. Once a tuple is created, its elements cannot be changed, added, or removed.
# Tuples can be created using parentheses () or the tuple() constructor.

# Create a tuple using parentheses

    # my_tuple = (1, 2, 3, 4, 5)
    # print(f"my_tuple: {my_tuple}")

# Output: my_tuple: (1, 2, 3, 4, 5)

############################################################################################################

# Create a tuple using the tuple() constructor
    # my_tuple = tuple([1, 2, 3, 4, 5])
    # print(f"my_tuple: {my_tuple}")

# Output: my_tuple: (1, 2, 3, 4, 5)

#############################################################################################################
# Tuples variables can be unpacked into individual variables. The number of variables must match the number of elements in the tuple.

    # my_tuple = (1, 2, 3)
    # a, b, c = my_tuple
    # print(f" Firstitem: {a}, Second item: {b}, Third item: {c}")

# Output: Firstitem: 1, Second item: 2, Third item: 3

###############################################################################################################
# Tuples can be indexed and sliced using square brackets. 
# The first element of a tuple has index 0, the second element has index 1, and so on. 
# The last element of a tuple has index -1, the second last element has index -2, and so on.

    # my_tuple = (1, 2, 3, 4, 5)
    # print(f"First element: {my_tuple[0]}")
    # print(f"Last element: {my_tuple[-1]}")
    # print(f"Slice: {my_tuple[1:4]}")
    # print(f"Reversed tuple: {my_tuple[::-1]}")

# Output:
# First element: 1
# Last element: 5
# Slice: (2, 3, 4)
# Reversed tuple: (5, 4, 3, 2, 1)

##################################################################################################################

# Tuples have many built-in methods that can be used to manipulate them.
# For example, the count() method returns the number of times a specified value appears in a tuple, 
# and the index() method returns the index of the first occurrence of a specified value in a tuple.

#explanation: The count() method counts the number of times a specified value appears in a tuple.
#explanation: The index() method returns the index of the first occurrence of a specified value in a tuple.
#explanation: The index() method can also take an optional start and end parameter to specify the range of indices to search for the specified value.
#explanation: If the specified value is not found in the tuple, the index() method raises a ValueError.
#explanation: The count() method returns 0 if the specified value is not found in the tuple.
# explanation: The count() and index() methods can be used to search for values in a tuple, but they do not modify the tuple itself, since tuples are immutable.


#     my_tuple = (1, 2, 3, 4, 5, 2)
#     print(f"Count of 2: {my_tuple.count(2)}")  # example of count() method : it counts the number of times 2 appears in the tuple.
#     print(f"Index of 3: {my_tuple.index(3)}")  # example of index() method : it returns the index of the first occurrence of 3 in the tuple.
#     print(f"Index of 2: {my_tuple.index(2)}")  # example of index() method : it returns the index of the first occurrence of 2 in the tuple.
#     print(f"Index of 2 starting from index 2: {my_tuple.index(2, 2)}")  # example of index() method with start parameter : it returns the index of the first occurrence of 2 in the tuple starting from index 2.
#     print(f"Index of 2 starting from index 2 and ending at index 5: {my_tuple.index(2, 2, 5)}") # example of index() method with start and end parameters : it returns the index of the first occurrence of 2 in the tuple starting from index 2 and ending at index 5.

# Output:
# Count of 2: 2 
# Index of 3: 2
# Index of 2: 1
# Index of 2 starting from index 2: 5
# Index of 2 starting from index 2 and ending at index 5: 5 


#########################################################################################################################################

# Tuples can be nested, meaning that a tuple can contain other tuples as elements.

#     my_tuple = (1, 2, (3, 4), 5)
#     print(f"my_tuple: {my_tuple}")
#     print(f"First element of nested tuple: {my_tuple[2][0]}")  # Accessing the first element of the nested tuple
#     print(f"Second element of nested tuple: {my_tuple[2][1]}")  # Accessing the second element of the nested tuple
#     print(f"Length of nested tuple: {len(my_tuple[2])}")  # Getting the length of the nested tuple
#     print(f"Count of 3 in nested tuple: {my_tuple[2].count(3)}")  # Counting the number of times 3 appears in the nested tuple
#     print(f"Index of 4 in nested tuple: {my_tuple[2].index(4)}")  # Getting the index of the first occurrence of 4 in the nested tuple
#     print(f"Nested tuple: {my_tuple[2]}")  # Accessing the nested tuple itself


# Output: my_tuple: (1, 2, (3, 4), 5)
# First element of nested tuple: 3
# Second element of nested tuple: 4
# Length of nested tuple: 2
# Count of 3 in nested tuple: 1
# Index of 4 in nested tuple: 1
# Nested tuple: (3, 4)


##########################################################################################################################

# Tuples can be concatenated and repeated using the + and * operators, respectively.

#     my_tuple1 = (1, 2, 3)
#     my_tuple2 = (4, 5, 6)
#     concatenated_tuple = my_tuple1 + my_tuple2
#     repeated_tuple = my_tuple1 * 3
#     print(f"Concatenated tuple: {concatenated_tuple}")
#     print(f"Repeated tuple: {repeated_tuple}")

# Output:
# Concatenated tuple: (1, 2, 3, 4, 5, 6)
# Repeated tuple: (1, 2, 3, 1, 2, 3, 1, 2, 3)   

############################################################################################################################

# Tuples can be converted to lists and vice versa using the list() and tuple() constructors, respectively.

#     my_tuple = (1, 2, 3)
#     my_list = list(my_tuple)
#     print(f"my_tuple: {my_tuple}")
#     print(f"my_list: {my_list}")

# Output:
# my_tuple: (1, 2, 3)
# my_list: [1, 2, 3]

######################################################################################################################################

# Tuples can be used as keys in dictionaries, since they are immutable and hashable.

#     my_dict = {(1, 2): "value1", (3, 4): "value2"}
#     print(f"my_dict: {my_dict}")
#     print(f"Value for key (1, 2): {my_dict[(1, 2)]}")
#     print(f"Value for key (3, 4): {my_dict[(3, 4)]}")
#     print(f"Keys of my_dict: {my_dict.keys()}")

# Output:
# my_dict: {(1, 2): 'value1', (3, 4): 'value2'}
# Value for key (1, 2): value1  
# Value for key (3, 4): value2
# Keys of my_dict: dict_keys([(1, 2), (3, 4)])

############################################################################################################################

# Tuples and membership testing: You can check if an element is present in a tuple using the in operator.

#     my_tuple = (1, 2, 3, 4, 5)
#     print(f"Is 3 in my_tuple? {'Yes' if 3 in my_tuple else 'No'}")
#     print(f"Is 6 in my_tuple? {'Yes' if 6 in my_tuple else 'No'}")

# Output:
# Is 3 in my_tuple? Yes 
# Is 6 in my_tuple? No

##########################################################################################################################

# Tuples and immutability: Since tuples are immutable, you cannot change their elements after they are created.
#     my_tuple = (1, 2, 3)
#     # my_tuple[0] = 4  # This will raise a TypeError

# Output:
# TypeError: 'tuple' object does not support item assignment

############################################################################################################################

# Tuples and memory efficiency: Tuples are more memory efficient than lists, since they are immutable and have a smaller memory footprint.

#     import sys
#     my_tuple = (1, 2, 3)
#     my_list = [1, 2, 3]
#     print(f"Size of my_tuple: {sys.getsizeof(my_tuple)} bytes")
#     print(f"Size of my_list: {sys.getsizeof(my_list)} bytes")

# Output:
# Size of my_tuple: 48 bytes
# Size of my_list: 64 bytes

##########################################################################################################################

# Tuples and assignment: You can assign multiple variables at once using tuples.

#     a, b, c = (1, 2, 3)
#     print(f"a: {a}, b: {b}, c: {c}")

# Output:
# a: 1, b: 2, c: 3

# You can also use tuples to swap the values of two variables without using a temporary variable.

#     my_tuple = (1, 2)
#     a, b = my_tuple
#     print(f"a: {a}, b: {b}")

# Output:
# a: 1, b: 2

#  python ".\python\01 Data Types In Python\04_Tuples.py"