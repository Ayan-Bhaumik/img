import cv2, numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("greyscale.png")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
v = np.unique(gray)
if np.all(np.isin(v, [0, 255])):
    typ = "Binary"
elif np.array_equal(img[:,:,0], img[:,:,1]) and np.array_equal(img[:,:,1], img[:,:,2]):
    typ = "Grayscale"
else:
    typ = "Color"
print("Image Type:", typ)
plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)); plt.title(typ); plt.axis("off"); plt.show()
