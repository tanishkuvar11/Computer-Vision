# Q3) Write a program to compare box filter and gaussian filter image outputs.   

import cv2
import numpy as np
import math

img=cv2.imread("breast_digital_Xray.tif", 0)

box=np.ones((3, 3)) / 9

gaussian=np.array([[1, 2, 1],
                     [2, 4, 2],
                     [1, 2, 1]]) / 16

h, w=img.shape

box_img=np.zeros((h, w))
gaussian_img=np.zeros((h, w))

for i in range(1, h - 1):
    for j in range(1, w - 1):

        region=img[i-1:i+2, j-1:j+2]

        box_img[i, j]=np.sum(region*box)
        gaussian_img[i, j]=np.sum(region*gaussian)

box_img=box_img.astype(np.uint8)
gaussian_img=gaussian_img.astype(np.uint8)

box_inbuilt=cv2.blur(img, (3, 3))
gaussian_inbuilt=cv2.GaussianBlur(img, (3, 3), 0)

cv2.imshow("Original", img)
cv2.imshow("Box Filter", box_img)
cv2.imshow("Inbuilt Box Filter", box_inbuilt)
cv2.imshow("Gaussian Filter", gaussian_img)
cv2.imshow("Inbuilt Gaussian Filter", gaussian_inbuilt)

cv2.waitKey(0)
cv2.destroyAllWindows()