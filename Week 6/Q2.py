# Region Growing

import cv2
import numpy as np
import matplotlib.pyplot as plt

img=cv2.imread("pyramid.png",0)

segmented=np.zeros_like(img)

threshold=40

# Choose a seed point
seed_x=200
seed_y=250

seed_value=int(img[seed_x,seed_y])

stack=[(seed_x,seed_y)]

segmented[seed_x,seed_y]=255

neighbors=[
    (-1,-1),(-1,0),(-1,1),
    (0,-1),        (0,1),
    (1,-1),(1,0),(1,1)
]

while stack:
    x,y=stack.pop()

    for dx,dy in neighbors:
        nx=x+dx
        ny=y+dy

        if 0<=nx<img.shape[0] and 0<=ny<img.shape[1]:

            if segmented[nx,ny]==0:

                if abs(int(img[nx,ny])-seed_value)<threshold:
                    segmented[nx,ny]=255
                    stack.append((nx,ny))

plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
plt.imshow(img,cmap="gray")
plt.plot(seed_y,seed_x,"ro")
plt.title("Original Image with Seed")
plt.axis("off")

plt.subplot(1,2,2)
plt.imshow(segmented,cmap="gray")
plt.title("Region Growing")
plt.axis("off")

plt.show()