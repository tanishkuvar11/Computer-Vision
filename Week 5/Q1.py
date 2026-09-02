# Canny edge detection algorithm.

import cv2
import numpy as np
import matplotlib.pyplot as plt


def create_gaussian_kernel(kernel_size, sigma):
    if kernel_size % 2 == 0:
        kernel_size += 1

    radius = kernel_size // 2

    x, y = np.mgrid[
        -radius:radius + 1,
        -radius:radius + 1
    ]

    normal = 1 / (2.0 * np.pi * sigma ** 2)

    kernel = normal * np.exp(
        -(x ** 2 + y ** 2) / (2.0 * sigma ** 2)
    )

    return kernel / np.sum(kernel)


def sobel(img):
    img = img.astype(np.float32)

    Kx = np.array([
        [-1, 0, 1],
        [-2, 0, 2],
        [-1, 0, 1]
    ], dtype=np.float32)

    Ky = np.array([
        [-1, -2, -1],
        [0, 0, 0],
        [1, 2, 1]
    ], dtype=np.float32)

    padded = np.pad(img, 1, mode='edge')

    h, w = img.shape

    grad_x = np.zeros((h, w), dtype=np.float32)
    grad_y = np.zeros((h, w), dtype=np.float32)

    for i in range(h):
        for j in range(w):
            region = padded[i:i + 3, j:j + 3]

            grad_x[i, j] = np.sum(region * Kx)
            grad_y[i, j] = np.sum(region * Ky)

    magnitude = np.sqrt(grad_x ** 2 + grad_y ** 2)

    angle = np.arctan2(grad_y, grad_x) * 180 / np.pi
    angle[angle < 0] += 180

    return grad_x, grad_y, magnitude, angle


def non_maximum_suppression(magnitude, angle):
    h, w = magnitude.shape

    nms = np.zeros((h, w), dtype=np.float32)

    for i in range(1, h - 1):
        for j in range(1, w - 1):

            direction = angle[i, j]

            if (0 <= direction < 22.5) or (157.5 <= direction <= 180):
                before = magnitude[i, j - 1]
                after = magnitude[i, j + 1]

            elif 22.5 <= direction < 67.5:
                before = magnitude[i - 1, j + 1]
                after = magnitude[i + 1, j - 1]

            elif 67.5 <= direction < 112.5:
                before = magnitude[i - 1, j]
                after = magnitude[i + 1, j]

            else:
                before = magnitude[i - 1, j - 1]
                after = magnitude[i + 1, j + 1]

            if magnitude[i, j] >= before and magnitude[i, j] >= after:
                nms[i, j] = magnitude[i, j]

    return nms


def double_threshold(img, weak=75, strong=255,
                     weak_ratio=0.1, strong_ratio=0.5):

    high_threshold = img.max() * strong_ratio
    low_threshold = img.max() * weak_ratio

    result = np.zeros_like(img, dtype=np.uint8)

    strong_pixels = img >= high_threshold
    weak_pixels = (img >= low_threshold) & (img < high_threshold)

    result[strong_pixels] = strong
    result[weak_pixels] = weak

    return result, weak, strong


def hysteresis(img, weak=75, strong=255):
    h, w = img.shape

    result = img.copy()

    for i in range(1, h - 1):
        for j in range(1, w - 1):

            if result[i, j] == weak:

                neighborhood = result[
                    i - 1:i + 2,
                    j - 1:j + 2
                ]

                if np.any(neighborhood == strong):
                    result[i, j] = strong
                else:
                    result[i, j] = 0

    return result


def Canny_detector(img, weak_th=None, strong_th=None):

    
    if len(img.shape) == 3:
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    else:
        gray = img.copy()

   
    kernel = create_gaussian_kernel(5, 1.4)

    blurred = cv2.filter2D(
        gray.astype(np.float32),
        -1,
        kernel
    )

    
    gx, gy, magnitude, angle = sobel(blurred)

    
    nms = non_maximum_suppression(
        magnitude,
        angle
    )

    
    if weak_th is None:
        weak_th = 0.1

    if strong_th is None:
        strong_th = 0.5

    high_threshold = nms.max() * strong_th
    low_threshold = nms.max() * weak_th

    result = np.zeros_like(nms, dtype=np.uint8)

    weak = 125
    strong = 255

    result[nms >= high_threshold] = strong

    result[
        (nms >= low_threshold) &
        (nms < high_threshold)
    ] = weak

    hysteresis_res = hysteresis(result)
    

    
    return blurred, magnitude, result, low_threshold, high_threshold, hysteresis_res



img = cv2.imread("pyramid.png", 0)

if img is None:
    print("Image cannot be loaded")
    exit(0)

blurred, magnitude, result, low_threshold, high_threshold, h_res = Canny_detector(img)

plt.figure(figsize=(15, 5))


plt.subplot(1, 6, 1)
plt.title("Input Image")
plt.imshow(img, cmap='gray')
plt.axis('off')



plt.subplot(1, 6, 2)
plt.title("Gaussian Blur")
plt.imshow(blurred, cmap='gray')
plt.axis('off')


    
plt.subplot(1, 6, 3)
plt.title("Sobel Filtering")

sobel_display = cv2.normalize(
        magnitude,
        None,
        0,
        255,
        cv2.NORM_MINMAX
)

plt.imshow(sobel_display, cmap='gray')
plt.axis('off')



plt.subplot(1, 6, 4)
plt.title("Canny Edges")
plt.imshow(result, cmap='gray')
plt.axis('off')

plt.subplot(1, 6, 5)
plt.title("Hysterises")
plt.imshow(h_res, cmap='gray')
plt.axis('off')



plt.subplot(1, 6, 6)
plt.title("OpenCV Canny")

api_edges = cv2.Canny(
cv2.convertScaleAbs(blurred),
threshold1=low_threshold,
threshold2=high_threshold
)

plt.imshow(api_edges, cmap='gray')
plt.axis('off')


plt.tight_layout()
plt.show()