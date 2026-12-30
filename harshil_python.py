import cv2
from ultralytics import YOLO

MODEL_PATH = "model_path.pt"
INPUT_VIDEO = "input_video.mp4"
OUTPUT_VIDEO = "output_video.mp4"
MISS_FRAMES_TO_RESET = 3  # frames without contact before a new punch can be counted

model = YOLO(MODEL_PATH)
cap = cv2.VideoCapture(INPUT_VIDEO)
fps = cap.get(cv2.CAP_PROP_FPS)
W = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
H = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

out = cv2.VideoWriter(OUTPUT_VIDEO, cv2.VideoWriter_fourcc(*"mp4v"), fps, (W, H))

count = 0
touching = False
miss_frames = 0

while True:
    batch = [f for ok, f in (cap.read() for _ in range(32)) if ok]
    if not batch:
        break

    results = model.predict(
        [cv2.resize(f, (512, 512)) for f in batch],
        conf=0.3,
        imgsz=512,
        verbose=False,
    )

    for frame, r in zip(batch, results):
        fists, pads = [], []
        for b in r.boxes:
            x1, y1, x2, y2 = box = b.xyxy[0].tolist()
            is_fist = int(b.cls) == 0
            (fists if is_fist else pads).append(box)
            cv2.rectangle(
                frame,
                (int(x1 * W / 512), int(y1 * H / 512)),
                (int(x2 * W / 512), int(y2 * H / 512)),
                (0, 255, 255) if is_fist else (255, 0, 0),
                3,
            )

        if pads:
            p = pads[0]
            hit = any(
                f[0] <= p[2] and f[2] >= p[0] and f[1] <= p[3] and f[3] >= p[1]
                for f in fists
            )
            if hit:
                if not touching:
                    count += 1
                    touching = True
                miss_frames = 0
            else:
                miss_frames += 1
                if miss_frames >= MISS_FRAMES_TO_RESET:
                    touching = False

        cv2.putText(frame, f"Punches: {count}", (40, 75), 0, 1.5, (0, 255, 255), 3)
        out.write(frame)

cap.release()
out.release()
print("Total punches:", count)
