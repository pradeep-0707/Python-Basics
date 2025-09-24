# COLLECTION DATA TYPES
# EXAMPLES 0  1  2  3  4 ..... n-1
# list1 = [10,20,30,40,50]#integer values
# fruits = ["apple","banana","mango"]#string values
# list2 = [10,1,20,2,30,3,40,4,50,5]#float values
# list3 = [True,False,True,True]#Bollean values
# list4 = [10,20.5,"hello",True,"false"]#Multi datatype values.
# #output
# print(list4)
#Accessing Elements:
#Accessing Elements are used to retrive the list items or values stored at a 
#Index - In python every element in a list is stored with a position number called as index .
#example:0  1  2  3  4......n-1
# list1 = [10,20,30,40,50]
# print(list1[0])
# print(list1[1])
# print(list1[2])
# print(list1[3])
# print(list1[4])
# #by negative values
# print(list1[-1])
# print(list1[-2])
# print(list1[-3])
# print(list1[-4])
#slicing in lists
#example:
# slc1 = ["prabhas","Balayya","PSPK","BOB","Bhai"]
# print(slc1[:3])
# print(slc1[1:4])
# print(slc1[-3:])
# print(slc1[-4:-1])
# print(slc1[-5:-2])
# print(slc1[3:4])
#Adding Elements in list:
#1.Appand:Add a single value at the end of the list. 
# kalkicast = ["Prabhas","kamal h","Amitha B","Deepika P",]
# print(kalkicast)
# kalkicast.append("Deesha patani")
# print(kalkicast)
# # #2.Insert:Adds a single value at the perticular position using index.
# kalkicast.insert(2,"VDK")
# print(kalkicast)
# # #3.Extending:Adds multiple
# kalkicast.extend(["Anudeep","Mrunal T","bujji"])
# print(kalkicast)
# #Removing Elements in list
# #Removing the items in the list in different ways
# # 1.remove():Removes or Deletes the first occurence of the specific items
# kalkicast.remove("Mrunal T")
# print(kalkicast)
# # 2.pop():deletes the items from list at the particular position 
# kalkicast.pop(6)
# print(kalkicast)
# # 3.clear():Deletes the all items from the list
# kalkicast.clear()
# print(kalkicast)
# #Changing the Elements:
# kalkicast[1] = "sandeep R V"
# print(kalkicast)
#Mathematical Operations in lists
#1.Concatenation:ions the two lists together in one lists
# a=[1,2]
# b=[3,4]
# c = a+b
# print(c)
#2.repeatition:Repeats the elements of a list multiple times
# a=["pradeep"]
# n=int(input("Enter the n value:"))
# b = a*n
# print(b) 

# searching and checking:
# we can check if an elements or values exists in a list or not:
# it is a membership operator,which represent the value if the elements exists in the lists.
# a=[2,4,6,8,10,12,14]
# if 2 in a:
#     print("yes item is present in the list")
# # not in operator:
# print(3 not in a)
# # Index(): which gives the position of the first occurrence of an element or value.
# print(a.index(8)) #3
# count():which gives the number of elements in the lists.
# a =[2,4,6,8,10,12,14]
# cnt = 0
# print(a.count(8))
# cnt=0
# for i in range(10):
#     if i == 8:
#         cnt = cnt+1
# print(cnt)

# sorting: sort()
# st =[1,5,3,6,8,9,7]
# st.reverse()
# st.sort()
# print(st)
# st.reverse()
# print(st)
# st1=[25,8,4,7,10]
# st1.sort(reverse=True)# 25 10 8 7 4

# copying the list:
"""copying creates the new list with the same elements , so changes in the new list do not effect
the original list."""
# frd1 = ["A","C","D","A","D","B","B","C","C","D","D"]
# frd2 =frd1.copy()
# frd2[2]="B"
# print(frd2)

# Built-in function with loops:
# python programming provides many ready-made functions to work with the items
# st = [25,12,5,31,13,18,7,45,8,55,68]
# st.sort()
# # len():Return the number of elements
# print(len(st)) #11
# # max(): Return the maximum elements from the list.
# print(max(st)) #68
# #min(): Return the minimum elements from the list.
# print(min(st)) #5
# #sum(): Return the total sum of all numeric elements.
# print(sum(st)) #287
# a = "Hello world to the python programming"
# b =a.split()
# print(b) # ['Hello', 'world', 'to', 'the', 'python', 'programming']

