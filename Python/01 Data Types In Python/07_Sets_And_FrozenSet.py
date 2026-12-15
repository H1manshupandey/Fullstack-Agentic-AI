# Sets in Python
# Sets have a geometric view to it
# Assume 2 Groups A & B
# Union : Everything in A & B group (all non duplicate)
# Intersect : Everything common in Group A & B
# Unique : Everything that is uniques in Both Group A & B (non duplicate)

fruits = { "Apple", "Avacado","Banana", "Corn", "Mango"}
vegetables = {"Avacado", "Corn", "Potato", "Tomato"}

# Union is given by pipe operator "|"

all_items = fruits | vegetables
print(f" UNION : All the items {all_items}")
# Output: UNION : All the items {'Corn', 'Apple', 'Banana', 'Avacado', 'Tomato', 'Potato', 'Mango'}

# Output : UNION : All the items {'Apple', 'Corn', 'Avacado', 'Banana', 'Tomato', 'Mango', 'Potato'}

#########################################################################################################

# Intersection is given by and symbol "&"

common_items = fruits & vegetables
print(f" INTERSECTION : All the  common items {common_items}")
# Output: INTERSECTION : All the  common items {'Avacado', 'Corn'}

# Output :  INTERSECTION : All the  common items {'Corn', 'Avacado'}

#########################################################################################################

# Only in one set

only_fruits = fruits - vegetables
only_vegetables = vegetables - fruits

print(f"""
Only Fruits : {only_fruits},
Only Vegetable : {only_vegetables}
""")
# Output:
# Only Fruits : {'Apple', 'Mango', 'Banana'},
# Only Vegetable : {'Tomato', 'Potato'}

# Output :
# Only Fruits : {'Mango', 'Banana', 'Apple'},
# Only Vegetable : {'Potato', 'Tomato'}


###########################################################################################################

# Membership test in Sets

print(f" Is Avacado also a Fruit ?  {'Avacado' in fruits}")
print(f" Is Apple also a Vegatable ?  {'Apple' in vegetables}")
# Output:
# Is Avacado also a Fruit ?  True
# Is Apple also a Vegatable ?  False

# Output :  Is Avacado also a Fruit ?  True
#           Is Apple also a Vegatable ?  False




## python ".\python\01 Data Types In Python\07_Sets_And_FrozenSet.py"

###########################################################################################################

# Additional set methods and explanations

# Sets are unordered collections of unique values. They are mutable, so their
# contents can be changed after they are created.

# len() returns the number of unique items in a set.
print(f" Number of fruits : {len(fruits)}")
# Output: Number of fruits : 5

# Sets automatically remove duplicate values.
duplicate_numbers = {1, 2, 2, 3, 3, 3}
print(f" Set without duplicates : {duplicate_numbers}")
# Output: Set without duplicates : {1, 2, 3}

# add(value) adds one value. Adding an existing value has no effect.
added_fruit = fruits.copy()
added_fruit.add("Orange")
print(f" After add('Orange') : {added_fruit}")
# Output: After add('Orange') : {'Avacado', 'Mango', 'Corn', 'Apple', 'Orange', 'Banana'}

# update(*iterables) adds every value from one or more iterables.
updated_fruits = fruits.copy()
updated_fruits.update(["Orange", "Pear"], {"Peach"})
print(f" After update() : {updated_fruits}")
# Output: After update() : {'Avacado', 'Peach', 'Mango', 'Pear', 'Corn', 'Apple', 'Orange', 'Banana'}

# remove(value) removes a value and raises KeyError if it is absent.
removed_fruit = fruits.copy()
removed_fruit.remove("Banana")
print(f" After remove('Banana') : {removed_fruit}")
# Output: After remove('Banana') : {'Avacado', 'Mango', 'Corn', 'Apple'}

# discard(value) removes a value without raising an error if it is absent.
discarded_fruit = fruits.copy()
discarded_fruit.discard("Banana")
discarded_fruit.discard("Kiwi")
print(f" After discard() : {discarded_fruit}")
# Output: After discard() : {'Avacado', 'Mango', 'Corn', 'Apple'}

# pop() removes and returns an arbitrary item because sets are unordered.
popped_fruit = fruits.copy()
removed_item = popped_fruit.pop()
print(f" Item returned by pop() : {removed_item}")
print(f" Set after pop() : {popped_fruit}")
# Output:
# Item returned by pop() : Avacado
# Set after pop() : {'Mango', 'Corn', 'Apple', 'Banana'}

# clear() removes every item from the set.
cleared_fruits = fruits.copy()
cleared_fruits.clear()
print(f" After clear() : {cleared_fruits}")
# Output: After clear() : set()

# copy() returns a shallow copy so changes to the copy do not change the original.
copied_fruits = fruits.copy()
copied_fruits.add("Orange")
print(f" Original fruits after copy : {fruits}")
print(f" Copied fruits after add('Orange') : {copied_fruits}")
# Output:
# Original fruits after copy : {'Avacado', 'Mango', 'Corn', 'Apple', 'Banana'}
# Copied fruits after add('Orange') : {'Avacado', 'Mango', 'Corn', 'Apple', 'Orange', 'Banana'}

###########################################################################################################

# Methods that return a new set without changing the original sets:

# union(*others) returns all unique values from the set and the other iterables.
print(f" Union using method : {fruits.union(vegetables)}")
# Output: Union using method : {'Corn', 'Apple', 'Banana', 'Avacado', 'Tomato', 'Potato', 'Mango'}

# intersection(*others) returns values shared by every set.
print(f" Intersection using method : {fruits.intersection(vegetables)}")
# Output: Intersection using method : {'Avacado', 'Corn'}

