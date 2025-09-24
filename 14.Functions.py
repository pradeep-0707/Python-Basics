#FUNCTION
# A FUNCTION ISA BLOCK OF CODE THAT PERFORMS A SPECIFIC TASK
# IT ALLOWS US TO GROUP INSTRUCTIONS TOGETHOER AND REUSE THEM WHEN EVERWE NEED
#INSTED OF WRIGHTING THE SAME CODE AGAIN AND AGAIN , WE JUST DEFINE A FUNCTION ONCE AND CALL IT WHENEVER REQUIRED
#SYNTAX
# def function_name(parameters):
#     return Value
# function_name()

#example:
# def greet():
#     print("hello world")

#calling a function:
#calling a function means tekking python to run the code insted of a function using it's name followed by paranthes().
#if the function needs input(parameter),we provide values(argument) inside the paranthes
#when we call afunction , pythojn jumps to the function , excutes it's code and then comes back to continue the programe.
# def greet(name,branch):
    # print("hello world")

# MANTHESH---------

#AGGREGATE FUNCTIONS:
# A= np.array([1,2,3,4,5])
# #sum():
# print(np.sum(A))
# #mean():
# print(np.mean(A))
# #max():
# print(np.max(A))
# #min():
# print(np.min(A))
# #median():
# print(np.median(A))
# #std():
# print(np.std(A))

#matreix operations:
# Mat1 = np.array([[1,2,3],[4,5,6],[7,8,9]])
# Mat2 = np.array([[9,8,7],[6,5,4],[3,2,1]])
# print(Mat1)
# print(Mat2)
# print(Mat1+Mat2)
# print(Mat2+Mat1)
# print(Mat1*2)
# print(Mat1*Mat2)
# #dot():
# print(np.dot(Mat1,Mat2))
# #transpose():
# print(np.transpose(Mat1))

#types of functions arguments:

#A.position arguments:
#when we pass arguments in the same order as the function parameter,
#they are called positin arguments.
#here the order(position) is very important.
# def greet(rollno,name):
#     print("Hello world",name,"your rollno is",rollno)
# greet("M0","manthesh")

# b.keyboard arguments:
#when we pass values or arguments by wrighting the parameter(variable = value),
#they are called as key arguments.
# def greet(rollno,name):
#         print("Hello world",name,"your rollno is",rollno)
# greet(name= "manthesh",rollno="M0")

#C.DEFALT ARGUMENTS
#when a parameter has defalt values(assing the values in parameter) in
#the function definition,it becomes a defalt argument.
# def greet(name="student"):
    # print("hello world",name)
# greet()
# greet(name="pradeep")

#d.varible length argument:
# some times we dont know how many arguments will passed to a function
# python provides two special ways to handle this:
# collects multiple values into a tuple.
# L = 10,20,30,40,50
# def sum1(*List1):
#     sum2=0
#     for i in range(len(List1)):
#         sum2 = sum2+List1[i]
#     print(sum2)
#     print(type(List1))
# sum1(10,20,30,40,50)    

# 2.**kwargs:(keyword Variable-Length Arguments)
# Collects multiple key=value pair into a dictionary.
# def details(**info):
    # for i,j in info.items():
        # print(i,":",j)
# details(Name="Pradeep",Rollno="Q6",Branch="CSM")

# Scope of the variable:
# The scope of a variable means the part of the program where that variable can be accesed or used.
x = 10
def var1():
    y = 5
    print("inside var1 function",x,y)
var1()
def var2():
    print("inside var2 function",x)
var2()
print("outside fuction",x)
print("hello world")
