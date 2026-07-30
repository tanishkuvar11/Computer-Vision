# Q1) Write a simple program to read, display and write an image
import cv2

# Read:
img=cv2.imread("C:\\Users\\STUDENT\\Downloads\\ai_slop.png")

# Display:
cv2.imshow('image', img)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Write:
cv2.imwrite("D:\\Tanish 240962540 FCV\\Week 1\\sample.png", img)