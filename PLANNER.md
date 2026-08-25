# Vibration Anomaly Detector — Project Planner

**Goal:** Build a small predictive-maintenance demo that detects a mechanical fault (bearing wear / imbalance) from vibration data. Portfolio piece proving hardware + data fluency — one weekend-ish, not a semester.

---

## Two questions, answered up front

### Should I integrate ML?

Yes — but keep it classical, not deep learning.

- FFT + a simple classifier (logistic regression, or even a hand-set threshold on a couple of features) **is** legitimate ML/signal-processing work, and it's what real industrial predictive-maintenance systems actually use.
- Skip neural networks for this project. A homemade rig gets you a few hundred data points at most — deep learning needs orders of magnitude more or it just memorizes noise. A simple model on well-chosen features will outperform a neural net here anyway, and it's something you can fully explain in an interview instead of a black box.
- If you want to explicitly show ML familiarity: scikit-learn's `LogisticRegression` or `RandomForestClassifier` on extracted features (RMS, peak frequency, kurtosis, crest factor) is the right level. Don't go further than this.

### Should I code it myself?

Yes — this project should fix the vibecoding gap, not add to it.

Rules for using AI while building this:
1. Before asking AI for code, write down (even badly) what you think the step needs to do.
2. Ask AI to explain a concept before asking it to write the implementation.
3. Write the first attempt at any function yourself. Ask AI to review/critique it, not replace it.
4. If AI hands you something you don't understand, stop and get it explained line by line before moving on — don't ship code you can't defend in an interview.
5. Fine to let AI handle true boilerplate (argument parsing, CSV writing). Spend your own energy on the parts that are the actual point: the FFT, the feature extraction, the classifier.

---

## Bill of materials

- [ ] Accelerometer module — MPU6050 or ADXL345 (~$5–15)
- [ ] ESP32 or Arduino (already have)
- [ ] Jumper wires / breadboard
- [ ] Test subject — 3D printer in operation, or a spare PC fan
- [ ] Something to safely simulate a fault — tape on a fan blade, a slightly loosened mount

## Suggested repo structure

```
vibration-anomaly-detector/
├── README.md
├── firmware/            # ESP32/Arduino code — reads accelerometer, logs to serial
├── data/
│   ├── healthy/         # raw CSV logs, baseline condition
│   └── faulty/          # raw CSV logs, induced fault condition
├── analysis/
│   ├── fft_explore.py   # FFT + spectrum plots, healthy vs faulty
│   ├── features.py      # RMS, peak frequency, kurtosis, crest factor
│   └── classifier.py    # train + evaluate the simple model
├── dashboard/
│   └── app.py           # Streamlit live/replayed view
└── demo.gif
```

---

## Step-by-step checklist

### Phase 1 — Get data flowing (session 1, ~45 min)
- [ ] Wire accelerometer to ESP32/Arduino
- [ ] Firmware reads X/Y/Z acceleration, prints over serial
- [ ] Small Python script logs serial output to a timestamped CSV
- [ ] Confirm clean data at a consistent sample rate

### Phase 2 — Collect the two datasets (session 2, ~45 min)
- [ ] Record 5–10 min of "healthy" baseline vibration
- [ ] Induce a safe, reversible fault
- [ ] Record 5–10 min of "faulty" vibration
- [ ] Label and store in `data/healthy/` and `data/faulty/`

### Phase 3 — Look at the signal (session 3, ~45 min)
- [ ] Load a CSV, plot the raw time-domain signal
- [ ] Run an FFT on both healthy and faulty samples
- [ ] Plot both spectrums on the same chart — looking for a visible difference (new peak, shifted peak)
- [ ] Write down in the README what you actually see — this is your first real result

### Phase 4 — Extract features + classify (session 4, ~45–60 min)
- [ ] Function to extract RMS, peak frequency, kurtosis, crest factor from a window of data
- [ ] Build a small labeled dataset (features + healthy/faulty label) from all recordings
- [ ] Train a simple classifier (logistic regression to start)
- [ ] Check accuracy — with this little data, 80–90% on a clean train/test split is a real result; don't chase perfection

### Phase 5 — Make it visible (session 5, ~45 min)
- [ ] Minimal Streamlit app: signal + spectrum plot + health status (healthy/anomaly)
- [ ] Record a 30–60 sec demo clip showing it flagging the fault

### Phase 6 — Ship it (session 6, ~30 min)
- [ ] Write the README yourself — what it does, why, what you'd do with more time/data
- [ ] Push to GitHub, public repo
- [ ] Add to portfolio page with the demo clip

---

## Definition of done
- [ ] Public GitHub repo, clean structure, README you wrote and can defend line by line
- [ ] A demo clip
- [ ] You can explain out loud, without notes: how the FFT works conceptually, what features you extracted and why, what the classifier is actually doing

## Stretch goals (optional — don't start until Definition of Done is met)
- [ ] Multiple fault types instead of binary healthy/faulty
- [ ] Real-time streaming to the dashboard instead of replayed logs
- [ ] Deploy the dashboard publicly (Streamlit Community Cloud is free)
- [ ] Tie it into the Baja SAE suspension telemetry idea from the internship build sheet's Long Game section

---

Roughly 6 sessions of 30–60 minutes, spread over 1–2 weekends. Each phase is checkpointed — stop after any phase and you still have something real to show.
