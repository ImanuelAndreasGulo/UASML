# ==================================================
# Clustering Karakteristik Lagu Berdasarkan Fitur
# Energy dan Danceability Menggunakan Algoritma K-Means
# ==================================================

# 1. Import Library
from data_loader import load_dataset
from clustering import scale_features, compute_wcss, run_kmeans
from visualization import plot_elbow, plot_clusters
from interpretation import interpret_clusters


def main():
    # 2. Load Dataset
    df = load_dataset()

    # 3. Menampilkan Dataset
    print("\nContoh data awal:")
    print(df.head())

    # 4. Memilih Fitur
    # 5. Normalisasi Data
    fitur_scaled = scale_features(df)

    # 6. Elbow Method
    k_range, wcss = compute_wcss(fitur_scaled, k_min=1, k_max=10)
    plot_elbow(k_range, wcss)

    # 7. Input User
    # Batasi k antara 2 dan 10 agar konsisten dengan grafik elbow
    while True:
        try:
            k = int(input("\nMasukkan jumlah cluster (2-10): "))
            if 2 <= k <= 10:
                break
            print("Jumlah cluster harus antara 2 sampai 10.")
        except ValueError:
            print("Input tidak valid. Masukkan angka bulat.")

    # 8. Proses K-Means
    cluster_labels = run_kmeans(fitur_scaled, k)

    # 9. Menambahkan Label Cluster
    df["cluster"] = cluster_labels

    # 10. Menampilkan Hasil
    hasil = df[["track_name", "energy", "danceability", "cluster"]]
    print("\nHasil clustering:")
    print(hasil.head(20))

    # 11. Visualisasi Clustering
    plot_clusters(df)

    # 12. Interpretasi Cluster
    interpret_clusters(df)


if __name__ == "__main__":
    main()
