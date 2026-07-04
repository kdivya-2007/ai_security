
from telegram_alert import send_alert
import cv2
from datetime import datetime
# video=cv2.VideoCapture(0)
face_cascade=cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
eye_cascade=cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
recognizer=cv2.face.LBPHFaceRecognizer_create()
recognizer.read("trainer.yml")
name_list=[" ","Divya"]


def recognize_user():
    owner_count = 0
    unknown_count = 0
    video=cv2.VideoCapture(0)
    while True:
        ret,frame=video.read()
        if not ret:
            break
            
        gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
        faces=face_cascade.detectMultiScale(gray,1.3,5)
        for(x,y,w,h) in faces:
            serial,conf=recognizer.predict(gray[y:y+h,x:x+w])
            print(conf)

            if  conf<40:
                owner_count += 1
                cv2.rectangle(frame,(x,y),(x+w,y+h),(0,0,255),1)
                cv2.rectangle(frame,(x,y),(x+w,y+h),(50,50,255),2)
                cv2.rectangle(frame,(x,y-40),(x+w,y),(50,50,255),-1)
                cv2.putText(frame,name_list[serial],(x,y-10),cv2.FONT_HERSHEY_SIMPLEX,0.8,(255,255,255),2)
                if owner_count >= 5:
                    video.release()
                    cv2.destroyAllWindows()
                    return True
            else:
                unknown_count += 1
                cv2.rectangle(frame,(x,y),(x+w,y+h),(0,0,255),1)
                cv2.rectangle(frame,(x,y),(x+w,y+h),(50,50,255),2)
                cv2.rectangle(frame,(x,y-40),(x+w,y),(50,50,255),-1)
                cv2.putText(frame,"Unknown",(x,y-10),cv2.FONT_HERSHEY_SIMPLEX,0.8,(255,255,255),2)
                if unknown_count >= 10:
                    send_alert("⚠️ Unknown person detected!")
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    filename = f"intruders/unknown_{timestamp}.jpg"
                    saved = cv2.imwrite(filename, frame)
                    print("Saved:", saved)
                    # send_photo(filename)
                    # print(send_photo(filename))
                    video.release()
                    cv2.destroyAllWindows()
                    return False

            cv2.rectangle(frame,(x,y),(x+w,y+h),(255,0,0),5)
            roi_gray=gray[y:y+w,x:x+w]
            roi_color=frame[y:y+h,x:x+w]
            eyes=eye_cascade.detectMultiScale(roi_gray,1.3,5)
            for(ex,ey,ew,eh) in eyes:
                cv2.rectangle(roi_color,(ex,ey),(ex+ew,ey+eh),(0,255,0),5)
        frame=cv2.resize(frame,(640,480))

        
        cv2.imshow("My Camera", frame)

        if cv2.waitKey(1)==ord("q"):
            break
# video.release()
# cv2.destroyAllWindows()     

