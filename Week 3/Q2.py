# Write a program to read an input image, reference image, and perform histogram specification.

import cv2
import numpy as np
import matplotlib.pyplot as plt

input_img=cv2.imread("washed_out_pollen_image.tif")
reference_img=cv2.imread("breast_digital_Xray.tif")

input_hist=cv2.calcHist([input_img], [0], None, [256], [0, 256]).ravel()
reference_hist=cv2.calcHist([reference_img], [0], None, [256], [0, 256]).ravel()

input_cdf=input_hist.cumsum()
reference_cdf=reference_hist.cumsum()

input_cdf=input_cdf/input_cdf[-1]
reference_cdf=reference_cdf/reference_cdf[-1]

mapping=np.zeros(256, dtype=np.uint8)

for i in range(256):
    mapping[i]=np.argmin(np.abs(reference_cdf-input_cdf[i]))

output_img=mapping[input_img]

plt.figure(figsize=(12, 4))

plt.subplot(1, 3, 1)
plt.imshow(input_img)
plt.title("Input Image")
plt.axis("off")

plt.subplot(1, 3, 2)
plt.imshow(reference_img)
plt.title("Reference Image")
plt.axis("off")

plt.subplot(1, 3, 3)
plt.imshow(output_img)
plt.title("Histogram Specified Image")
plt.axis("off")

plt.show()