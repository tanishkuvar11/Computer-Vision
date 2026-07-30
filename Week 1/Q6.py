# Q6) Write a simple program to rotate an image
import cv2

img=cv2.imread('sample.png')

img_rotated=cv2.rotate(img, cv2.ROTATE_180)
cv2.imshow('Rotated', img_rotated)

cv2.waitKey(0)
cv2.destroyAllWindows()