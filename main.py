from detector import RetinaNetDetector
from KalmanFilter import KalmanFilter
import cv2
import torch
import numpy as np
import time
import random

class Main:
    def __init__(self):
        self.model=RetinaNetDetector(0.1)
        self.cap=cv2.VideoCapture(0)
        self.kf=KalmanFilter(status_vector=np.zeros((8,1)),measurement_vector=np.zeros((4,1)))

    def main(self):
        cv2.namedWindow("Model | Model + Kalman", cv2.WINDOW_NORMAL)
        elapsed_time_per_kalman=0
        while True:
            elapsed_time_per_kalman=time.time()
            ret,frame=self.cap.read()
            frame=cv2.flip(frame,1)
            if not ret:
                break
            frame_cpy=frame.copy()
            preds,(inf_time,fps)=self.model(frame)
            best_index=None
            best_box=None
            random_number=random.randint(1,10)
            if len(preds['boxes'] ) !=0 and (random_number != 3 or random_number != 5):
                best_index=torch.argmax(preds['scores'])
                box=preds['boxes'][best_index]
                x1,y1,x2,y2=box.tolist()
                x1 = int(x1)
                y1 = int(y1)
                x2 = int(x2)
                y2 = int(y2)
                cx=int((x1+x2)/2)
                cy=int((y1+y2)/2)
                w=int(x2-x1)
                h=int(y2-y1)
                elapsed_time_per_kalman=elapsed_time_per_kalman-time.time()
                (k_cx, k_cy, k_w, k_h)=self.kf(np.array([cx,cy,w,h],dtype=np.float32),elapsed_time_per_kalman).flatten()[:4]
                kx1=int(k_cx-(k_w/2))
                ky1=int(k_cy-(k_h/2))
                kx2=int(k_cx+(k_w/2))
                ky2=int(k_cy+(k_h/2))
                cv2.rectangle(frame,(x1, y1),(x2, y2),(0, 0, 255),2)
                cv2.putText(frame,"Model",(10,35),cv2.FONT_HERSHEY_SIMPLEX,0.5,(0, 0, 0),2,cv2.LINE_AA)
                cv2.rectangle(frame_cpy,(kx1, ky1),(kx2, ky2),(0, 0, 0),2)
                cv2.putText(frame_cpy,"Kalman: Model Active",(10,35),cv2.FONT_HERSHEY_SIMPLEX,0.5,(0, 0, 0),2,cv2.LINE_AA)
                combined_frame = cv2.hconcat([frame, frame_cpy])      
                cv2.imshow("Model | Model + Kalman",combined_frame)

            else:
                (cx,cy,w,h)=self.kf().flatten()[:4]
                kx1=int(cx-(w/2))
                ky1=int(cy-(h/2))
                kx2=int(cx+(w/2))
                ky2=int(cy+(h/2))
                cv2.rectangle(frame_cpy,(kx1, ky1),(kx2, ky2),(0, 255, 0),2)
                cv2.putText(frame_cpy,"Kalman: Model Inactive",(10,35),cv2.FONT_HERSHEY_SIMPLEX,0.5,(0, 0, 0),2,cv2.LINE_AA)
                combined_frame = cv2.hconcat([frame, frame_cpy])      
                cv2.imshow("Model | Model + Kalman",combined_frame)

            if cv2.waitKey(1) & 0xFF==ord('q'):
                break
        cv2.destroyAllWindows()
        self.cap.release()

    def __call__(self):
        return self.main()

if __name__=='__main__':
    main=Main()
    main()

