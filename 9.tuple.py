# example:
# coordinates = ("x","y")
# My_tuple =(10,20,30)
# print(My_tuple)
# print(type(My_tuple))

# # creating a tuple:
# # empty tuple
# Et = ()
# # tuple with numbers:
# N = (1,2,3,4,5,6)
# # tuple with strings:
# S = ("A","B","C","a","b","c")
# # tuple with mixed datatypes:
# M =(24,3.14,"A","C","True",False)
# # tuple with single element:
a=10
print(type(a))
b =[10]
print(type(b))
c=(10,)
print(type(c))

# Accessing Elements:
# Tuple uses index values to access elements:
# A =(10,20,30,40)
# #i   0  1  2  3
# #-i -4 -3 -2 -1
# print(A[0]) #10
# print(A[1]) #20
# print(A[2]) #30
# print(A[3]) #40
# print(A[-1]) #40
# print(A[-2]) #30
# print(A[-3]) #20
# print(A[-4]) #10

# Slicing the tuple:
# Extracts part of the tuple using start index and end index
# ([start index:end index])
# In tuple it will print before the end index value
# A = (10,20,30,40)
# #i    0  1  2  3
# #-i  -4 -3 -2 -1
# print(A[1:3]) # 20 30 
# print(A[-2]) # 30 
# print(A[-3:-1]) # 20 30 

# Changing the values:
# Tuples are imutable, So we cannot change the values. 
# A = (10,20,30,40)
# A[1] = 50
# print(A)
# # append():
# A.append(50)
# print(A)

# Length in tuple:
# max:
# min:
# # sum:
# tup1 = (1,2,3,4,5,6,7,7,7,8)
# print(len(tup1)) # 10
# concatination
# Repetation

# Searching and checking:
# in operator:
# not in operator:
# index():
# count():
# Sorting and Reversing:
# Iterating tuple using for loop:
