# Q3) Write a simple program to extract the RGB values of a pixel
import cv2

img=cv2.imread("sample.png")

x=int(input('Enter value of x: '))
y=int(input('Enter value of y: '))

b,g,r=img[y,x]

print(f'RGB of pixel ({x},{y}): {r}, {g}, {b}')