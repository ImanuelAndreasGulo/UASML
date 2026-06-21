# ==================================================
# Clustering Karakteristik Lagu Berdasarkan Fitur Energy dan Danceability
# Menggunakan Algoritma K-Means
# ==================================================

# 1. Import Library
# Gunakan library yang dibutuhkan untuk pengolahan data dan visualisasi
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from pathlib import Path

# 2. Load Dataset
# Membaca file SpotifyFeatures.csv menggunakan pandas
base_dir = Path(__file__).resolve().parent
file_path = base_dir / "dataset" / "SpotifyFeatures.csv"
try:
    df = pd.read_csv(file_path)
except FileNotFoundError:
    print("Error: File dataset tidak ditemukan. Pastikan file ada di folder dataset/SpotifyFeatures.csv")
    raise

# 3. Menampilkan Dataset
# Menampilkan beberapa data awal menggunakan head()
print("=== Data Awal ===")
print(df.head())
print("\n")

# 4. Memilih Fitur
# Gunakan fitur energy dan danceability
features = df[["energy", "danceability"]]

# 5. Normalisasi Data
# Gunakan StandardScaler untuk normalisasi data
scaler = StandardScaler()
scaled_features = scaler.fit_transform(features)

# 6. Elbow Method
# Buat grafik elbow untuk menentukan jumlah cluster terbaik
wcss = []
max_k = 10
for k in range(1, max_k + 1):
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(scaled_features)
    wcss.append(kmeans.inertia_)

plt.figure(figsize=(8, 5))
plt.plot(range(1, max_k + 1), wcss, marker="o")
plt.title("Elbow Method")
plt.xlabel("Jumlah Cluster (k)")
plt.ylabel("WCSS")
plt.grid(True)
plt.show()

# 7. Input User
# Minta user memasukkan jumlah cluster (k)
while True:
    try:
        k = int(input("Masukkan jumlah cluster: "))
        if k < 2:
            print("Jumlah cluster minimal 2. Silakan coba lagi.")
            continue
        break
    except ValueError:
        print("Input tidak valid. Masukkan angka bulat.")

# 8. Proses K-Means
# Gunakan algoritma K-Means untuk clustering
kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
cluster_labels = kmeans.fit_predict(scaled_features)

# 9. Menambahkan Label Cluster
# Tambahkan hasil cluster ke dataframe
result_df = df[["track_name", "energy", "danceability"]].copy()
result_df["cluster"] = cluster_labels

# 10. Menampilkan Hasil
# Tampilkan track_name, energy, danceability, cluster
print("=== Hasil Clustering ===")
print(result_df.head(20))
print("\n")

# 11. Visualisasi Clustering
# Gunakan scatter plot dengan warna berdasarkan cluster
plt.figure(figsize=(8, 6))
scatter = plt.scatter(
    result_df["energy"],
    result_df["danceability"],
    c=result_df["cluster"],
    cmap="viridis",
    alpha=0.7,
)
plt.title("Hasil Clustering Lagu")
plt.xlabel("Energy")
plt.ylabel("Danceability")
plt.colorbar(scatter, label="Cluster")
plt.grid(True)
plt.show()

# 12. Interpretasi Cluster
# Berikan penjelasan sederhana tiap cluster
print("=== Interpretasi Cluster (Sederhana) ===")
for cluster_id in sorted(result_df["cluster"].unique()):
    # Interpretasi sederhana berdasarkan rata-rata energy dan danceability
    cluster_data = result_df[result_df["cluster"] == cluster_id]
    avg_energy = cluster_data["energy"].mean()
    avg_danceability = cluster_data["danceability"].mean()

    if avg_energy < 0.4 and avg_danceability < 0.4:
        label = "Lagu santai"
    elif avg_energy >= 0.7 and avg_danceability >= 0.7:
        label = "Lagu party"
    elif avg_energy >= 0.7:
        label = "Lagu energik"
    else:
        label = "Lagu dengan karakter campuran"

    print(f"Cluster {cluster_id} = {label} (avg energy={avg_energy:.2f}, avg danceability={avg_danceability:.2f})")
