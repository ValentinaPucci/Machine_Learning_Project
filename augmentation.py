#!/usr/bin/env python3
"""Augmentation methods implemented"""
import os
import sys
import numpy as np
from utils import ensure_path

RESAMPLED_DIR = "./data/resampled"


def calc_freqs(y):
    """
    Calculate the frequency of each class in y
    Args:
    y: numpy array with classes

    Returns:
    frequency of each class
    """
    unique, counts = np.unique(y, return_counts=True)
    tot = np.sum(counts)
    freqs = []
    for i in range(len(unique)):
        v = unique[i]
        freqs.append(
            {
                "val": int(v),
                "cnt": int(counts[i]),
                "frq": float(np.round(counts[i] * 100 / tot, 3)),
            }
        )
    return freqs


class Resample:
    def __init__(self, name=None, beta=1):
        if name is None:
            raise RuntimeError("resampling name is required")
        self._name = name

    def __str__(self):
        return self.name()

    def name(self):
        return self._name

    def resample(self, X, y):
        raise NotImplementedError

    def params(self):
        raise NotImplementedError


class ResampleNone(Resample):
    """
    Do not resample
    """

    def __init__(self):
        super().__init__(name="none")

    def resample(self, X, y):
        freqs = calc_freqs(y)
        info = {
            "before": freqs,
            "after": freqs,
        }
        return X, y, info


class RandomUndersample(Resample):
    """
    Random undersample the majority class
    """

    def __init__(self, beta):
        super().__init__(name=f"random_undersample_{beta:.2f}")
        self.beta = beta

    def resample(self, X, y):
        return resample(X, y, beta=self.beta, strategy="random-undersample")

    def params(self):
        return {"beta": self.beta}


class RandomOversample(Resample):
    """Random oversample the minority class"""

    def __init__(self, beta):
        super().__init__(name=f"random_oversample_{beta:.2f}")
        self.beta = beta

    def resample(self, X, y):
        return resample(X, y, beta=self.beta, strategy="random-oversample")

    def params(self):
        return {"beta": self.beta}


class RandomOverUnderSample(Resample):
    """Undersample majority and oversample minority class"""

    def __init__(self, beta_over, beta_under):
        super().__init__(
            name=f"random_over_{beta_over:.2f}_under_{beta_under:.2f}_sample"
        )
        self.over_sample: Resample = RandomOversample(beta=beta_over)
        self.under_sample: Resample = RandomUndersample(beta=beta_under)

    def resample(self, X, y):
        """Undersample majority and oversample minority class
        Args:
        X: numpy array
        y: numpy array with two classes
        Returns:
        Resampled X, y
        resampling_info: dict
        """
        X_ov, y_ov, info_first = self.over_sample.resample(X, y)
        X_uv, y_uv, info_second = self.under_sample.resample(X_ov, y_ov)

        resampling_info = {
            "before": info_first.get("before"),
            "after": info_second.get("after"),
        }
        return X_uv, y_uv, resampling_info

    def params(self):
        return {
            "over": self.over_sample.params(),
            "under": self.under_sample.params(),
        }


def resample(X, y, beta=1, strategy="random-oversample", print_stats=True):
    X = np.copy(X)
    y = np.copy(y)
    """
    Resample inputs based on a strategy
    Args:
        X: numpy array
        y: numpy array with two classes
        beta: percentage of samples to add: 1: add num of samples to make classes equal
        strategy: resampling strategy

    Returns:
    Resampled X, y
    """
    # print(f"start resampling with strategy={strategy}")
    before = calc_freqs(y)
    if print_stats:
        print("before", before)

    X_resampled, y_resampled = X, y
    if strategy == "random-undersample":
        X_resampled, y_resampled = random_undersample(X, y, beta=beta)
    elif strategy == "tomek-links":
        X_resampled, y_resampled = tomek_links(X, y)
    elif strategy == "random-oversample":
        X_resampled, y_resampled = random_oversample(X, y, beta=beta)
    elif strategy == "ADASYN":
        X_resampled, y_resampled = adasyn(X, y, beta=beta)
    elif strategy == "SMOTE":
        X_resampled, y_resampled = smote(X, y)
    elif strategy == "none":
        # nop
        X_resampled, y_resampled = X, y
    else:
        raise RuntimeError(f"unknown strategy '{strategy}'")

    # print_freqs("post-resampling", y_resampled)
    after = calc_freqs(y_resampled)
    if print_stats:
        print("after", after)

    info = {
        "before": before,
        "after": after,
    }

    return X_resampled, y_resampled, info


