import pandas as pd
import pickle
from pathlib import Path
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

print("Melatih model clustering...")

base_dir = Path(__file__).resolve().parent
file_path = base_dir / "dataset" / "SpotifyFeatures.csv"

df = pd.read_csv(file_path)
print(f"Dataset: {len(df)} baris")

features = df[["energy", "danceability"]]

scaler = StandardScaler()
scaled_features = scaler.fit_transform(features)

# Elbow method untuk cari k optimal
wcss = []
for k in range(1, 11):
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    km.fit(scaled_features)
    wcss.append(km.inertia_)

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
print(f"Jumlah cluster optimal: k={k}")

kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
cluster_labels = kmeans.fit_predict(scaled_features)

result_df = df[["track_name", "artist_name", "genre", "energy", "danceability"]].copy()
result_df["cluster"] = cluster_labels

# Simpan model, scaler, dan data
model_dir = base_dir / "model"
model_dir.mkdir(exist_ok=True)

with open(model_dir / "kmeans.pkl", "wb") as f:
    pickle.dump(kmeans, f)

with open(model_dir / "scaler.pkl", "wb") as f:
    pickle.dump(scaler, f)

with open(model_dir / "data.pkl", "wb") as f:
    pickle.dump(result_df, f)

with open(model_dir / "k_value.pkl", "wb") as f:
    pickle.dump(k, f)

print("Model, scaler, dan data berhasil disimpan ke folder model/")
print("Selesai training!")
