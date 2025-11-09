from PIL import Image
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import cv2
import numpy as np

img = Image.open("960px-Citronaro.jpg")

plt.imshow(img)
plt.axis('off')
plt.show()

imgWidth = img.size[0]
imgHeight = img.size[1]

imgResized = img.resize((imgWidth//2, imgHeight//2))
imgRotate = imgResized.rotate(90, expand = True) 

imgValues = np.array(imgRotate)
imgGrey = cv2.cvtColor(imgValues, cv2.COLOR_RGB2GRAY)

imgGreyValues = np.array(imgGrey)
np.set_printoptions(threshold=np.inf)
print(imgGreyValues)

plt.imshow(imgGrey, cmap = "gray")
plt.axis('off')
plt.show()