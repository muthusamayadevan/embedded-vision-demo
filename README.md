\# Embedded Vision Demo



A real-time object detection pipeline built using OpenCV and YOLOv8 (nano),

inspired by embedded/edge vision use cases similar to OEM camera systems.



\## What it does

Captures live camera frames and detects objects (person, bottle, cell phone, 

handbag) in real time, drawing bounding boxes with confidence scores.



\## Tech stack

\- Python

\- OpenCV

\- Ultralytics YOLOv8 (nano model, optimized for lower-compute/edge devices)



\## Why YOLOv8n (nano)?

Chosen specifically for its speed-vs-accuracy tradeoff, similar to constraints 

faced when deploying vision models on edge hardware (e.g. Raspberry Pi, Jetson).



\## Run it

​```

pip install opencv-python ultralytics

python detect.py

​```

