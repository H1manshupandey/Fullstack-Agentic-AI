


# Everything in python is a object
# Every object in python has an identity, a type and a value. The id() function returns the identity of an object. The type() function returns the type of an object. 
# The value of an object is the data associated with it.

## Mutable and Immutable Objects

# Mutable objects are objects whose value can be changed after they are created. 
# Immutable objects are objects whose value cannot be changed after they are created.

# Mutablility and immutability are important concepts in python because they affect how objects are stored in memory and how they can be used in programs.
# It is always checked using identity of the object. If the identity of the object changes, then it is mutable. 
# If the identity of the object does not change, then it is immutable.
# Never use mutable objects as default values for function arguments. This can lead to unexpected behavior and bugs in your code.

# Note: In python, integers, floats, strings, tuples and frozensets are immutable objects. 

amount = 1000
print(f"initial amount: {amount}")

amount = 2000
print(f"new amount: {amount}")



print(f"identity of amount: {id(1000)}")
print(f"identity of amount: {id(2000)}")

# We are changing the refrence of the variable amount to a new object with a new value. 
# The identity of the object has changed, so the object is mutable.

# Note: Lists, sets and dictionaries are mutable objects.

FullName = set()

print(f"FullName: {FullName}  identity of FullName: {id(FullName)}")

FullName.add("John")

print(f"FullName: {FullName}  identity of FullName: {id(FullName)}")

FullName.add("Doe")
print(f"FullName: {FullName}  identity of FullName: {id(FullName)}")

# Even though we are changing the value of the object, the identity of the object has not changed, 
# so the object is mutable.

# python ".\python\01 Data Types In Python\01_Objects_Mutable_and_Immutable.py"