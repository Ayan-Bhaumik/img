import cv2
import matplotlib.pyplot as plt
img = cv2.imread("image.png", 0)
Gx = [[-1,0,1],[-2,0,2],[-1,0,1]]
Gy = [[-1,-2,-1],[0,0,0],[1,2,1]]
out = img.copy()
for i in range(1, img.shape[0]-1):
    for j in range(1, img.shape[1]-1):
        x = y = 0
        for a in range(3):
            for b in range(3):
                p = int(img[i+a-1, j+b-1])
                x += p * Gx[a][b]
                y += p * Gy[a][b]
        out[i,j] = min(255, int((x*x+y*y)**0.5))
plt.subplot(121); plt.imshow(img, cmap="gray"); plt.title("Original"); plt.axis("off")
plt.subplot(122); plt.imshow(out, cmap="gray"); plt.title("Sobel"); plt.axis("off")
plt.show()
