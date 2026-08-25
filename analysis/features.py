"""Phase 4 — feature extraction from a window of vibration data.

Write these yourself. Each one is a well-known vibration-analysis feature;
look up the definition, understand why it's diagnostic for mechanical
faults, then implement it — don't just paste a formula.
"""


def rms(signal):
    # TODO: root mean square of the signal
    raise NotImplementedError


def peak_frequency(signal, sample_rate):
    # TODO: frequency with the largest FFT magnitude
    raise NotImplementedError


def kurtosis(signal):
    # TODO: measures "peakedness" — sensitive to impulsive faults like bearing wear
    raise NotImplementedError


def crest_factor(signal):
    # TODO: peak amplitude / RMS
    raise NotImplementedError


def extract_features(signal, sample_rate):
    """Bundle the above into one feature vector for a window of data."""
    # TODO
    raise NotImplementedError
