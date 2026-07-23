# RetinaNet Kalman Object Tracker

A simple real-time object tracking project that combines **RetinaNet** for object detection with a custom **Kalman Filter** for motion estimation.
The tracker uses detected bounding boxes as measurements and predicts the object's position when a detection is temporarily unavailable.

## Features

* Real-time object detection with RetinaNet
* Custom Kalman Filter implementation
* Bounding-box position and velocity estimation
* Prediction during temporary detection loss
* Side-by-side visualization of detection and tracking results

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash

## Pipeline

```text
Video frame → RetinaNet detection → Kalman update/prediction → Tracked bounding box
```

## Kalman Filter Tuning (Matrix Adjustments)

The system's tracking behavior (smoothness and inertia) is highly customizable through the covariance matrices located in `KalmanFilter.py`. You can adjust the following parameters to adapt the filter to different object types (e.g., fast drones vs. slow cars):

*   **Measurement Noise Covariance ($R$ Matrix):** Dictates how much the filter trusts the RetinaNet detector. Increase the values (e.g., from `25` to `100` or `200`) to smooth out bounding box jitter and ignore minor pixel fluctuations from the model.
*   **Process Noise Covariance ($Q$ Matrix):** Represents the confidence in the constant velocity model. Lowering the values for the velocity states (e.g., down to `0.01`) gives the object virtual "inertia". This prevents the whiplash effect and keeps the predicted trajectory stable during occlusion.
*   **Error Covariance ($P$ Matrix):** Defines the initial uncertainty of the system. Lowering the initial velocity uncertainty prevents aggressive bounding box jumping during the first few frames of initialization.

## Kalman Filter Tuning (Matrix Adjustments)

The system's tracking behavior (smoothness and inertia) is highly customizable through the covariance matrices located in `KalmanFilter.py`. You can adjust the following parameters to adapt the filter to different object types (e.g., fast drones vs. slow cars):

*   **Measurement Noise Covariance ($R$ Matrix):** Dictates how much the filter trusts the RetinaNet detector. Increase the values (e.g., from `25` to `100` or `200`) to smooth out bounding box jitter and ignore minor pixel fluctuations from the model.
*   **Process Noise Covariance ($Q$ Matrix):** Represents the confidence in the constant velocity model. Lowering the values for the velocity states (e.g., down to `0.01`) gives the object virtual "inertia". This prevents the whiplash effect and keeps the predicted trajectory stable during occlusion.
*   **Error Covariance ($P$ Matrix):** Defines the initial uncertainty of the system. Lowering the initial velocity uncertainty prevents aggressive bounding box jumping during the first few frames of initialization.