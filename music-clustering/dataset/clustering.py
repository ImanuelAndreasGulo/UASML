# ==================================================
# Modul: clustering
# Tugas: normalisasi, elbow method, dan K-Means
# ==================================================

import numpy as np


def scale_features(df):
    """Normalisasi fitur energy dan danceability."""
    fitur = df[["energy", "danceability"]].to_numpy(dtype=float)
    mean = fitur.mean(axis=0)
    std = fitur.std(axis=0, ddof=0)
    std[std == 0] = 1.0
    return (fitur - mean) / std


def compute_wcss(fitur_scaled, k_min=1, k_max=10):
    """Menghitung WCSS untuk elbow method."""
    wcss = []
    k_range = range(k_min, k_max + 1)
    for k in k_range:
        _, inertia = _kmeans(fitur_scaled, k, random_state=42)
        wcss.append(inertia)
    return k_range, wcss


def run_kmeans(fitur_scaled, k):
    """Menjalankan K-Means dan mengembalikan label cluster."""
    labels, _ = _kmeans(fitur_scaled, k, random_state=42)
    return labels


def _kmeans(data, k, random_state=42, max_iter=300, tol=1e-4):
    """K-Means sederhana berbasis NumPy.

    Mengembalikan label dan inertia (WCSS).
    """
    rng = np.random.default_rng(random_state)
    n_samples = data.shape[0]
    if k <= 0 or k > n_samples:
        raise ValueError("k harus antara 1 dan jumlah sampel.")

    init_idx = rng.choice(n_samples, size=k, replace=False)
    centroids = data[init_idx].copy()

    for _ in range(max_iter):
        distances = ((data[:, None, :] - centroids[None, :, :]) ** 2).sum(axis=2)
        labels = distances.argmin(axis=1)

        new_centroids = centroids.copy()
        for i in range(k):
            members = data[labels == i]
            if len(members) > 0:
                new_centroids[i] = members.mean(axis=0)

        shift = np.linalg.norm(new_centroids - centroids)
        centroids = new_centroids
        if shift <= tol:
            break

    distances = ((data[:, None, :] - centroids[None, :, :]) ** 2).sum(axis=2)
    labels = distances.argmin(axis=1)
    inertia = distances[np.arange(n_samples), labels].sum()
    return labels, inertia
