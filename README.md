<div align="center">

# 🥊 Fist Counting

### Detect the fist. Detect the pad. Count every punch.

[![YOLOv8](https://img.shields.io/badge/Ultralytics-YOLOv8-042AFF?logo=ultralytics&logoColor=white)](https://docs.ultralytics.com/)
[![OpenCV](https://img.shields.io/badge/OpenCV-video%20pipeline-5C3EE8?logo=opencv&logoColor=white)](https://opencv.org/)
[![Roboflow](https://img.shields.io/badge/Dataset-Roboflow-00C2A8?logo=roboflow&logoColor=white)](https://roboflow.com/)

A YOLOv8 project that spots a **fist** and a **target pad** in video frames and counts punches whenever the two bounding boxes collide.

</div>

---

## 🎬 Demo Video

[![Fist Counting demo — click for full video](assets/demo.gif)](https://github.com/harsh5d5/Fist_Counting/raw/main/input/Video%20Project%206.mp4)

<p align="center">
  ▶ <a href="https://github.com/harsh5d5/Fist_Counting/raw/main/input/Video%20Project%206.mp4"><strong>Watch / download the full MP4</strong></a>
  &nbsp;·&nbsp; <code>input/Video Project 6.mp4</code> &nbsp;·&nbsp; 1920 × 1080 &nbsp;·&nbsp; 30 fps &nbsp;·&nbsp; ~63 s
</p>

---

## ✨ How It Works

| Stage | What happens |
| :--- | :--- |
| **Dataset** | `train.py` downloads the Roboflow `vickky/fist-bwptr` v1 dataset and removes duplicate boxes. |
| **Training** | Fine-tunes `yolov8s.pt` for 450 epochs at `512 × 512` on two classes: `FIst` (0) and `target_pad` (1). |
| **Counting** | `evaluate.py` runs 32-frame batches, draws boxes, and counts one punch per **contact → release** of a fist on the pad. |

🟨 Yellow = **fist** &nbsp;·&nbsp; 🟦 Blue = **target pad** &nbsp;·&nbsp; On-screen text = **total punches**

---

## 🚀 Quick Start

```bash
pip install ultralytics roboflow pyyaml
python train.py      # add your Roboflow API key first
python evaluate.py   # set model_path.pt and input_video.mp4
```

<div align="center">

<sub>Built with YOLOv8 · OpenCV · Roboflow</sub>

</div>