# difference(*others) returns values in this set but not in the other sets.
print(f" Difference using method : {fruits.difference(vegetables)}")
# Output: Difference using method : {'Apple', 'Mango', 'Banana'}

# symmetric_difference(other) returns values found in exactly one of the sets.
print(f" Symmetric difference : {fruits.symmetric_difference(vegetables)}")
# Output: Symmetric difference : {'Apple', 'Banana', 'Tomato', 'Potato', 'Mango'}

###########################################################################################################

# In-place methods update the original set and return None.

union_update = fruits.copy()
union_update.update(vegetables)
print(f" After update(vegetables) : {union_update}")
# Output: After update(vegetables) : {'Corn', 'Apple', 'Banana', 'Avacado', 'Tomato', 'Potato', 'Mango'}

intersection_update = fruits.copy()
intersection_update.intersection_update(vegetables)
print(f" After intersection_update(vegetables) : {intersection_update}")
# Output: After intersection_update(vegetables) : {'Avacado', 'Corn'}

difference_update = fruits.copy()
difference_update.difference_update(vegetables)
print(f" After difference_update(vegetables) : {difference_update}")
# Output: After difference_update(vegetables) : {'Mango', 'Apple', 'Banana'}

symmetric_difference_update = fruits.copy()
symmetric_difference_update.symmetric_difference_update(vegetables)
print(f" After symmetric_difference_update(vegetables) : {symmetric_difference_update}")
# Output: After symmetric_difference_update(vegetables) : {'Tomato', 'Potato', 'Mango', 'Apple', 'Banana'}

###########################################################################################################

# Set comparison methods:

small_set = {"Apple", "Banana"}

# issubset(other) is True when every item is also in other.
print(f" Is small_set a subset of fruits ? {small_set.issubset(fruits)}")
# Output: Is small_set a subset of fruits ? True

# issuperset(other) is True when every item from other is present.
print(f" Is fruits a superset of small_set ? {fruits.issuperset(small_set)}")
# Output: Is fruits a superset of small_set ? True

# isdisjoint(other) is True when the sets have no items in common.
numbers = {1, 2, 3}
print(f" Are fruits and numbers disjoint ? {fruits.isdisjoint(numbers)}")
# Output: Are fruits and numbers disjoint ? True

# The equivalent operators are:
# | for union, & for intersection, - for difference,
# ^ for symmetric difference, <= for subset, >= for superset,
# and < or > for strict subset or strict superset.
print(f" Union using | : {fruits | vegetables}")
print(f" Intersection using & : {fruits & vegetables}")
print(f" Difference using - : {fruits - vegetables}")
print(f" Symmetric difference using ^ : {fruits ^ vegetables}")
print(f" Is small_set a proper subset ? {small_set < fruits}")
# Output:
# Union using | : {'Corn', 'Apple', 'Banana', 'Avacado', 'Tomato', 'Potato', 'Mango'}
# Intersection using & : {'Avacado', 'Corn'}
# Difference using - : {'Apple', 'Mango', 'Banana'}
# Symmetric difference using ^ : {'Apple', 'Banana', 'Tomato', 'Potato', 'Mango'}
# Is small_set a proper subset ? True

###########################################################################################################

# A frozenset is created with frozenset(). It is an immutable set, so it cannot
# be changed after it is created. It supports non-mutating set operations, but
# it does not provide add(), remove(), pop(), clear(), or in-place update methods.

frozen_fruits = frozenset(["Apple", "Banana", "Mango"])
print(f" Frozenset : {frozen_fruits}")
print(f" Frozenset length : {len(frozen_fruits)}")
print(f" Is Banana in frozen_fruits ? {'Banana' in frozen_fruits}")
print(f" Frozenset union : {frozen_fruits.union(vegetables)}")
print(f" Frozenset intersection : {frozen_fruits.intersection(vegetables)}")
print(f" Frozenset difference : {frozen_fruits.difference(vegetables)}")
print(f" Is frozen_fruits a subset of fruits ? {frozen_fruits.issubset(fruits)}")
# Output:
# Frozenset : frozenset({'Apple', 'Mango', 'Banana'})
# Frozenset length : 3
# Is Banana in frozen_fruits ? True
# Frozenset union : frozenset({'Tomato', 'Avacado', 'Potato', 'Mango', 'Corn', 'Apple', 'Banana'})
# Frozenset intersection : frozenset()
# Frozenset difference : frozenset({'Apple', 'Mango', 'Banana'})
# Is frozen_fruits a subset of fruits ? True

# A frozenset is hashable, so it can be used as a dictionary key or as an item
# in another set.
fruit_groups = {
    frozenset({"Apple", "Banana"}): "Tropical fruits",
    frozenset({"Corn", "Potato"}): "Starchy foods",
}
print(f" Dictionary with frozenset keys : {fruit_groups}")
# Output: Dictionary with frozenset keys : {frozenset({'Apple', 'Banana'}): 'Tropical fruits', frozenset({'Corn', 'Potato'}): 'Starchy foods'}

frozen_set_of_sets = {frozen_fruits, frozenset({"Corn", "Tomato"})}
print(f" Set containing frozensets : {frozen_set_of_sets}")
# Output: Set containing frozensets : {frozenset({'Tomato', 'Corn'}), frozenset({'Apple', 'Mango', 'Banana'})}

# The frozenset() constructor can convert another iterable to an immutable set.
from_list = frozenset([1, 2, 2, 3])
print(f" Frozenset created from a list : {from_list}")
# Output: Frozenset created from a list : frozenset({1, 2, 3})

# A mutable set cannot be used as a dictionary key or as an item in another set.
# The following code raises TypeError:
# invalid_set = {frozenset({"Apple"}), {"Banana"}}


## python ".\python\01 Data Types In Python\07_Sets_And_FrozenSet.py"