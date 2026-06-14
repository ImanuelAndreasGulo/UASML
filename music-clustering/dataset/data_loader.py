# ==================================================
# Modul: data_loader
# Tugas: memuat dan memvalidasi dataset
# ==================================================

import os
import pandas as pd


def load_dataset():
    """Memuat dataset SpotifyFeatures.csv dan memvalidasi kolom."""
    # Pastikan file CSV berada di lokasi yang benar
    script_dir = os.path.dirname(os.path.abspath(__file__))
    kandidat_path = [
        os.path.join(script_dir, "SpotifyFeatures.csv"),
        os.path.join(script_dir, "dataset", "SpotifyFeatures.csv"),
        os.path.join(os.path.dirname(script_dir), "dataset", "SpotifyFeatures.csv"),
    ]

    data_path = None
    for path in kandidat_path:
        if os.path.exists(path):
            data_path = path
            break

    if data_path is None:
        raise FileNotFoundError(
            "File SpotifyFeatures.csv tidak ditemukan. Pastikan berada di folder dataset."
        )

    df = pd.read_csv(data_path)

    # Validasi kolom yang dibutuhkan
    kolom_wajib = {"track_name", "energy", "danceability"}
    if not kolom_wajib.issubset(df.columns):
        kolom_hilang = kolom_wajib.difference(df.columns)
        raise ValueError(
            f"Kolom berikut tidak ditemukan di dataset: {', '.join(kolom_hilang)}"
        )

    return df
