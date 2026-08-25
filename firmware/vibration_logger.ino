// Vibration Anomaly Detector — firmware stub
//
// Target: ESP32 + ADXL345 (I2C).
// Default ESP32 I2C pins: SDA = GPIO21, SCL = GPIO22.
//
// Goal for Phase 1: read X/Y/Z acceleration from the ADXL345 and print it
// over serial at a consistent sample rate, e.g. as CSV lines:
//   timestamp_ms,x,y,z
//
// This is the plumbing, not the point of the project — the FFT and feature
// work happens in analysis/. Write the sensor read + serial print loop
// yourself; that's still "your" code even though it's boilerplate-ish.

void setup() {
  Serial.begin(115200);

  // TODO: init I2C (Wire.begin) and the ADXL345
  // TODO: pick and document a target sample rate
}

void loop() {
  // TODO: read X/Y/Z from the ADXL345
  // TODO: print as CSV: millis(),x,y,z
  // TODO: pace the loop to hit your target sample rate
}
