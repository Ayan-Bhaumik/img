import cv2, matplotlib.pyplot as plt
img = cv2.imread("noisy.png",0)
# Without function
out1 = img.copy()
for i in range(1,img.shape[0]-1):
    for j in range(1,img.shape[1]-1):
        a = [img[x,y] for x in range(i-1,i+2) for y in range(j-1,j+2)]
        out1[i,j] = sorted(a)[4]
# With function
out2 = cv2.medianBlur(img,3)
plt.subplot(131); plt.imshow(img,cmap="gray"); plt.title("Original"); plt.axis("off")
plt.subplot(132); plt.imshow(out1,cmap="gray"); plt.title("Without"); plt.axis("off")
plt.subplot(133); plt.imshow(out2,cmap="gray"); plt.title("With"); plt.axis("off")
plt.show()
