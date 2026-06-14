# ==================================================
# Modul: visualization
# Tugas: visualisasi elbow method dan hasil clustering
# ==================================================

import matplotlib.pyplot as plt


def plot_elbow(k_range, wcss):
    """Menampilkan grafik elbow method."""
    plt.figure(figsize=(8, 5))
    plt.plot(list(k_range), wcss, marker="o")
    plt.title("Elbow Method")
    plt.xlabel("Jumlah Cluster (k)")
    plt.ylabel("WCSS")
    plt.grid(True)
    plt.show()


def plot_clusters(df):
    """Menampilkan scatter plot hasil clustering."""
    plt.figure(figsize=(8, 6))
    scatter = plt.scatter(
        df["energy"],
        df["danceability"],
        c=df["cluster"],
        cmap="viridis",
        alpha=0.7,
    )
    plt.title("Hasil Clustering Lagu")
    plt.xlabel("Energy")
    plt.ylabel("Danceability")
    plt.colorbar(scatter, label="Cluster")
    plt.grid(True)
    plt.show()
