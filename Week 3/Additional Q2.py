# Write a program to compute convolution and correlation operations on an image neighborhood 
# (f(x,y)=[[10, 20, 30],[40, 45, 50], [55, 60, 65]]) using filter kernel which is 
# f(h)=[[1, 2, 3], [4, 5, 6], [7, 8, 9]]

import numpy as np

img=np.array([[10, 20, 30],
              [40, 45, 50],
              [55, 60, 65]])

h=np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]])

correlation=np.sum(img*h)

img_flip = np.flip(h)
convolution = np.sum(img*img_flip)

print("Correlation =", correlation)
print("Convolution =", convolution)