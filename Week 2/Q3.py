import cv2
 
img = cv2.imread('washed_out_pollen_image.tif')

resized_img=cv2.resize(img, (1080, 720), interpolation=cv2.INTER_NEAREST)

cropped_image = img[80:280, 150:330]

cv2.imwrite('resized.jpg', resized_img)
cv2.imwrite("cropped.jpg", cropped_image)