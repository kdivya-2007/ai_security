import cv2
import numpy as np
from PIL import Image
import os
recognizer=cv2.face.LBPHFaceRecognizer_create()
path="datasets"
def getImageId(path):
    imagepath=[os.path.join(path,f) for f in os.listdir(path)]
    faces=[]
    ids=[]
    for imagepaths in imagepath:
        faceImage=Image.open(imagepaths).convert('L')
        faceNp=np.array(faceImage)
        Id=(os.path.split(imagepaths)[-1].split(".")[1])
        Id=int(Id)
        faces.append(faceNp)
        ids.append(Id)
        cv2.imshow("training",faceNp)
        cv2.waitKey(1)
    return ids,faces
Ids,facesdata=getImageId(path) 
recognizer.train(facesdata,np.array(Ids))
recognizer.write("trainer.yml")
cv2.destroyAllWindows()
print("training completed......")

