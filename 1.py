import cv2
import matplotlib.pyplot as plt

image = cv2.imread("image.png")
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
plt.imshow(image_rgb); plt.title("Original Color Image"); plt.axis("off"); plt.show()
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
plt.imshow(gray, cmap="gray"); plt.title("Grayscale Image"); plt.axis("off"); plt.show()
histogram = cv2.calcHist([gray], [0], None, [256], [0, 256])
plt.plot(histogram); plt.title("Histogram"); plt.xlabel("Pixel Intensity"); plt.ylabel("Frequency"); plt.xlim([0, 256]); plt.show()
hist = [0] * 256
for row in gray:
    for pixel in row:
        hist[pixel] += 1
plt.plot(hist); plt.title("Histogram Without Function"); plt.xlabel("Pixel Intensity"); plt.ylabel("Frequency"); plt.show()
