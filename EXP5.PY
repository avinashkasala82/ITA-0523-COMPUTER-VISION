import cv2
import matplotlib.pyplot as plt

# Read image
img = cv2.imread("IMAGE.webp")

if img is None:
    print("Image not found")
    exit()

# Function to analyze histogram
def analyze_histogram(image):

    colors = ('b', 'g', 'r')
    labels = ('Blue', 'Green', 'Red')

    plt.figure(figsize=(10, 5))

    for color, label in zip(colors, labels):

        hist = cv2.calcHist(
            [image], [colors.index(color)],
            None, [256], [0, 256]
        )

        plt.plot(hist, color=color, label=label)

    plt.title("Color Histogram Analysis")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Number of Pixels")
    plt.legend()
    plt.grid()
    plt.show()


# Call function
analyze_histogram(img)