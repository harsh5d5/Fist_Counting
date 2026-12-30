<div align="center">

### Count The Punch with Object detection(YOLOV8) or (YOLOV26)

[![YOLOv8](https://img.shields.io/badge/Ultralytics-YOLOv8-042AFF?logo=ultralytics&logoColor=white)](https://docs.ultralytics.com/)
[![OpenCV](https://img.shields.io/badge/OpenCV-video%20pipeline-5C3EE8?logo=opencv&logoColor=white)](https://opencv.org/)
[![Roboflow](https://img.shields.io/badge/Dataset-Roboflow-00C2A8?logo=roboflow&logoColor=white)](https://roboflow.com/)

A YOLOv8 project that spots a **fist** and a **target pad** in video frames and counts punches whenever the two bounding boxes collide.

</div>

---

## Demo Video

<p align="center">
  <a href="https://github.com/harsh5d5/Fist_Counting/raw/main/input/Video%20Project%206.mp4">
    <img src="assets/demo.gif" width="100%" alt="Fist Counting demo — click for full video">
  </a>
</p>

<p align="center">
  ▶ <a href="https://github.com/harsh5d5/Fist_Counting/raw/main/input/Video%20Project%206.mp4">Watch / download the full MP4</a> &nbsp;·&nbsp; 1920 × 1080 &nbsp;·&nbsp; 30 fps &nbsp;·&nbsp; ~63 s
</p>



## Quick Start

```bash
pip install ultralytics roboflow pyyaml
python train.py      # add your Roboflow API key first
python evaluate.py   # set model_path.pt and input_video.mp4
```

<div align="center">

<sub>Built with YOLOv8 · OpenCV · Roboflow</sub>

</div>