# https://sci2s.ugr.es/keel/dataset/includes/catImbFiles/1976-Tomek-IEEETSMC.pdf
# it doesnt balance classes, simply remove maj class samples that are close to min
def tomek_links(X, y):
    """
    Tomek links, remove majority class samples that are close to minority class samples
    Args:
        X: np array
        y: np array with two classes
    Returns:
        Resampled X, y
    """
    unique_classes, class_counts = np.unique(y, return_counts=True)
    min_class = unique_classes[np.argmin(class_counts)]

    # NODO: can be vectorized?
    # select all N nn and pick, at once, all indices up to the first where y == min_class
    # nn    = [[4, 2, 1, 3, 0]
    #          [4, 3, 1, 2, 0]
    #          [2, 1, 0, 3, 4]]
    # y[nn] = [[1, 1, 1, 0, 1]
    #          [1, 1, 1, 1, 0]
    #          [1, 0, 1, 1, 0]]
    # links = [[4, 2, 1]
    #          [4, 3, 1, 2]
    #          [2]]
    # note links wont be rectangular but most likely ragged
    # then we can delete at once all flattened, deduped indices
    while True:
        X_min = X[y == min_class]
        nn_indices = knn(X, X_min, 1)[0, :]
        links = np.unique(nn_indices[np.where(y[nn_indices] != min_class)])

        if len(links) == 0:
            break
        assert len(np.unique(y[links])) == 1
        assert np.unique(y[links])[0] != min_class
        X = np.delete(X, links, axis=0)
        y = np.delete(y, links)

    return X, y


def random_undersample(X, y, beta):
    """
    Random undersampling of the majority class
    Args:
        X: (N, D) features
        y: (N,) labels
        beta: percentage of samples to remove:
        1: remove num of samples to make classes equal
        0.5: remove half of the samples to make classes less unbalanced
    """
    unique_classes, class_counts = np.unique(y, return_counts=True)
    min_class = unique_classes[np.argmin(class_counts)]
    X_min, y_min = X[y == min_class], y[y == min_class]
    X_maj, y_maj = X[y != min_class], y[y != min_class]

    to_remove = np.rint(class_counts.max() - class_counts.min() / beta).astype(int)
    if to_remove < 0:
        print("Proportion imposed by beta already exceeded, returning original")
        return X, y
    indices = np.random.choice(len(X_maj), size=to_remove, replace=False)

    X_maj_picked = np.delete(X_maj, indices, axis=0)
    y_maj_picked = np.delete(y_maj, indices)

    return np.vstack((X_min, X_maj_picked)), np.hstack((y_min, y_maj_picked))


def random_oversample(X, y, beta):
    """
    Random oversample the minority class
    Args:
    X: numpy array
    y: numpy array with two classes
    beta: percentage of samples to add: 1: add num of samples to make classes equal

    Returns:
    Resampled X, y
    """
    unique_classes, class_counts = np.unique(y, return_counts=True)
    minority_class = unique_classes[np.argmin(class_counts)]
    X_min, y_min = X[y == minority_class], y[y == minority_class]

    to_add = np.rint(beta * class_counts.max() - class_counts.min()).astype(int)
    if to_add < 0:
        print("Proportion imposed by beta already exceeded, returning original")
        return X, y
    print(
        "Shape X", X.shape, X_min.shape, y_min.shape, beta, to_add, class_counts.max()
    )
    indices = np.random.randint(0, len(X_min), size=to_add)
    X_min_rep, y_min_rep = X_min[indices], y_min[indices]

    return np.vstack((X, X_min_rep)), np.hstack((y, y_min_rep))


# https://sci2s.ugr.es/keel/pdf/algorithm/congreso/2008-He-ieee.pdf
def adasyn(X, y, beta=1, k=5):
    """
    Adasy, Adaptive Synthetic Sampling
    Args:
        X: numpy array
        y: numpy array with two classes
        beta: percentage of samples to add: 1: add num of samples to make classes equal
        k: number of nearest neighbors to consider

    Returns:
        Resampled X, y

    """
    unique_classes, class_counts = np.unique(y, return_counts=True)
    min_class = unique_classes[np.argmin(class_counts)]
    X_min = X[y == min_class]

    # 2a: number of synthetic samples to generate - just two classes
    G = (class_counts.max() - class_counts.min()) * beta
    # print(f"should generate G={G} synthetic samples")

    # 2b-c: calculate density distribution
    # use larger KNN kernel for better approx
    knn_indices = knn(X, X_min, 2 * k)
    nn_maj_count = np.sum(y[knn_indices] != min_class, axis=0)
    r = nn_maj_count / (2 * k)
    r_hat_density = r / r.sum()

    # 2d: calc samples to generate for each min_class sample
    # such that we generate more synthetic samples for the sample
    # that have fewer nn in the minory class - harder to learn
    g = np.rint(G * r_hat_density).astype(int)

    # print("generating synthetic")
    # 2e: generate g synthetic samples
    synthetic_samples = []
    knn_indices = knn(X_min, X_min, k)

    # NODO: this can be vectorized
    for i, gi in enumerate(g):
        xi = X_min[i]
        if gi == 0:
            continue

        for _ in range(gi):
            # 2e.i rand-choose one min-sample from the nkk of xi
            xzi = X_min[np.random.choice(knn_indices[:, i])]
            # 2e.ii generate sample
            si = xi + np.random.random() * (xzi - xi)
            synthetic_samples.append(si)

    # print(f"generated {len(synthetic_samples)} synthetic samples")
    if len(synthetic_samples) == 0:
        return X, y

    X_synth = np.vstack(synthetic_samples)
    y_synth = np.full(X_synth.shape[0], min_class)

    X_resampled = np.vstack((X, X_synth))
    y_resampled = np.hstack((y, y_synth))

    return X_resampled, y_resampled


