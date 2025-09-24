# Error Handling:
# -> Errors are mistakes in a program that stop it from working correctly.
# -> Exception is a special type of error that occurs while the program is runing.
# -> Python Provides ways to handle exceptions so that the program doesn't crash suddenly.

# Types of Error:

# 1.compile-time error:  (syntax Error)
# Errors that happen when the code is not written correctly(wrong syntax) 
# 2.Logical Error:
# Errors when the program runs but gives wrong output because the logic is wrong. 
# 3.Runtime Error:  (Exceptions)
# Errors happens when the program is running.

# Types of exception in python:
# 1.ZeroDivision Error ->
# 2.Value Error ->
# 3.Index Error ->
# 4.Key Error ->
# 5.Type Error ->
# 6.FileNotFind Error ->

# # ex1
# try:
#     a=int(input("Enter the numerator: "))
#     b=int(input("ENter the Denomenator: "))
#     c=a/b
#     print(c)
# except ZeroDivisionError:
#     print("Error : Division by Zero is not possible")
    
# # ex2
# try:
#     i= 3
#     n=int(input("enter the n value: "))
#     if i%n==0:
#         print("yes,number is multiple of " , n)
#     else:
#         print("no,number not is multiple of" ,n)
# except ZeroDivisionError:  
#     print("ERROR : DIVISION BY ZERO IS NOT POSSIBLE")
    