#Multiple values using input data to,the list
# a = list(map(int, input("Enter the multiple values:").split())) # 10 20 30 40 50
# a.sort()
# print(a) # [10,20,30,40,50] # integer values

# b = input("enter the multiple values:")
# print(b)

#Traversing a list:
#Accessing the elements using a loop
# car = ["Thar","jaguar","audi","bmw"]
# # index   0       1       2     3
# for car in range(0,4):
#     print("cars",car)
    
# # Using index with for loop:
# cars = ["Thar","jaguar","audi","bmw"]
# a = len(cars)
# for i in range(0,a):
#     print("car",i,cars[i])
    
# # Adding elements using for loop:
# list1 = [1, 2, 3, 4]
# b=len(list1)
# for i in range(0,b):
#     print(i,list1[i])

# # Adding elements using for loop:
# list1 = []
# n = int(input("Enter the number of list value: "))
# for i in range(0,n):
#     a = input("Enter the list value: ")
#     list1.append(a)
# print(list1)

# list2 = []
# n = int(input("Enter n values: "))
# for i in range(0,n):
#     a=input("Enter the names:")
#     list2.append(a)
# print(list2)

# # give the input value to the lists from 0 to 10
# list1 =[]
# n = int(input("enter the number oflist value: "))
# for i in range(1,n):
#     list1.append(i)
# print(list1)

# list1 = [10,20,30,40,50]
# sum = 0
# for i in list1:
#     sum = sum + i
# print(sum)

# list1 = [10,20,30,40,50]
# sum = 1
# for i in list1:
#     sum = sum*i
# print(sum)

# Convert ["p","y","t","h","o","n"] to python
# list1 =["p","y","t","h","o","n"]
# sum=""
# for i in list1:
#     sum = sum+i
# print(sum)

# finding maximum and minimum values without using max() and min()
# list1 = [7,18,12,17,10,31,45,23,229,227]
# list1.sort()
# print(list1)
# print("Maximum of list:",list1[9])
# print("minimum value of list:",list1[0])

# list1 = [52,7,18,12,31,45,17,10,23,229,227]
# max1 =list1[0]
# min1 = list1[0]
# for num in list1:
#     if num>max1:
#         max1 = num
#     if num<min1:
#         min1 = num
# print(max1)
# print(min1)

# searching for an element in a list:
# Names=["Mallareddy","Revanthreddy","Modi","Rahul Gandhi","KCR"]
# Searching_name=input("Enter the name to be found: ")
# found = False
# for i in Names:
#     if Searching_name == i:
#         found=True
        
# if found:
#     print("Yes")
# else:
#     print("No")

# Count even and odd numbers:
# numbers =[7,18,12,31,45,17,10,23,229,227]
# # o  =  7
# # e  =  3
# evn_cnt=0
# odd_cnt=0
# for i in range(len(numbers)):
#     if numbers[i]%2==0:
#         evn_cnt += 1 
#     else:
#         odd_cnt += 1
    
# print("Numbers of even numbers are: ",evn_cnt)
# print("Numbers of odd numbers are: ",odd_cnt)

# # Reversing a list without reverse:
# list1 = [7,10,12,17,18,23,31,45,229,227]
# # ind =  0  1  2  3  4  5  6  7  8   9
# l = len(list1)
# r_list =[]
# for i in range(l-1,-1,-1):
#     r_list.append(list1[i])
# print(r_list)

# # Removing all negative numbers using loop
# numbers =[-56,-9,2,-8,-30,45,23,-19,72,-55,-18,7]
# positive_list=[]
# for i in range(len(numbers)):
#     if numbers[i]>0:
#         positive_list.append(numbers[i])
# print(positive_list)

# Multiply each element in the list:
list1 =[1,2,3,4,5,6]
multiply_list =[]
m = int(input("Enter the m value: "))
for i in range(len(list1)):
    if list1[i]*m:
        multiply_list.append(list1[i]*m)
print(multiply_list)
