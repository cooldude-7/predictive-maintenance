"""Phase 4 — build the labeled dataset, train, and evaluate a simple classifier.

Plan:
  1. Slide a window over every recording in data/healthy/ and data/faulty/,
     run extract_features() on each window, label it healthy/faulty.
  2. Split into train/test.
  3. Fit a simple model (start with sklearn.linear_model.LogisticRegression).
  4. Report accuracy — 80-90% on a clean split is a real result here, don't
     chase perfection with this little data.
"""


def build_dataset(healthy_dir, faulty_dir, sample_rate, window_size):
    # TODO: walk both directories, extract_features() per window, label rows
    raise NotImplementedError


def train(features, labels):
    # TODO: train/test split + fit a classifier
    raise NotImplementedError


def evaluate(model, features, labels):
    # TODO: accuracy (and maybe confusion matrix) on held-out data
    raise NotImplementedError


if __name__ == "__main__":
    # TODO: wire build_dataset -> train -> evaluate together
    pass
