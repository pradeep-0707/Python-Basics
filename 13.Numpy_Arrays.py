# Numpy:
# Numpy(Numerical python) is a python library used for scientific and mathematical computing.
# It provides:
# -> Powerful array objects(more effective than python lists.)
# -> vectorized operators (Fast element-wise calculations.)
# -> Support for linear aigebra, statistics, Random numbers, operations etc...
import numpy as np
A=np.arrray([1,2,3,4,5])
L = [1,2,3,4,5]
print(A+6)
print(A-1)
print(A*2)
print(A/2)
print(A//2)
print(A**6)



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
Mat1 = np.array([[1,2,3],[4,5,6],[7,8,9]])
Mat2 = np.array([[9,8,7],[6,5,4],[3,2,1]])
print(Mat1)
print(Mat2)
print(Mat1+Mat2)
print(Mat2+Mat1)
print(Mat1*2)
print(Mat1*Mat2)
#dot():
print(np.dot(Mat1,Mat2))
#transpose():
print(np.transpose(Mat1))