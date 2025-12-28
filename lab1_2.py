import cv2
import numpy as np
import re

pic_array=["./data/pic1.txt","./data/pic2.txt","./data/pic3.txt"]

for pic in pic_array:

    with open(pic,"r",encoding="utf-8") as f:
        line1=f.readline()
        numbers = map(int,re.findall(r'\d+', line1))

        width,height,channel,intn,_=numbers

        rate=1
        if(pic=="./data/pic2.txt"):
            rate=255
        else:
            rate=1


        print(width,height,channel)
        array = np.zeros((height, width * channel), dtype=np.uint8)

        lines=f.readlines()

        for i,line in enumerate(lines):

            pixel_values=line.strip().split(',')
            for j,value in enumerate(pixel_values):
                value=int(value)

                array[i,j]=int(value*rate)

        array=array.reshape(height,width,channel)

        cv2.namedWindow("image",cv2.WINDOW_NORMAL)

        cv2.imshow("image",array)

        cv2.imwrite(pic.replace("txt","png"),array)

        cv2.waitKey()
