# K-Means Clustering

import cv2
import numpy as np
import matplotlib.pyplot as plt

img=cv2.imread("pyramid.png")

img_rgb=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)

pixels=img.reshape((-1,3))

pixels=np.float32(pixels)

K=4

criteria=(
    cv2.TERM_CRITERIA_EPS+cv2.TERM_CRITERIA_MAX_ITER,
    100,
    0.2
)

_,labels,centers=cv2.kmeans(
    pixels,
    K,
    None,
    criteria,
    10,
    cv2.KMEANS_RANDOM_CENTERS
)

centers=np.uint8(centers)

segmented=centers[labels.flatten()]

segmented=segmented.reshape(img.shape)

segmented_rgb=cv2.cvtColor(segmented,cv2.COLOR_BGR2RGB)

plt.figure(figsize=(12,6))

plt.subplot(1,2,1)
plt.imshow(img_rgb)
plt.title("Original Image")
plt.axis("off")

plt.subplot(1,2,2)
plt.imshow(segmented_rgb)
plt.title("K-Means Clustering")
plt.axis("off")

plt.show()