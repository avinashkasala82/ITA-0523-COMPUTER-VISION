import cv2

# Read image
img = cv2.imread("IMAGE.webp")

if img is None:
    print("Image not found")
    exit()

# Apply Gaussian Blur
blur = cv2.GaussianBlur(img, (15, 15), 0)

# Display images
cv2.imshow("Original Image", img)
cv2.imshow("Gaussian Blur Image", blur)

cv2.waitKey(0)
cv2.destroyAllWindows()
