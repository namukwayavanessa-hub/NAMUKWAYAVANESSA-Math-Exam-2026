import pandas as pd
import numpy as np 
# #question 1(a)
# x=np.array([[25 ,2],
#             [5 ,26],
#             [3 ,7]])
# print(x)
# x=np.shape([[25 ,2],
#             [5 ,26],
#             [3 ,7]])
# print("The shape of matrix x is ",x)

# #question1(a)
# #A transpose  of a matrix is where the colums are changed into rows and rows into columns
# x=np.transpose([[25 ,2],
#             [5 ,26],
#             [3 ,7]])
# print("The transpose of matrix x is",x)

# #question1(b)
# x=np.array([[25 ,2],
#             [5 ,26],
#             [3 ,7]])
# scalar= 3
# result=3* x
# print("The new n-darray of x scaled up by integer 3 is " ,result)

#question1(c)
#multiplication of A and x
#For multiplication the number of columns in matrix A must be equal to number of rows in matrix x
A=np.array([[3 , 4],
            [5 ,6],
            [7 ,8]])
#matrixA is a 3 by 2 matrix while matrix x is a 3 by 2 matrix so we cant multipy them . 
# In order to multiply them we get the transpose of x to make it a 2by 3 matrix.
x=np.transpose([[25 ,2],
            [5 ,26],
            [3 ,7]])
product=A.dot(x)
print("The product of matrices Ax is " , product)

#question1(d)
#linalg stands for linear alger
B= product
print(B)
array=np.linalg.inv(B)
print("The inverse of matrix Ax is " ,array)