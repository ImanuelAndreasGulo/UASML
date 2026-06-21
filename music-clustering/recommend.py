import pickle
import random
from pathlib import Path

base_dir = Path(__file__).resolve().parent
model_dir = base_dir / "model"

if not model_dir.exists():
    print("Model belum ada. Silakan jalankan train_model.py terlebih dahulu.")
    exit(1)

with open(model_dir / "kmeans.pkl", "rb") as f:
    kmeans = pickle.load(f)

with open(model_dir / "scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

with open(model_dir / "data.pkl", "rb") as f:
    df = pickle.load(f)

with open(model_dir / "k_value.pkl", "rb") as f:
    k = pickle.load(f)

# Interpretasi cluster
def interpret_cluster(cluster_id):
    cluster_data = df[df["cluster"] == cluster_id]
    avg_energy = cluster_data["energy"].mean()
    avg_dance = cluster_data["danceability"].mean()

    if avg_energy < 0.4 and avg_dance < 0.4:
        label = "Santai (relax)"
    elif avg_energy >= 0.7 and avg_dance >= 0.7:
        label = "Party (high energy + danceable)"
    elif avg_energy >= 0.7:
        label = "Energik (high energy)"
    else:
        label = "Campuran (moderate)"
    return label

def rekomendasi_by_cluster(cluster_id, limit=10):
    cluster_df = df[df["cluster"] == cluster_id]
    return cluster_df.sample(n=min(limit, len(cluster_df)))

def rekomendasi_by_preference(energy, danceability, limit=10):
    import numpy as np
    import pandas as pd
    user_point = scaler.transform(pd.DataFrame([[energy, danceability]], columns=["energy", "danceability"]))
    cluster = kmeans.predict(user_point)[0]
    cluster_df = df[df["cluster"] == cluster]
    cluster_df = cluster_df.copy()
    cluster_df["distance"] = np.sqrt(
        (cluster_df["energy"] - energy) ** 2 +
        (cluster_df["danceability"] - danceability) ** 2
    )
    return cluster_df.sort_values("distance").head(limit)

def print_rekomendasi(rek_df):
    print(f"{'No':<4} {'Track Name':<45} {'Artist':<25} {'Genre':<18} {'Energy':<8} {'Dance':<8}")
    print("-" * 110)
    for i, (_, row) in enumerate(rek_df.iterrows(), 1):
        track = str(row["track_name"])[:42]
        artist = str(row["artist_name"])[:22]
        genre = str(row["genre"])[:15]
        print(f"{i:<4} {track:<45} {artist:<25} {genre:<18} {row['energy']:<8.3f} {row['danceability']:<8.3f}")

def main():
    while True:
        print("\n" + "=" * 60)
        print("APLIKASI REKOMENDASI MUSIK")
        print("Berdasarkan Clustering Energy & Danceability")
        print("=" * 60)

        print(f"\nJumlah cluster tersedia: {k}")
        print("\nDaftar Cluster:")
        for c in range(k):
            label = interpret_cluster(c)
            count = len(df[df["cluster"] == c])
            print(f"  Cluster {c} - {label} ({count} lagu)")

        print("\nPilih metode rekomendasi:")
        print("  1. Rekomendasi berdasarkan cluster")
        print("  2. Rekomendasi berdasarkan preferensi (energy & danceability)")
        print("  3. Keluar")

        pilihan = input("\nMasukkan pilihan (1/2/3): ").strip()

        if pilihan == "1":
            try:
                cid = int(input(f"Masukkan nomor cluster (0-{k-1}): "))
                if cid < 0 or cid >= k:
                    print("Cluster tidak valid!")
                    continue
            except ValueError:
                print("Input harus angka!")
                continue

            label = interpret_cluster(cid)
            rek = rekomendasi_by_cluster(cid)
            print(f"\n--- Rekomendasi dari Cluster {cid} ({label}) ---")
            print_rekomendasi(rek)

        elif pilihan == "2":
            try:
                energy = float(input("Masukkan energy (0.0 - 1.0): "))
                dance = float(input("Masukkan danceability (0.0 - 1.0): "))
                energy = max(0.0, min(1.0, energy))
                dance = max(0.0, min(1.0, dance))
            except ValueError:
                print("Input harus angka!")
                continue

            rek = rekomendasi_by_preference(energy, dance)
            print(f"\n--- Rekomendasi untuk energy={energy:.2f}, danceability={dance:.2f} ---")
            print_rekomendasi(rek)

        elif pilihan == "3":
            print("Terima kasih! Sampai jumpa.")
            break

        else:
            print("Pilihan tidak valid!")

if __name__ == "__main__":
    main()
