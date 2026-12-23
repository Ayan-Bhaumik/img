import cv2, matplotlib.pyplot as plt
img = cv2.imread("image.png", 0)

# Without function
h = [0]*256
for r in img:
    for p in r: h[p] += 1
c = [sum(h[:i+1]) for i in range(256)]
m = min(c)
eq = [(x-m)*255//(img.size-m) for x in c]
out = img.copy()
for i in range(img.shape[0]):
    for j in range(img.shape[1]): out[i,j] = eq[img[i,j]]
h1 = [0]*256
for r in out:
    for p in r: h1[p] += 1

# With function
out2 = cv2.equalizeHist(img)
h2 = cv2.calcHist([out2],[0],None,[256],[0,256])
plt.subplot(221); plt.imshow(out,cmap="gray"); plt.title("Without"); plt.axis("off")
plt.subplot(222); plt.plot(h1)
plt.subplot(223); plt.imshow(out2,cmap="gray"); plt.title("With"); plt.axis("off")
plt.subplot(224); plt.plot(h2)
plt.show()
