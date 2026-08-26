# Q2) Write a program to obtain gradient of an image. 

import cv2
import numpy as np

img = cv2.imread("kidney.tif", 0)

Gx=np.array([[-1, 0, 1],
               [-2, 0, 2],
               [-1, 0, 1]])

Gy=np.array([[-1, -2, -1],
               [ 0,  0,  0],
               [ 1,  2,  1]])

gx=cv2.filter2D(img, cv2.CV_64F, Gx)
gy=cv2.filter2D(img, cv2.CV_64F, Gy)

gradient=np.sqrt(gx**2 + gy**2)
gradient=np.clip(gradient, 0, 255).astype(np.uint8)

gx=cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=3)
gy=cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=3)

gradient_inbuilt=np.sqrt(gx**2+gy**2)
gradient_inbuilt=np.clip(gradient_inbuilt, 0, 255).astype(np.uint8)

cv2.imshow("Original", img)
cv2.imshow("Gradient", gradient)
cv2.imshow("Inbuilt Function", gradient_inbuilt)

cv2.waitKey(0)
cv2.destroyAllWindows()