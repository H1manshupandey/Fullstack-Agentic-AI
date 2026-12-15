## Operators Overloading and Bytearray in python

# normal_fruits = ["Apple", "Banana", "Mango"]
# exotic_fruits = ["Strawberry", "Cranberry"]

# fruits = normal_fruits + exotic_fruits

# print(f"List of all fruits {fruits}")

# # Output : List of all fruits ['Apple', 'Banana', 'Mango', 'Strawberry', 'Cranberry']

# ###############################################################################################################

# subjects = [ "Monkey", "Wants"]
# objects = ["Banana"] * 3

# print(f"Adding Both Lists : {subjects + objects}")
# print(f" Only objects is : {objects }")

# # Output : Adding Both Lists : ['Monkey', 'Wants', 'Banana', 'Banana', 'Banana']
# # Output :  Only objects is : ['Banana', 'Banana', 'Banana']

#################################################################################################################

# Bytearray 
# # Bytearray is List with single item only
# my_list = ["Banana"]
# my_bytearray = bytearray(b"Banana")
# print(f""" my_list : {my_list} ||
# my_bytearry : {my_bytearray}""")

# Output :  my_list : ['Banana'] ||my_bytearry : bytearray(b'Banana')

# Advantage of Bytearray
my_bytearray = bytearray(b"Banana")
my_bytearray.replace(b"Ba", b"Baba")
print(f" My_ByteArray Fails :: {my_bytearray}")

# It doesnt works because it always returns a new array

my_bytearray=my_bytearray.replace(b"Ba", b"Baba")
print(f" My_ByteArray Pass :: {my_bytearray}")

# Output :  My_ByteArray Fails :: bytearray(b'Banana')
# My_ByteArray Pass :: bytearray(b'Babanana')

## python ".\python\01 Data Types In Python\06_Operator_Overloading_and_Bytearray.py"