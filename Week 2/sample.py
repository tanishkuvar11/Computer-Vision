import cv2
import numpy as np
import math

img=cv2.imread('washed_out_pollen_image.tif')

x=np.max(img)
pow2=2**math.ceil(math.log2(x))


img_negative=(pow2-1-img)

img_negative=np.array(img_negative, dtype=np.uint8)

cv2.imwrite('negative.jpg', img_negative)