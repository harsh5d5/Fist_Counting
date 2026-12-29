!pip install -q ultralytics roboflow
import glob, yaml
from roboflow import Roboflow
from ultralytics import YOLO

rf = Roboflow(api_key="Your API Key")
project = rf.workspace("vickky").project("fist-bwptr")
version = project.version(1)
dataset = version.download("yolov8")

# Check the class names
names = yaml.safe_load(open(f"{dataset.location}/data.yaml"))["names"]
print("Classes:", names)
assert names == ["FIst", "target_pad"], "Unexpected classes"

# Keep only classes 0 and 1, and remove repeated boxes
for f in glob.glob(f"{dataset.location}/*/labels/*.txt"):
    keep = {}
    for line in open(f):
        p = line.split()
        if p and p[0] in ("0", "1"):
            key = (p[0],) + tuple(round(float(v), 2) for v in p[1:])
            keep[key] = line.strip()
    open(f, "w").write("\n".join(keep.values()))

model = YOLO("yolov8s.pt")
model.train(data=f"{dataset.location}/data.yaml", epochs=450, patience=450,
            imgsz=512, batch=16, name="fist450")
print("Best model:", model.trainer.best)