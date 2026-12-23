import cv2,numpy as np,matplotlib.pyplot as plt
I=cv2.imread("image.png",0); h,w=I.shape
K=np.array([[1,2,1],[2,4,2],[1,2,1]])/16
B=cv2.filter2D(I,-1,K)
X=np.array([[-1,0,1],[-2,0,2],[-1,0,1]])
Y=np.array([[-1,-2,-1],[0,0,0],[1,2,1]])
Gx=np.zeros((h,w)); Gy=np.zeros((h,w))
for i in range(1,h-1):
 for j in range(1,w-1):
  P=B[i-1:i+2,j-1:j+2]
  Gx[i,j]=np.sum(P*X); Gy[i,j]=np.sum(P*Y)
M=np.hypot(Gx,Gy); A=np.arctan2(Gy,Gx)*180/np.pi%180
E=np.zeros((h,w))
for i in range(1,h-1):
 for j in range(1,w-1):
  a=A[i,j]
  p,q=(M[i,j-1],M[i,j+1]) if a<22.5 or a>=157.5 else (M[i-1,j+1],M[i+1,j-1]) if a<67.5 else (M[i-1,j],M[i+1,j]) if a<112.5 else (M[i-1,j-1],M[i+1,j+1])
  if M[i,j]>=p and M[i,j]>=q:E[i,j]=M[i,j]
S=np.where(E>=100,255,np.where(E>=50,100,0)).astype(np.uint8)
for i in range(1,h-1):
 for j in range(1,w-1):
  if S[i,j]==100:S[i,j]=255 if np.any(S[i-1:i+2,j-1:j+2]==255) else 0
plt.imshow(S,cmap="gray");plt.title("Canny");plt.axis("off");plt.show()
