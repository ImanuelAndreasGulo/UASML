# ==================================================
# Clustering Karakteristik Lagu Berdasarkan Fitur Energy dan Danceability
# Menggunakan Algoritma K-Means
# ==================================================

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from pathlib import Path

# ============================================
# 1. DATASET SPOTIFY
# ============================================
print("=" * 50)
print("1. DATASET SPOTIFY")
print("=" * 50)

base_dir = Path(__file__).resolve().parent
file_path = base_dir / "dataset" / "SpotifyFeatures.csv"
try:
    df = pd.read_csv(file_path)
except FileNotFoundError:
    print("Error: File dataset tidak ditemukan. Pastikan file ada di folder dataset/SpotifyFeatures.csv")
    raise

print(df.head())
print(f"\nTotal data: {len(df)} baris\n")

# ============================================
# 2. PREPROCESSING
# ============================================
print("=" * 50)
print("2. PREPROCESSING")
print("=" * 50)

features = df[["energy", "danceability"]]
print("Fitur yang digunakan: energy, danceability")

scaler = StandardScaler()
scaled_features = scaler.fit_transform(features)
print("Data berhasil dinormalisasi (StandardScaler)\n")

# ============================================
# 3. ELBOW METHOD (Mencari jumlah cluster terbaik)
# ============================================
print("=" * 50)
print("3. ELBOW METHOD")
print("=" * 50)

wcss = []
max_k = 10
for k in range(1, max_k + 1):
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(scaled_features)
    wcss.append(kmeans.inertia_)

def find_elbow(wcss):
    n = len(wcss)
    if n < 3:
        return 2
    x0, y0 = 1, wcss[0]
    x1, y1 = n, wcss[-1]
    distances = []
    for i in range(n):
        xi, yi = i + 1, wcss[i]
        num = abs((y1 - y0) * xi - (x1 - x0) * yi + x1 * y0 - y1 * x0)
        den = ((y1 - y0) ** 2 + (x1 - x0) ** 2) ** 0.5
        distances.append(num / den)
    return distances.index(max(distances)) + 1

k = find_elbow(wcss)
print(f"Jumlah cluster optimal (elbow): k = {k}")

plt.figure(figsize=(8, 5))
plt.plot(range(1, max_k + 1), wcss, marker="o", color="b")
plt.axvline(x=k, color="r", linestyle="--", label=f"k optimal = {k}")
plt.title("Elbow Method")
plt.xlabel("Jumlah Cluster (k)")
plt.ylabel("WCSS")
plt.grid(True)
plt.legend()
plt.show()

# ============================================
# 4. K-MEANS CLUSTERING (dengan K terbaik)
# ============================================
print("=" * 50)
print("4. K-MEANS CLUSTERING")
print("=" * 50)

kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
cluster_labels = kmeans.fit_predict(scaled_features)
print(f"K-Means berhasil dijalankan dengan k={k}\n")

# ============================================
# 5. MODEL CLUSTERING
# ============================================
print("=" * 50)
print("5. MODEL CLUSTERING")
print("=" * 50)

result_df = df[["track_name", "energy", "danceability"]].copy()
result_df["cluster"] = cluster_labels

print("Hasil clustering (20 data pertama):")
print(result_df.head(20))
print(f"\nDistribusi cluster:")
print(result_df["cluster"].value_counts().sort_index().to_string())
print()

# ============================================
# 6. INTERPRETASI CLUSTER
# ============================================
print("=" * 50)
print("6. INTERPRETASI CLUSTER")
print("=" * 50)

for cluster_id in sorted(result_df["cluster"].unique()):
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

    print(f"Cluster {cluster_id} = {label}")
    print(f"   - Rata-rata energy:      {avg_energy:.2f}")
    print(f"   - Rata-rata danceability: {avg_danceability:.2f}")
    print(f"   - Jumlah anggota:         {len(cluster_data)}")
    print()

# ============================================
# 7. VISUALISASI & KESIMPULAN
# ============================================
print("=" * 50)
print("7. VISUALISASI & KESIMPULAN")
print("=" * 50)

plt.figure(figsize=(8, 6))
scatter = plt.scatter(
    result_df["energy"],
    result_df["danceability"],
    c=result_df["cluster"],
    cmap="viridis",
    alpha=0.7,
)
plt.title("Hasil Clustering Lagu (Energy vs Danceability)")
plt.xlabel("Energy")
plt.ylabel("Danceability")
plt.colorbar(scatter, label="Cluster")
plt.grid(True)
plt.show()

print("Kesimpulan:")
print(f"- Dataset berhasil dikelompokkan menjadi {k} cluster")
print("- Setiap cluster memiliki karakteristik energy dan danceability yang berbeda")
print("- Informasi ini dapat digunakan untuk rekomendasi lagu berdasarkan preferensi pengguna")
