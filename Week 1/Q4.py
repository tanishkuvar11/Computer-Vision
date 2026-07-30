# Q4) Write a simple program to draw a rectangle
import cv2

img=cv2.imread('sample.png')
img_rect=img.copy()

cv2.rectangle(img_rect, (230, 46), (41, 34), color=(0, 300, 0), thickness=2)
cv2.imshow('Rectangle', img_rect)

cv2.waitKey(0)
cv2.destroyAllWindows()