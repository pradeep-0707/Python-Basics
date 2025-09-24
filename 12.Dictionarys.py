# Dictionary:
# Dictionary is a in-built datatype, which is used to store multiple values in a single variable.
# Dictionary stores the data in the form of key values pairs.
# Loops For Dictionary:
# L=[10,20,30,40,50]

# for i in L:
#     print(i)
    
# BioData ={
#     "Name":"Pradeep",
#     "Roll_no":"Q6",
#     "Branch":"CSM",
#     "College":"MRCET"}
# # Loop to iterate the keys(by defult the Dictionary's will stores the keys value.):
# for i in BioData:
#     print(i)
# # Loops to iterate the keys using keys() method: 
# for i in BioData.keys():
#     print(i)
# # Loops to iterate the values using values() method:
# for i in BioData.values():
#     print(i)
# # Loops to iterate the items using items() method:
# for i in BioData.items:
#     print(i)
    
Students = {
    "S1":{"Name":"Pradeep","Roll_No":"Q6"},
    "S2":{"Name":"Mani","Roll_No":"Q7"},
    "S3":{"Name":"Gani","Roll_No":"Q8"}
}
print(Students["S1"]["Name"])
print(Students["S2"]["Name"])
print(Students["S3"]["Name"])
print(Students["S1"]["Roll_No"])
print(Students["S2"]["Roll_No"])
print(Students["S3"]["Roll_No"])