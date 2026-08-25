"""Phase 3 — load a CSV, plot the raw signal, and compare healthy vs. faulty spectra.

Steps (write these yourself — this is the core of the project):
  1. Load a CSV from data/healthy/ or data/faulty/.
  2. Plot the raw time-domain signal.
  3. Run an FFT on a healthy sample and a faulty sample.
  4. Plot both spectrums on the same chart.
  5. Note what you actually see (new peak? shifted peak?) — that goes in the README.
"""


def load_csv(path):
    # TODO: load timestamp,x,y,z into arrays (pandas or plain csv)
    raise NotImplementedError


def plot_time_domain(signal, sample_rate):
    # TODO
    raise NotImplementedError


def compute_fft(signal, sample_rate):
    # TODO: return (frequencies, magnitudes)
    raise NotImplementedError


def plot_spectrum_comparison(healthy_signal, faulty_signal, sample_rate):
    # TODO: overlay healthy vs. faulty spectra on one chart
    raise NotImplementedError


if __name__ == "__main__":
    # TODO: wire the functions above together for a quick look at real data
    pass
