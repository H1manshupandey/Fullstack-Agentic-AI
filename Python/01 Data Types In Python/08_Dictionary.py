
# Dictionaries in Python
# A dictionary stores data as key-value pairs. A key is used to look up its
# value, just like a word is used to look up its meaning in a real dictionary.
# Dictionaries are mutable, ordered, and can contain values of different types.
# Keys must be unique and hashable, but values can be any Python object.

# Create a dictionary with string keys and different value types.
student = {
    "name": "Aman",
    "age": 20,
    "is_enrolled": True,
    "subjects": ["Python", "Database"],
}
print(f"Student dictionary: {student}")

# Output:
# Student dictionary: {'name': 'Aman', 'age': 20, 'is_enrolled': True, 'subjects': ['Python', 'Database']}

########################################################################################################################

# Dictionaries can also be created with dict().
student_from_dict = dict(name="Riya", age=21, is_enrolled=True)
print(f"Dictionary created with dict(): {student_from_dict}")

# A list of key-value pairs can be converted into a dictionary.
country_codes = dict([("India", "IN"), ("Japan", "JP"), ("France", "FR")])
print(f"Dictionary created from pairs: {country_codes}")

# An empty dictionary is created with {} or dict().
empty_dictionary = {}
print(f"Empty dictionary: {empty_dictionary}")

# Output:
# Dictionary created with dict(): {'name': 'Riya', 'age': 21, 'is_enrolled': True}
# Dictionary created from pairs: {'India': 'IN', 'Japan': 'JP', 'France': 'FR'}
# Empty dictionary: {}

########################################################################################################################

# Access values by writing the key inside square brackets.
print(f"Student name: {student['name']}")
print(f"Student subjects: {student['subjects']}")

# get(key) returns the value when the key exists. If it does not exist, it
# returns None by default instead of raising a KeyError.
print(f"Age using get(): {student.get('age')}")
print(f"Missing key using get(): {student.get('phone')}")

# A default value can be supplied to get().
print(f"Missing phone with default: {student.get('phone', 'Not provided')}")

# Output:
# Student name: Aman
# Student subjects: ['Python', 'Database']
# Age using get(): 20
# Missing key using get(): None
# Missing phone with default: Not provided

########################################################################################################################

# Adding and updating dictionary items:

# Assigning a new key adds it to the dictionary.
student["phone"] = "9876543210"
print(f"After adding phone: {student}")

# Assigning an existing key updates its value.
student["age"] = 21
print(f"After updating age: {student}")

# update() adds new items and updates existing items.
student.update({"city": "Delhi", "age": 22})
print(f"After update(): {student}")

# update() also accepts keyword arguments.
student.update(country="India", grade="A")
print(f"After update() with keywords: {student}")

# Output:
# After adding phone: {'name': 'Aman', 'age': 20, 'is_enrolled': True, 'subjects': ['Python', 'Database'], 'phone': '9876543210'}
# After updating age: {'name': 'Aman', 'age': 21, 'is_enrolled': True, 'subjects': ['Python', 'Database'], 'phone': '9876543210'}
# After update(): {'name': 'Aman', 'age': 22, 'is_enrolled': True, 'subjects': ['Python', 'Database'], 'phone': '9876543210', 'city': 'Delhi'}
# After update() with keywords: {'name': 'Aman', 'age': 22, 'is_enrolled': True, 'subjects': ['Python', 'Database'], 'phone': '9876543210', 'city': 'Delhi', 'country': 'India', 'grade': 'A'}

########################################################################################################################

# Removing dictionary items:

# pop(key) removes the key and returns its value. It raises KeyError if the
# key does not exist and no default is supplied.
removed_phone = student.pop("phone")
print(f"Removed phone: {removed_phone}")
print(f"Dictionary after pop('phone'): {student}")

# A default prevents an error when the key is missing.
missing_value = student.pop("middle_name", "Not available")
print(f"pop() with a missing key: {missing_value}")

# popitem() removes and returns the last inserted key-value pair.
removed_item = student.popitem()
print(f"Item returned by popitem(): {removed_item}")
print(f"Dictionary after popitem(): {student}")

# del removes a key-value pair by key.
del student["country"]
print(f"Dictionary after del: {student}")

