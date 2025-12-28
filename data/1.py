import cv2
import numpy as np
from cv2 import waitKey

a=cv2.imread("hesiqi.png")
cv2.imshow("r",a)

waitKey()

cv2.imwrite("./hesiqi_again.png",a)