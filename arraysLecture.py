# array declaration Example
#import array
import array as arr
from array import*
import numpy as np
"""

my_array = arr.array('i', [5,7,11,14])
for i in my_array:
    print(i)
"""

"""
#A program to create an array to store the characters of word 'Abrar' and display all characters.
my_array2 = arr.array('u', ['A','b','r','a','r'])
for i in my_array2:
    print(i)

print(my_array2[2])
"""
"""
#Finding the Length of an Array
import array as arr
a = arr.array('d', [1.1,2.1,3.1])
print(len(a))
"""
"""
#adding element to an array
#import array as arr
a = arr.array('d', [1.1,2.1,3.1])
a.append(3.4)
print("Array a = ", a )

b = arr.array('d', [2.1, 3.2, 4.6])
b.extend([4.5, 3.6, 7,2])
print ("Array b = ", b)

c = arr.array('d', [1.1,2.1,3.1])
c.insert(2, 3.4)
print("Array c =", c)
"""
"""
#Removing / Deleting elements of an Array
ar = arr.array('d', [1.1, 2.2, 3.8,3.1, 3.7])
print("Pop last element: ", ar.pop())
print("Pop 4th element: ", ar.pop(3))
ar.remove(1.1)
print(ar)

"""
"""
#Array Concatenation
e = arr.array('d', [1.1, 2.1,3.1,2.6, 7.8])
f= arr.array('d', [3.7,8.6])
g= e+f
print("Array g = ", g)
"""
"""
#Slicing an Array
A = arr.array('d', [1.1,2.1,3.1,2.6,7.8])
print(A[0:3])

x = ('i', [10,20,30,40,50,60,70,80,90])
print(x[1:4])
print(x[1::2])
print(x[:8:2])
print(x[-1::])
print(x[::-1])
print(x[:-5:-1])
print(x[-5::])
"""
"""
#Looping through an Array using for loop
l = arr.array('d',[1.1,2.2,3.8, 3.1, 3.7])
print("All values: ")
for i in l:
    print(i)

"""
"""
#Looping through an Array using while loop
k = arr.array('d',[1.1,2.2,3.8, 3.1, 3.7])
v = 0
while v < len(k):
    print(k[v])
    v = v+1
"""
"""
#Accessing Array Using Index: by for loop
aa = array('i',[34,56,-12,44] )
n = (len(aa))
for i in range(n):
    print(aa[i],'\t', end = '')

"""
"""
#Accessing Array Using Index: by while loop
bb = array('i',[34,56,-12,44] )
z = len(bb)
i = 0
while i < z:
    print(bb[i], '\t', end = '')
    i+=1

"""
"""
#Sorting of an Array
cc = array('i',[34,56,-12,44] )
vv = sorted(cc)
for x in vv:
    print(x)

"""
"""
#Sorting of an Array
mm = array('i',[34,56,-12,44] )
nn = sorted(mm, reverse=True)
for x in mm:
    print(x)

"""
"""
#Programming Example
xx = array('i', [10,20,30,40,50,60,70,80,90])
sum = 0
for i in xx[2:5]:
    sum = sum + i

print(sum)
"""

#Example 1D Array
import numpy as np
dd = np.array([10,20,30,40,50])
print(dd)

#Example 2D Array
zz= np.array([[10,20,30], [40,50,60], [70,80,90]])
print(zz)

#Example 3D Array
dd = np.array([[[1,2,3],[4,5,6], [7,8,9]],
               [[9,8,7], [6,5,4], [3,2,1]],
               [[1,2,3], [4,5,6],[7,8,9]]])
print(dd)

"""
#Searching Element in an Array
rr = arr.array('i',[1,2,3,1,2,5])
print("The created array is = ", end = "")
for i in range(0,6):
    print(rr[i], end = "")

print("\r")
print("The index of 1st occurrence of 2 is: ", end = "")
print(rr.index(2))
print("The index of 1st occurrence of 1 is: ", end = "")
print(rr.index(1))
"""