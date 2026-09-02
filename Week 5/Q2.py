# Create binary images using thresholding methods.

import cv2
import matplotlib.pyplot as plt


img = cv2.imread("pyramid.png", 0)


_, binary = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)


_, binary_inv = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY_INV)


_, otsu = cv2.threshold(
    img, 0, 255,
    cv2.THRESH_BINARY + cv2.THRESH_OTSU
)


adaptive = cv2.adaptiveThreshold(
    img,
    255,
    cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
    cv2.THRESH_BINARY,
    11,
    2
)


plt.figure(figsize=(12, 8))

plt.subplot(2, 3, 1)
plt.title("Original")
plt.imshow(img, cmap="gray")
plt.axis("off")

plt.subplot(2, 3, 2)
plt.title("Binary Threshold")
plt.imshow(binary, cmap="gray")
plt.axis("off")

plt.subplot(2, 3, 3)
plt.title("Binary Inverse")
plt.imshow(binary_inv, cmap="gray")
plt.axis("off")

plt.subplot(2, 3, 4)
plt.title("Otsu Threshold")
plt.imshow(otsu, cmap="gray")
plt.axis("off")

plt.subplot(2, 3, 5)
plt.title("Adaptive Threshold")
plt.imshow(adaptive, cmap="gray")
plt.axis("off")

plt.tight_layout()
plt.show()