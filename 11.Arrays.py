# Arrays in python:
# L = [10,10.5,"Hello",True]
# A = [10,20,30,40,50]
# A = [10.5,20.2,30.3,40.4,50.5]
# An Array is a collection of element of the same datatype stored in a continous memory location.
# Arrays are used to store multiple values in a single variable.
# Why Arrays?
# Easy to manage multiple values.
# Allows Faster operations like searching and storing.
# Useful in mathematical and scientific problems.
# Saves memory.
# Array VS Lists:
# Importing the array module.
import array as arr

# creating an Array:
Numbers=arr.array("i",[1,2,3,4,5])
print(type(Numbers))
print(Numbers)
#  i = integer 
#  f = float
#  u = string

# Accessing Arrays Elements:
print(Numbers[0]) #1
print(Numbers[3]) #4
print(Numbers[-1]) #5

# Adding an element in arrays:
# append():
Numbers.append(7)
print(Numbers)

# insert():
Numbers.insert(2,6)
print(Numbers)
# extend():
Numbers.extend([8,9])
print(Numbers)

# Deleting an element:
# remove():
# pop():
#
# Updating an elements:
for i in Numbers:
    print(i) #[]
# Basic Operations on Arrays:
# len():
# max():
# sum():