# clear() removes every item from the dictionary.
temporary_dictionary = {"a": 1, "b": 2}
temporary_dictionary.clear()
print(f"Dictionary after clear(): {temporary_dictionary}")

# Output:
# Removed phone: 9876543210
# Dictionary after pop('phone'): {'name': 'Aman', 'age': 22, 'is_enrolled': True, 'subjects': ['Python', 'Database'], 'city': 'Delhi', 'country': 'India', 'grade': 'A'}
# pop() with a missing key: Not available
# Item returned by popitem(): ('grade', 'A')
# Dictionary after popitem(): {'name': 'Aman', 'age': 22, 'is_enrolled': True, 'subjects': ['Python', 'Database'], 'city': 'Delhi', 'country': 'India'}
# Dictionary after del: {'name': 'Aman', 'age': 22, 'is_enrolled': True, 'subjects': ['Python', 'Database'], 'city': 'Delhi'}
# Dictionary after clear(): {}

########################################################################################################################

# Dictionary views and built-in functions:

# keys() returns all keys.
print(f"Keys: {student.keys()}")

# values() returns all values.
print(f"Values: {student.values()}")

# items() returns key-value pairs, which is useful for looping.
print(f"Items: {student.items()}")

# len() returns the number of key-value pairs.
print(f"Dictionary length: {len(student)}")

# The in operator checks whether a key exists.
print(f"Is 'name' a key? {'name' in student}")
print(f"Is 'Aman' a key? {'Aman' in student}")

# Output:
# Keys: dict_keys(['name', 'age', 'is_enrolled', 'subjects', 'city'])
# Values: dict_values(['Aman', 22, True, ['Python', 'Database'], 'Delhi'])
# Items: dict_items([('name', 'Aman'), ('age', 22), ('is_enrolled', True), ('subjects', ['Python', 'Database']), ('city', 'Delhi')])
# Dictionary length: 5
# Is 'name' a key? True
# Is 'Aman' a key? False

########################################################################################################################

# Looping through a dictionary:

# Loop through keys.
print("Keys:")
for key in student:
    print(key)

# Loop through values.
print("Values:")
for value in student.values():
    print(value)

# Loop through both keys and values.
print("Key-value pairs:")
for key, value in student.items():
    print(f"{key}: {value}")

# Output:
# Keys:
# name
# age
# is_enrolled
# subjects
# city
# Values:
# Aman
# 22
# True
# ['Python', 'Database']
# Delhi
# Key-value pairs:
# name: Aman
# age: 22
# is_enrolled: True
# subjects: ['Python', 'Database']
# city: Delhi

########################################################################################################################

# setdefault(key, default) returns the existing value when the key exists.
# If the key is missing, it adds the key with the default value and returns it.
city = student.setdefault("city", "Unknown")
print(f"Existing city: {city}")

phone = student.setdefault("phone", "Not provided")
print(f"Added phone: {phone}")
print(f"Dictionary after setdefault(): {student}")

# Output:
# Existing city: Delhi
# Added phone: Not provided
# Dictionary after setdefault(): {'name': 'Aman', 'age': 22, 'is_enrolled': True, 'subjects': ['Python', 'Database'], 'city': 'Delhi', 'phone': 'Not provided'}

########################################################################################################################

# copy() creates a shallow copy. The outer dictionaries are independent, but
# nested mutable objects are shared between the original and the copy.
original = {"name": "Aman", "subjects": ["Python", "Database"]}
copied = original.copy()
copied["name"] = "Riya"
copied["subjects"].append("AI")

print(f"Original dictionary: {original}")
print(f"Shallow copy: {copied}")

# copy.deepcopy() copies nested mutable objects as well.
from copy import deepcopy

deep_copied = deepcopy(original)
deep_copied["subjects"].append("Cloud")
print(f"Original after deep copy change: {original}")
print(f"Deep copy: {deep_copied}")

# Output:
# Original dictionary: {'name': 'Aman', 'subjects': ['Python', 'Database', 'AI']}
# Shallow copy: {'name': 'Riya', 'subjects': ['Python', 'Database', 'AI']}
# Original after deep copy change: {'name': 'Aman', 'subjects': ['Python', 'Database', 'AI']}
# Deep copy: {'name': 'Aman', 'subjects': ['Python', 'Database', 'AI', 'Cloud']}

