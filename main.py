import cv2
import numpy as np

# Start webcam
cap = cv2.VideoCapture(0)

mode = "original"   # default mode

while True:
    ret, frame = cap.read()
    if not ret:
        break

    output = frame.copy()

    # Apply modes
    if mode == "red":
        output[:, :, 1] = 0  # remove green
        output[:, :, 2] = 0  # remove blue

    elif mode == "green":
        output[:, :, 0] = 0  # remove blue
        output[:, :, 2] = 0  # remove red

    elif mode == "blue":
        output[:, :, 0] = 0  # remove green
        output[:, :, 1] = 0  # remove red

    elif mode == "sobel":
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
        sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
        sobel = cv2.magnitude(sobelx, sobely)
        output = cv2.convertScaleAbs(sobel)

    elif mode == "canny":
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        output = cv2.Canny(gray, 100, 200)

    # Display result
    cv2.imshow("Real-Time Image Processing", output)

    key = cv2.waitKey(1) & 0xFF

    # Keyboard controls
    if key == ord('r'):
        mode = "red"
    elif key == ord('g'):
        mode = "green"
    elif key == ord('b'):
        mode = "blue"
    elif key == ord('s'):
        mode = "sobel"
    elif key == ord('c'):
        mode = "canny"
    elif key == ord('o'):
        mode = "original"
    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
