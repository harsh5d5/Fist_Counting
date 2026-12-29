import cv2
from ultralytics import YOLO

model= YOLO("model_path.pt")
cap = cv2.VideoCapture("input_video.mp4")
fps,W,H=cap.get(5), int(cap.get(3)), int (cap.get(4))
out=cv2.VideoWriter("output_video_path.mp4",cv2.VideoWriter_fourcc(*"mp4v")
                    count,touching =0 ,False
                    while True:
                        batch=[f for ok, f in (cap.read()for_in  range (32)) if ok]
                        if not batch:
                            break
                        result=model.predict([cv2.resize(f,(512,512))for f in batch],conf=0.3,image=512,verbose=False)
                        for frame,r in zip(batch,result):
                            fist,pads=[],[]
                            for b in r.boxes:
                                x1,y1,x2,y2=box=b.xyxy[0].tolist()
                                is_fist=int(b.cls)==0
                                (fists if is_fist else pads).append(box)
                                cv2.rectangle(frame, (int(x1 * W / 512), int(y1 * H / 512)), (int(x2 * W / 512), int(y2 * H / 512)),
                                   (0, 255, 255) if is_fist else (255, 0, 0), 3)
                            if pads:
                                    p = pads[0]
                                    hit = any(f[0] <= p[2] + 5 and f[2] >= p[0] and f[1] <= p[3] and f[3] >= p[1] for f in fists)
                                    count += hit and not touching
                                    touching = hit
                                cv2.putText(frame, f"Punches: {count}", (40, 75), 0, 1.5, (0, 255, 255), 3)
                                out.write(frame)                                 
cap.release()
out.release()
print("Total punches:", count)
files.download("/content/result.mp4"))