########################################################################################################################

# Dictionaries can be merged with | or update().
basic_details = {"name": "Aman", "age": 20}
contact_details = {"email": "aman@example.com", "phone": "9876543210"}

merged_dictionary = basic_details | contact_details
print(f"Merged with |: {merged_dictionary}")

# When both dictionaries contain the same key, the right-hand dictionary wins.
updated_details = {"name": "Aman", "age": 20} | {"age": 21, "city": "Delhi"}
print(f"Merged with duplicate key: {updated_details}")

# Output:
# Merged with |: {'name': 'Aman', 'age': 20, 'email': 'aman@example.com', 'phone': '9876543210'}
# Merged with duplicate key: {'name': 'Aman', 'age': 21, 'city': 'Delhi'}

########################################################################################################################

# Dictionary comprehensions create dictionaries from iterables.
numbers = [1, 2, 3, 4, 5]

squares = {number: number ** 2 for number in numbers}
print(f"Number-to-square dictionary: {squares}")

# The optional if clause filters items.
even_squares = {number: number ** 2 for number in numbers if number % 2 == 0}
print(f"Even-number squares: {even_squares}")

# A dictionary can be transformed by swapping keys and values.
original_codes = {"India": "IN", "Japan": "JP"}
swapped_codes = {value: key for key, value in original_codes.items()}
print(f"Swapped dictionary: {swapped_codes}")

# Output:
# Number-to-square dictionary: {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
# Even-number squares: {2: 4, 4: 16}
# Swapped dictionary: {'IN': 'India', 'JP': 'Japan'}

########################################################################################################################

# Nested dictionaries store structured data.
school = {
    "student_1": {
        "name": "Aman",
        "marks": {"Python": 92, "Database": 88},
    },
    "student_2": {
        "name": "Riya",
        "marks": {"Python": 95, "Database": 91},
    },
}

print(f"Aman's Python marks: {school['student_1']['marks']['Python']}")
print(f"Riya's database marks: {school['student_2']['marks']['Database']}")

# Output:
# Aman's Python marks: 92
# Riya's database marks: 91

########################################################################################################################

# Useful tips and tricks:

# 1. Use get() when a missing key should not stop the program.
score = {"Python": 90}
print(f"Missing Java score: {score.get('Java', 0)}")

# 2. Use setdefault() when a missing key should be initialized.
groups = {}
groups.setdefault("students", []).append("Aman")
groups.setdefault("students", []).append("Riya")
print(f"Grouped students: {groups}")

# 3. Use fromkeys() to create a dictionary with the same initial value.
default_scores = dict.fromkeys(["Python", "Java", "C++"], 0)
print(f"Default scores: {default_scores}")

# 4. Use sorted() with items() to display a dictionary in key order.
prices = {"Banana": 40, "Apple": 80, "Mango": 60}
print(f"Prices sorted by key: {sorted(prices.items())}")

# 5. Use a dictionary to count repeated values.
colors = ["red", "blue", "red", "green", "blue", "red"]
color_counts = {}
for color in colors:
    color_counts[color] = color_counts.get(color, 0) + 1
print(f"Color counts: {color_counts}")

# 6. Dictionary keys must be hashable. Lists and dictionaries cannot be keys,
# but tuples containing only hashable values can be keys.
location = {(12, 77): "Delhi"}
print(f"Tuple key dictionary: {location}")

# 7. Use defaultdict when a missing key should automatically create a value.
from collections import defaultdict

marks = defaultdict(list)
marks["Aman"].append(92)
marks["Aman"].append(88)
print(f"Defaultdict marks: {dict(marks)}")

# Output:
# Missing Java score: 0
# Grouped students: {'students': ['Aman', 'Riya']}
# Default scores: {'Python': 0, 'Java': 0, 'C++': 0}
# Prices sorted by key: [('Apple', 80), ('Banana', 40), ('Mango', 60)]
# Color counts: {'red': 3, 'blue': 2, 'green': 1}
# Tuple key dictionary: {(12, 77): 'Delhi'}
# Defaultdict marks: {'Aman': [92, 88]}


## python ".\python\01 Data Types In Python\08_Dictionary.py"