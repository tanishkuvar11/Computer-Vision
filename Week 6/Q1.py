# Hough Transform

import cv2
import numpy as np
import matplotlib.pyplot as plt

img=cv2.imread("pyramid.png")

gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

edges=cv2.Canny(gray,50,150,apertureSize=3)

lines=cv2.HoughLinesP(
    edges,
    rho=1,
    theta=np.pi/180,
    threshold=100,
    minLineLength=50,
    maxLineGap=10
)

result=img.copy()

if lines is not None:
    for line in lines:
        x1,y1,x2,y2=line.flatten()

        cv2.line(result,(x1,y1),(x2,y2),(0,255,0),2)

plt.figure(figsize=(12,6))

plt.subplot(1,2,1)
plt.imshow(cv2.cvtColor(img,cv2.COLOR_BGR2RGB))
plt.title("Original Image")
plt.axis("off")

plt.subplot(1,2,2)
plt.imshow(cv2.cvtColor(result,cv2.COLOR_BGR2RGB))
plt.title("Lines Detected using Hough Transform")
plt.axis("off")

plt.show()