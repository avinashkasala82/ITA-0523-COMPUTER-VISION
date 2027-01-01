import cv2
import numpy as np

# Read image
img = cv2.imread("IMAGE.webp")

if img is None:
    print("Image not found")
    exit()

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Apply histogram equalization
equalized = cv2.equalizeHist(gray)

# Combine images
result = np.hstack((gray, equalized))

# Display images
cv2.imshow("Original Grayscale and Equalized Image", result)

cv2.waitKey(0)
cv2.destroyAllWindows()