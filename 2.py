import cv2
import matplotlib.pyplot as plt

image = cv2.cvtColor(cv2.imread("image.png"), cv2.COLOR_BGR2RGB)
plt.figure(figsize=(8, 6))
plt.subplot(221); plt.imshow(image); plt.title("Original"); plt.axis("off")
plt.subplot(222); plt.imshow(image[:, :, 0], cmap="Reds"); plt.title("Red"); plt.axis("off")
plt.subplot(223); plt.imshow(image[:, :, 1], cmap="Greens"); plt.title("Green"); plt.axis("off")
plt.subplot(224); plt.imshow(image[:, :, 2], cmap="Blues"); plt.title("Blue"); plt.axis("off")
plt.show()
