# Q2) Write a simple program to read and display a video file
import cv2

# Open the video
cap=cv2.VideoCapture('C:\\Users\\STUDENT\\Downloads\\file_example_MP4_640_3MG.mp4')

# Read and display frames
while True:
    ret, frame=cap.read()
    cv2.imshow("Video", frame)
    if cv2.waitKey(1) & 0xFF==ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()