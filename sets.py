# In Python, a Set is a built-in data type used to store multiple values in a single variable.
# A set stores unique elements (no duplicates) and is unordered.
# 
# A set is a collection of different elements written inside curly brackets {}.

# Eg:
# numbers={10,20,30,40,50}
# print(numbers)
# print(type(numbers))

# 1.Sets are unordered.
# 2.Sets do not allow duplicate values.
# 3.Sets are mutable (we can add or remove elements).
# 4.Sets do not support indexing.
# 5.Sets can store different data types.
# 6.Set elements must be immutable (hashable).

# Basic Examples:
# n={1,2,4}
# print(n)
# print(type(n))

# a={1}
# print(a)
# print(type(a))

# How to Create a Set:
# Method 1:Using curly brackets {}

# fruits={"apple","banana","gauva","pineapple"}
# print(fruits)

# schools={"Scalar","Polaris","Quad AI","Newton"}
# print(schools)

# Method 2:Using set()

# numbers=set([10,20,30,40])
# print(numbers)

# marks=set([50,70,90,65])
# print(marks)

# IMP CONCEPT:
# a={}
# b=set()           - {} creates an empty dictionary.                
# print(type(a))     - set() creates an empty set.
# print(type(b))


# Duplicate Elements in Set:
# Sets automatically remove duplicate values

# numbers={10,20,30,10,20,10,40,10}
# print(numbers)


# name={"Adarsh","Ayush","Suarbh","Adarsh","Gaurav","Adarsh"}   -They only gives unique element as a output.
# print(name)

# Accessing Elements in a Set:
# Sets do not support indexing because they are unordered.

# numbers={10,20,30,40}
# print(numbers[0])  -It gives Typeerror.

# How to access set elements:
# Using a for loop:

# numbers={10,20,30,40}
# for i in numbers:
#     print(i)    -Here,The elements are printed in no guaranteed order way

# range={1,2,3,4,5,6,7,8,9}

# for i in range:
#     print(i)


# 5.Adding Elements to a Set
# Python provides two important methods.
# -add() Adds one element to the set.

# numbers={1,2,3}
# numbers.add(4)  
# print(numbers)


# numbers={20,30,40}
# numbers.add(50)
# print(numbers)
# print(type(numbers))

# k=set()
# k.add(1)
# print(k)
# print(type(k))

# update()
# Adds multiple elements to a set.

# marks={60,70,75}
# marks.update([90,95,97])
# print(marks)

# numbers={10,20,30}
# numbers.update([40,50,60])
# print(numbers)

# Removing Elements from a Set:
# There are four important methods:
# 1.remove() Method:
# Removes the specified element.

# numbers={10,20,30,40}
# numbers.remove(30) 
# print(numbers)    Here,If the element does not exist, it raises a KeyError.
                
# marks={60,75,90,100}
# marks.remove(100)
# print(marks)

# 2.discard() Method:
# Removes the specified element.

# numbers={10,20,30,40}
# numbers.discard(40)
# print(numbers)

# a ={10, 20, 30}
# a.discard(50)
# print(a)    Here,If the element does not exist,it gives no error occurs.


# 3.pop() Method:
# Removes and returns an arbitrary element.

# a={10,20,30}
# x=a.pop()  Remember:You cannot predict which element will be removed.

# print(x)
# print(a)


# marks={70,90,95,100}
# a=marks.pop()
# print(a)
# print(marks)

# 4.clear() Method:
# Removes all elements from the set.

# a={10,20,30}
# a.clear()
# print(a)


# num={70,40,30,90}
# num.clear()
# print(num)


# Method:	     If element doesn't exist:
# remove()	     KeyError
# discard()	     No error
# pop()	         KeyError if set is empty
# clear()    	 Removes everything



# Set Operations:
# Set operations are commonly used in Python programming.

# 1.Union (|) Operation:
# Union combines all unique elements from both sets.

# A={1,2,3}
# B={4,5,6,3,2}
# print(A|B)

