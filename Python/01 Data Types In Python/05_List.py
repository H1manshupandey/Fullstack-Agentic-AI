## python ".\python\01 Data Types In Python\05_List.py"

# A list is an ordered, mutable collection. "Mutable" means its contents can be
# changed after the list is created. A list can hold values of different types.
# Lists are written with square brackets, with items separated by commas.

# Create lists containing integers, strings, and mixed data types.
integer_list = [1, 2, 3, 4, 5]
print(f"Integer list: {integer_list}")

string_list = ["apple", "banana", "cherry"]
print(f"String list: {string_list}")

mixed_list = [1, "apple", 3.14, True]
print(f"Mixed list: {mixed_list}")

# Output:
# Integer list: [1, 2, 3, 4, 5]
# String list: ['apple', 'banana', 'cherry']
# Mixed list: [1, 'apple', 3.14, True]

########################################################################################################################

# Indexing starts at 0: index 0 is the first item. Negative indexes count
# backward from the end: index -1 is the last item.
my_list = [1, 2, 3, 4, 5, 2]

print(f"First item: {my_list[0]}")
print(f"Last item: {my_list[-1]}")

# Output:
# First item: 1
# Last item: 2

########################################################################################################################

# A slice includes its start index but excludes its end index. Therefore,
# [1:4] returns items at indexes 1, 2, and 3. A step of -1 reverses the order.
print(f"Slice from index 1 to 3: {my_list[1:4]}")
print(f"Reversed list using slicing: {my_list[::-1]}")

# Output:
# Slice from index 1 to 3: [2, 3, 4]
# Reversed list using slicing: [2, 5, 4, 3, 2, 1]

########################################################################################################################

# List methods and the len() built-in function:
# - len() returns the number of items.
# - count() returns how many times a value appears.
# - index() returns the first matching index, or raises ValueError if not found.
# - index(value, start, end) searches from start up to, but not including, end.
print(f"Length of list: {len(my_list)}")
print(f"Count of 2: {my_list.count(2)}")
print(f"Index of 3: {my_list.index(3)}")
print(f"Index of 2 from index 2: {my_list.index(2, 2)}")
print(f"Index of 2 from index 2 to 6: {my_list.index(2, 2, 6)}")

# Output:
# Length of list: 6
# Count of 2: 2
# Index of 3: 2
# Index of 2 from index 2: 5
# Index of 2 from index 2 to 6: 5

########################################################################################################################

# Methods that modify a list change it in place. These methods return None
# unless noted; print the list afterward to see the change.

# append(value) adds one value to the end of the list.
append_list = [1, 2, 3]
append_list.append(4)
print(f"After append(4): {append_list}")

# extend(iterable) adds each item from another iterable to the list.
extend_list = [1, 2, 3]
extend_list.extend([4, 5])
print(f"After extend([4, 5]): {extend_list}")

# insert(index, value) inserts a value before the given index.
insert_list = [1, 3]
insert_list.insert(1, 2)
print(f"After insert(1, 2): {insert_list}")

# remove(value) removes the first matching value. It raises ValueError if
# the value is not present.
remove_list = [1, 2, 2, 3]
remove_list.remove(2)
print(f"After remove(2): {remove_list}")

# pop(index) removes and returns the item at index. With no index, pop()
# removes and returns the last item.
pop_list = [10, 20, 30]
popped_item = pop_list.pop(1)
print(f"Item returned by pop(1): {popped_item}")
print(f"List after pop(1): {pop_list}")
popped_last_item = pop_list.pop()
print(f"Item returned by pop(): {popped_last_item}")
print(f"List after pop(): {pop_list}")

# reverse() reverses the list in place.
reverse_list = [1, 2, 3]
reverse_list.reverse()
print(f"After reverse(): {reverse_list}")

# sort() sorts the list in place. Use reverse=True for descending order.
sort_list = [3, 1, 2]
sort_list.sort()
print(f"After sort(): {sort_list}")
sort_list.sort(reverse=True)
print(f"After sort(reverse=True): {sort_list}")

# copy() returns a shallow copy. Changes to the copied outer list do not
# add or remove items from the original list.
original_list = [1, 2, 3]
copied_list = original_list.copy()
copied_list.append(4)
print(f"Original list after copying: {original_list}")
print(f"Copied list after append(4): {copied_list}")

# clear() removes all items from the list.
clear_list = [1, 2, 3]
clear_list.clear()
print(f"After clear(): {clear_list}")

# Output:
# After append(4): [1, 2, 3, 4]
# After extend([4, 5]): [1, 2, 3, 4, 5]
# After insert(1, 2): [1, 2, 3]
# After remove(2): [1, 2, 3]
# Item returned by pop(1): 20
# List after pop(1): [10, 30]
# Item returned by pop(): 30
# List after pop(): [10]
# After reverse(): [3, 2, 1]
# After sort(): [1, 2, 3]
# After sort(reverse=True): [3, 2, 1]
# Original list after copying: [1, 2, 3]
# Copied list after append(4): [1, 2, 3, 4]
# After clear(): []

########################################################################################################################

# Other built-in functions that work with lists:
# - reversed() produces items in reverse order; list() makes the result a list.
# - sorted() returns a new sorted list and leaves my_list unchanged.
# - sum(), max(), and min() calculate the total, largest, and smallest values.
#   These numeric operations require items that can be compared or added.
# - all() is True when every test is True; any() is True when at least one is.
print(f"Reversed list using reversed(): {list(reversed(my_list))}")
print(f"Sorted list: {sorted(my_list)}")
print(f"Sorted list in reverse order: {sorted(my_list, reverse=True)}")
print(f"Sum of list: {sum(my_list)}")
print(f"Maximum value: {max(my_list)}")
print(f"Minimum value: {min(my_list)}")
print(f"All items are greater than 0: {all(item > 0 for item in my_list)}")
print(f"Any item is greater than 4: {any(item > 4 for item in my_list)}")

# Output:
# Reversed list using reversed(): [2, 5, 4, 3, 2, 1]
# Sorted list: [1, 2, 2, 3, 4, 5]
# Sorted list in reverse order: [5, 4, 3, 2, 2, 1]
# Sum of list: 17
# Maximum value: 5
# Minimum value: 1
# All items are greater than 0: True
# Any item is greater than 4: True

########################################################################################################################

# A list comprehension creates a new list from an iterable.
# The optional if clause filters which items are included.
print(f"Each item doubled: {[item * 2 for item in my_list]}")
print(f"Items greater than 2 doubled: {[item * 2 for item in my_list if item > 2]}")
# Two for clauses create every left/right pair in iteration order.
print(
    "Products of every pair: "
    f"{[left * right for left in my_list for right in my_list]}"
)
# The if clause keeps only pairs where both values are greater than 2.
print(
    "Products of pairs where both items are greater than 2: "
    f"{[left * right for left in my_list for right in my_list if left > 2 and right > 2]}"
)

# Output:
# Each item doubled: [2, 4, 6, 8, 10, 4]
# Items greater than 2 doubled: [6, 8, 10]
# Products of every pair: [1, 2, 3, 4, 5, 2, 2, 4, 6, 8, 10, 4, 3, 6, 9, 12, 15, 6, 4, 8, 12, 16, 20, 8, 5, 10, 15, 20, 25, 10, 2, 4, 6, 8, 10, 4]
# Products of pairs where both items are greater than 2: [9, 12, 15, 12, 16, 20, 15, 20, 25]


## python ".\python\01 Data Types In Python\05_List.py"