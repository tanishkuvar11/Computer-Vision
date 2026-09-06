# Region Splitting and Merging

import cv2
import numpy as np
import matplotlib.pyplot as plt

img=cv2.imread("pyramid.png",0)

if img is None:
    print("Error: Image not found")
    exit()

height,width=img.shape

split_threshold=25
merge_threshold=20
min_size=16

regions=[]


def split_region(x,y,w,h):

    region=img[y:y+h,x:x+w]

    if np.std(region)<split_threshold or w<=min_size or h<=min_size:
        regions.append((x,y,w,h))

    else:
        w2=w//2
        h2=h//2

        split_region(x,y,w2,h2)
        split_region(x+w2,y,w-w2,h2)
        split_region(x,y+h2,w2,h-h2)
        split_region(x+w2,y+h2,w-w2,h-h2)


split_region(0,0,width,height)


labels=np.zeros((height,width),dtype=np.int32)
region_means=[]

for i,(x,y,w,h) in enumerate(regions):

    labels[y:y+h,x:x+w]=i

    region=img[y:y+h,x:x+w]
    region_means.append(np.mean(region))

region_means=np.array(region_means)


n=len(regions)
parent=np.arange(n)


def find(x):
    while parent[x]!=x:
        parent[x]=parent[parent[x]]
        x=parent[x]
    return x


def union(a,b):

    root_a=find(a)
    root_b=find(b)

    if root_a!=root_b:
        parent[root_b]=root_a


left=labels[:,:-1]
right=labels[:,1:]

mask=left!=right

pairs=np.column_stack((
    left[mask],
    right[mask]
))

top=labels[:-1,:]
bottom=labels[1:,:]

mask=top!=bottom

vertical_pairs=np.column_stack((
    top[mask],
    bottom[mask]
))

pairs=np.vstack((pairs,vertical_pairs))

pairs=np.sort(pairs,axis=1)
pairs=np.unique(pairs,axis=0)


for a,b in pairs:

    if abs(region_means[a]-region_means[b])<merge_threshold:
        union(a,b)


split_result=np.zeros_like(img)

for i,(x,y,w,h) in enumerate(regions):
    split_result[y:y+h,x:x+w]=int(region_means[i])


roots=np.array([find(i) for i in range(n)])

pixel_roots=roots[labels]

root_values=np.unique(roots)

final_result=np.zeros_like(img)

for root in root_values:

    mask=pixel_roots==root

    mean_value=np.mean(img[mask])

    final_result[mask]=int(mean_value)


plt.figure(figsize=(15,5))

plt.subplot(1,3,1)
plt.imshow(img,cmap="gray")
plt.title("Original Image")
plt.axis("off")

plt.subplot(1,3,2)
plt.imshow(split_result,cmap="gray")
plt.title("Region Splitting")
plt.axis("off")

plt.subplot(1,3,3)
plt.imshow(final_result,cmap="gray")
plt.title("Splitting and Merging")
plt.axis("off")

plt.show()