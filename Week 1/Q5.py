# Q5) Write a simple program to resize an image
import cv2
import matplotlib.pyplot as plt

# Read image
img=cv2.imread('sample.png')
img=cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

small=cv2.resize(img, (50, 50))

size=(500, 500)

images = [
    cv2.resize(small, size, interpolation=cv2.INTER_NEAREST),
    cv2.resize(small, size, interpolation=cv2.INTER_LINEAR),
    cv2.resize(small, size, interpolation=cv2.INTER_CUBIC),
    cv2.resize(small, size, interpolation=cv2.INTER_AREA),
    cv2.resize(small, size, interpolation=cv2.INTER_LANCZOS4)]

titles = [
    "Nearest Neighbor",
    "Linear",
    "Cubic",
    "Area",
    "Lanczos"]

plt.figure(figsize=(15, 8))

for i in range(5):
    plt.subplot(1, 5, i+1)
    plt.imshow(images[i])
    plt.title(titles[i])

plt.show()