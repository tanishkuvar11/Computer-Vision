# Q4) Write a program to detect edges in a image.

import cv2
import numpy as np

img=cv2.imread("washed_out_pollen_image.tif", 0)

Gx=np.array([[-1, 0, 1],
               [-2, 0, 2],
               [-1, 0, 1]])

Gy=np.array([[-1, -2, -1],
               [ 0,  0,  0],
               [ 1,  2, 1]])

h, w=img.shape
edge=np.zeros((h, w))

for i in range(1, h-1):
    for j in range(1, w-1):

        region=img[i-1:i+2, j-1:j+2]

        gx=np.sum(region*Gx)
        gy=np.sum(region*Gy)

        edge[i, j]=np.sqrt(gx**2+gy**2)

edge=np.clip(edge, 0, 255).astype(np.uint8)

gx=cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=3)
gy=cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=3)

sobel=np.sqrt(gx**2 + gy**2)
sobel=np.clip(sobel, 0, 255).astype(np.uint8)

cv2.imshow("Original", img)
cv2.imshow("Edges", edge)
cv2.imshow("Inbuilt Function", sobel)

cv2.waitKey(0)
cv2.destroyAllWindows()