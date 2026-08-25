# Vibration Anomaly Detector

Predictive-maintenance demo: detect a mechanical fault (bearing wear / imbalance)
from accelerometer data using classical signal processing + a simple classifier.

Hardware: ADXL345 accelerometer + ESP32.

See `PLANNER.md` for the full build plan and phase checklist.

## What it does

_TODO — fill in once Phase 3 (FFT) produces a real result. What does the
healthy vs. faulty spectrum actually look like? What's the tell?_

## Why

_TODO — a couple sentences on the motivation for this project._

## How it works

_TODO — once built: FFT approach, which features get extracted and why,
what the classifier is doing. Should be something you can explain out loud
without notes._

## Results

_TODO — accuracy on the train/test split, and anything you'd do differently
with more data/time._

## Repo layout

```
firmware/       ESP32 code — reads ADXL345, prints X/Y/Z over serial
data/
  healthy/      raw CSV logs, baseline condition
  faulty/       raw CSV logs, induced fault condition
analysis/
  fft_explore.py   FFT + spectrum plots, healthy vs faulty
  features.py      RMS, peak frequency, kurtosis, crest factor
  classifier.py    train + evaluate the simple model
dashboard/
  app.py           Streamlit view: signal + spectrum + health status
```

## Running it

_TODO — fill in setup/run instructions once there's something to run._
