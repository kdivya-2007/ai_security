import cv2
video=cv2.VideoCapture(0)
face_cascade=cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
eye_cascade=cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
id=input("enter your id :")
count=0
while True:
    ret,frame=video.read()
    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    faces=face_cascade.detectMultiScale(gray,1.3,5)
    for(x,y,w,h) in faces:
        count=count+1
        cv2.imwrite('datasets/user.'+str(id)+"."+str(count)+".jpg",gray[y:y+h,x:x+w])
        cv2.rectangle(frame,(x,y),(x+w,y+h),(255,0,0),5)
        roi_gray=gray[y:y+w,x:x+w]
        roi_color=frame[y:y+h,x:x+w]
        eyes=eye_cascade.detectMultiScale(roi_gray,1.3,5)
        for(ex,ey,ew,eh) in eyes:
            cv2.rectangle(roi_color,(ex,ey),(ex+ew,ey+eh),(0,255,0),5)

    cv2.imshow("My Camera", frame)
    # if cv2.waitKey(1)==ord('s'):
    #     cv2.imwrite("owner.jpg",frame)    
    # if cv2.waitKey(1)==ord('q'):
    #     break
    cv2.waitKey(1)
    if count>500:
        break
video.release()
cv2.destroyAllWindows()
print(ret)
print("dataset collection done........")
# img=cv2.imread("owner.jpg")
# cv2.imshow("display",img)
# cv2.waitKey(0)