# https://arxiv.org/pdf/1106.1813 - adasyn but scaling is uniform
def smote(X, y, beta=1, k=5):
    """
    Smote, Synthetic Minority Over-sampling Technique
    Args:
        X: numpy array
        y: numpy array with two classes
        beta: percentage of samples to add: 1: add num of samples to make classes equal
        k: number of nearest neighbors to consider
    Returns:
        Resampled X, y

    """
    unique_classes, class_counts = np.unique(y, return_counts=True)
    min_class = unique_classes[np.argmin(class_counts)]
    X_min = X[y == min_class]
    required = (class_counts.max() - class_counts.min()) * beta
    print(f"should generate {required} synthetic samples")

    synthetic_samples = []
    knn_indices = knn(X_min, X_min, k)

    # NODO: this can be vectorized
    for i in range(required):
        idx = np.random.choice(len(X_min))
        xi = X_min[idx]
        xzi = X_min[knn_indices[np.random.choice(k), idx]]
        si = xi + np.random.random() * (xzi - xi)
        synthetic_samples.append(si)

    print(f"generated {len(synthetic_samples)} synthetic samples")
    if len(synthetic_samples) == 0:
        return X, y

    X_synth = np.vstack(synthetic_samples)
    y_synth = np.full(X_synth.shape[0], min_class)

    X_resampled = np.vstack((X, X_synth))
    y_resampled = np.hstack((y, y_synth))

    return X_resampled, y_resampled


def chunked_knn(X, Xqs, k, chunk_size=1000, exclude_self=True):
    """
    Chunked KNN
    Args:
        X: numpy array
        Xqs: numpy array
        k: number of nearest neighbors to consider
        chunk_size: chunk size
        exclude_self: exclude self from the nearest neighbors
    Returns:
        indices, distances
    """
    n_samples = X.shape[0]
    final_indices = np.zeros((k, Xqs.shape[0]), dtype=np.int32)
    final_distances = np.inf * np.ones((k, Xqs.shape[0]))

    for i in range(0, n_samples, chunk_size):
        chunk_end = min(i + chunk_size, n_samples)
        chunk_indices, chunk_distances = knn(X[i:chunk_end], Xqs, k, exclude_self)

        mask = chunk_distances < final_distances
        final_indices[mask] = chunk_indices[mask] + i
        final_distances[mask] = chunk_distances[mask]

        sorted_idx = np.argsort(final_distances, axis=0)
        final_indices = np.take_along_axis(final_indices, sorted_idx, axis=0)
        final_distances = np.take_along_axis(final_distances, sorted_idx, axis=0)

    return final_indices[:k], final_distances[:k]


# test that NN=knn(X, X, k, exclude_self=False) => NN[0,:] = [0, 1, ..., D-1, D]
# nkk: (N, D) (M D) k => (M k)
def knn(X, Xqs, k, exclude_self=True):
    """
    KNN
    Args:
        X: numpy array
        Xqs: numpy array
        k: number of nearest neighbors to consider
        exclude_self: exclude self from the nearest neighbors
    Returns:
        indices
    """
    assert X.shape[1] == Xqs.shape[1], "number of feature is different"
    s, e = (1, k + 1) if exclude_self else (0, k)

    # (a-b)^2 == (a-b)(a-b) = a^2 -2ab * b^2
    X_sqrd = np.sum(X**2, axis=1)[:, np.newaxis]
    Xqs_sqrd = np.sum(Xqs**2, axis=1)
    distances = X_sqrd - 2 * X @ Xqs.T + Xqs_sqrd
    indices = np.argsort(distances, axis=0)

    # return indices[s:e], distances[s:e]
    return indices[s:e]


if __name__ == "__main__":
    ensure_path(RESAMPLED_DIR)

    if len(sys.argv) < 3:
        print("usage ./augmentation.py X Y")
        sys.exit(1)

    strategy = "random-oversample"
    if len(sys.argv) >= 4:
        strategy = sys.argv[3]

    beta = 1
    if len(sys.argv) >= 5:
        beta = float(sys.argv[4])

    X_path, y_path = sys.argv[1], sys.argv[2]
    x_name, y_name = os.path.basename(X_path), os.path.basename(y_path)

    print("loading data")
    X = np.genfromtxt(X_path, delimiter=",", skip_header=0)
    y = np.genfromtxt(y_path, delimiter=",", skip_header=0).astype(int)

    X_resampled, y_resampled, _ = resample(X, y, beta=beta, strategy=strategy)
    if os.getenv("DRY_RUN") is None:
        np.savetxt(
            os.path.join(RESAMPLED_DIR, strategy + "-" + x_name),
            X_resampled,
            delimiter=",",
        )
        np.savetxt(
            os.path.join(RESAMPLED_DIR, strategy + "-" + y_name),
            y_resampled,
            delimiter=",",
        )
