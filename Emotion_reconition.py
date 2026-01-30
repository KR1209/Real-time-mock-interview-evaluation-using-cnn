'''
import numpy as np
import cv2
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout, Flatten
from tensorflow.keras.layers import Conv2D
from tensorflow.keras.layers import MaxPooling2D
import os
import time


from tensorflow.keras.models import load_model
model = load_model('new_model.h5')


#model.load_weights('Tranned_model.h5')

print('\n Facial Emotion Recognition  \n')
print('\n Press \'q\' to exit the code \n')
# prevents openCL usage and unnecessary logging messages
cv2.ocl.setUseOpenCL(False)

# dictionary which assigns each label an emotion (alphabetical order)
##emotion_dict = {0: "Angry", 1: "Disgusted", 2: "Fearful", 3: "Happy", 4: "Neutral", 5: "Sad", 6: "Surprised"}
##score=[0.3,.4,.5,1,.8,.6,1]


emotion_dict = {0: "Happy", 1: "Neutral", 2: "Sad", 3: "Surprised"}
score=[1,.8,.6,1]




#File to append the emotions
#with open("emotions.txt","w") as emotion_file:
def emotion():               
        # start the webcam feed
    sc = None
    cap = cv2.VideoCapture(0)
    now = time.time()  ###For calculate seconds of video
    future = now + 10
    cnt=0
    while True:
        # Find haar cascade to draw bounding box around face
        ret, frame = cap.read()
        if not ret:
            break
        facecasc = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = facecasc.detectMultiScale(gray,scaleFactor=1.3, minNeighbors=5)

        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y-50), (x+w, y+h+10), (255, 0, 0), 2)
            roi_gray = gray[y:y + h, x:x + w]
            cropped_img = np.expand_dims(np.expand_dims(cv2.resize(roi_gray, (48, 48)), -1), 0)
            prediction = model.predict(cropped_img)
            maxindex = int(np.argmax(prediction))
            cv2.putText(frame, emotion_dict[maxindex], (x+20, y-60), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2, cv2.LINE_AA)
            text = emotion_dict[maxindex]
            sc=score[maxindex]
            #emotion_file.write(emotion_dict[maxindex]+"\n")
            #emotion_file.flush()

        cv2.imshow('Video', cv2.resize(frame,(1600,960),interpolation = cv2.INTER_CUBIC))
        cnt+=1
        if cv2.waitKey(1) & 0xFF == ord('q') or cnt==40000:
            break 

                
    #cv2.destroyAllWindows()
    cap.release()
    return sc

print(emotion())
'''




import numpy as np
import cv2
from tensorflow.keras.models import load_model
import time

# Load pre-trained model
model = load_model('new_model.h5')

print('\n Facial Emotion Recognition  \n')
print('\n Press \'q\' to exit the code \n')

# Prevent unnecessary logging
cv2.ocl.setUseOpenCL(False)

# Emotion dictionary mapping model outputs to emotions
# Ensure this matches the model's output classes
emotion_dict = {0: "Happy", 1: "Neutral", 2: "Sad", 3: "Surprised"}
score = [1, 1, 1, 1]  # Scores corresponding to the emotions

def emotion():               
    cap = cv2.VideoCapture(0)
    now = time.time()  # For calculating seconds of video
    future = now + 10
    cnt = 0
    sc = None  # Initialize score variable
    
    while True:
        # Capture frame from webcam
        ret, frame = cap.read()
        if not ret:
            break
        
        # Detect faces using Haar Cascade
        facecasc = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = facecasc.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)

        for (x, y, w, h) in faces:
            # Draw rectangle around the face
            cv2.rectangle(frame, (x, y-50), (x+w, y+h+10), (255, 0, 0), 2)
            
            # Preprocess the face for prediction
            roi_gray = gray[y:y + h, x:x + w]
            cropped_img = np.expand_dims(np.expand_dims(cv2.resize(roi_gray, (48, 48)), -1), 0)
            prediction = model.predict(cropped_img)
            
            # Get the index of the emotion with the highest probability
            maxindex = int(np.argmax(prediction))
            
            # Safely get the emotion from the dictionary
            label = emotion_dict.get(maxindex, "Unknown Emotion")
            
            # Display emotion and confidence on the frame
            cv2.putText(frame, label, (x+20, y-60), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2, cv2.LINE_AA)
            sc = score[maxindex] if maxindex < len(score) else None

        # Show the video feed
        cv2.imshow('Video', cv2.resize(frame, (1600, 960), interpolation=cv2.INTER_CUBIC))
        cnt += 1

        # Break if 'q' is pressed or max frames reached
        if cv2.waitKey(1) & 0xFF == ord('q') or cnt == 40000:
            break 

    # Release resources
    cap.release()
    cv2.destroyAllWindows()
    return sc

# Run the emotion detection function
print(emotion())
