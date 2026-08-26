# Q1) Write a program to read an image and perform unsharp masking. 

import cv2
import numpy as np

img=cv2.imread('breast_digital_Xray.tif')

kernel=np.array([[1, 2, 1],
    [2, 4, 2],
    [1, 2, 1]], dtype=float) / 16

blur=cv2.filter2D(img, -1, kernel)

mask=img.astype(float)-blur
sharp=img.astype(float)+1.5*mask

sharp=np.clip(sharp, 0, 255).astype(np.uint8)

blur_inbuilt=cv2.GaussianBlur(img, (3, 3), 0)
sharp_inbuilt=cv2.addWeighted(img, 2.5, blur_inbuilt, -1.5, 0)

cv2.imshow("Original", img)
cv2.imshow("Unsharp Masked", sharp)
cv2.imshow("Using Inbuilt", sharp_inbuilt)

cv2.waitKey(0)
cv2.destroyAllWindows()