# X={"Pen","Book","Chair","Car"}
# Y={"Chair","Car","Bag"}
# print(X|Y)

# a={10,20,30}
# b={20,30,40,50}
# print(a.union(b))

# set1={1,2,3}
# set2={4,5,6}
# result=set1.union(set2)

# print(result)
# print(type(result))

# 2.Intersection(&) Operation:
# Intersection returns common elements from both sets
# A={1,2,3}
# B={4,5,6,3,2}
# print(A&B)

# X={"Pen","Book","Chair","Car"}
# Y={"Chair","Car","Bag"}
# print(X&Y)

# set1={10,20,30}
# set2={10,20,40,50,60}
# result=set1.intersection(set2)
# print(result)
# print(type(result))

# a={1,2,3,4}
# b={3,4,6}
# print(a.intersection(b))

# 3.Difference (-)Operation:
# Returns elements that exist in the first set but not in the second set:

# a={1,2,3,4}
# b={3,4,6}
# print(a-b)
# print(b-a)

# X={"Pen","Book","Chair","Car"}
# Y={"Chair","Car","Bag"}
# print(X-Y)
# print(Y-X)

# a={10,20,30}
# b={20,30,40,50}
# print(a-b)
# print(b-a)


# A={"Mango","Gauva","Litchi"}
# B={"Pineapple","Mango","Papaya"}

# print(A.difference(B))


# 4.Symmetric Difference(^):
# Returns elements that are Non-common elements from both set:

# A={1,2,3}
# B={4,5,6,3,2}
# print(A^B)

# X={"Pen","Book","Chair","Car"}
# Y={"Chair","Car","Bag","Shoes"}
# print(X.symmetric_difference(Y))


# Some Other Operations:
# issubset():Checks whether a set is a subset

# A={1,2,3,4,5}
# B={2,3,4}
# print(B.issubset(A)) -It gives output in Boolean 


# X={30,40,50,60}
# Y={30,40}
# print(Y.issubset(X))


# Superset(issuperset):
# if every element of Set A is present in Set B, then B is called a superset of A.
# Checks whether A contains all elements of B.

# X={1,2,3,4,5}
# Y={3,4,5}
# print(X.issuperset(Y))

# A={10,40,50,70}
# B={10,50,70}
# print(B.issuperset(A)) -It gives False


# Disjoint(isdisjoint):
# Checks whether two sets have no common elements.

# X = {1,2,5,6}
# Y = {3,4}
# print(X.isdisjoint(Y))

# A={10,20,30,40}
# B={60,80,95,45}
# print(A.isdisjoint(B))

# A={15,30,45,60}
# B={30,60,90,120}
# print(A.isdisjoint(B))

# Frozen Set (frozenset):
# A frozenset is an immutable version of a set.
# It means you cannot add or remove elements after creating it.
# a={10,20,30}
# b=frozenset([10, 20, 30])
# print(b)

# b.add(50)
# print(b)  -It raises an AttributeError because frozenset is an immutable set.

# x={2,4,6,8,10}
# y=frozenset([2,4,6,8,10])
# print(y)


# What Type of Elements Can a Set Store:
# Sets can contain immutable (hashable) elements.
# Valid elements:
# Integer
# Float
# String
# Tuple (if all its elements are hashable)

# Eg1:
# set={2,5.5,"Quad AI",(1,2)}
# print(set)

# Eg2:
# set={10,50.5,"Hello Adarsh",(3,4,5)}
# print(set)

# Invalid elements: Because they are mutable elements
# List
# Dictionary
# Set

# Eg1:
# set={1[1,2,3],[4,5,6]}
# print(set)  -It gives typeerror 

# Eg2:
# set={{"Name:","Adarsh","City:","Habibi Dubai"}}
# print(set)  - It also gives Typeerror


# Copy() of sets:
# a={10,20,30}
# b=a.copy()
# print(b)

# x={40,50,60}
# y=x.copy()
# print(x)
