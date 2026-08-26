# Write a program to apply identity kernel (page 11) to the image and display output

import cv2
import numpy as np
import matplotlib.pyplot as plt

img=cv2.imread('kidney.tif', 0)

kernel1=np.array([[0, 0, 0],
                    [0, 1, 0],
                    [0, 0, 0]])

identity=cv2.filter2D(src=img, ddepth=-1, kernel=kernel1)

plt.figure(figsize=(10,5))

plt.subplot(1, 2, 1)
plt.imshow(img, cmap='gray')
plt.title('Original')
plt.axis('off')

plt.subplot(1, 2, 2)
plt.imshow(identity, cmap='gray')
plt.title('Identity Kernel')
plt.axis('off')

plt.show()