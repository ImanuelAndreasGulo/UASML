# Music Clustering (Energy & Danceability)

Proyek ini melakukan clustering karakteristik lagu berdasarkan fitur **energy** dan **danceability** menggunakan algoritma K-Means. Visualisasi elbow method dan hasil clustering ditampilkan untuk membantu memilih jumlah cluster terbaik.

## Fitur
- Memuat dataset **SpotifyFeatures.csv**
- Normalisasi fitur (z-score)
- Perhitungan WCSS untuk elbow method
- K-Means berbasis NumPy (tanpa ketergantungan sklearn)
- Visualisasi elbow dan scatter plot hasil cluster
- Interpretasi sederhana tiap cluster

## Struktur Proyek
- `main.py` – Orkestrasi alur program
- `data_loader.py` – Memuat dan memvalidasi dataset
- `clustering.py` – Normalisasi, elbow method, dan K-Means
- `visualization.py` – Plot elbow dan hasil cluster
- `interpretation.py` – Interpretasi sederhana cluster
- `SpotifyFeatures.csv` – Dataset
- `requirements.txt` – Dependensi

## Prasyarat
- Python 3.9+

## Instalasi
Buat dan aktifkan virtual environment, lalu install dependensi:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Menjalankan Program
```bash
python main.py
```

Program akan:
1. Menampilkan contoh data
2. Menampilkan grafik elbow method
3. Meminta input jumlah cluster (2–10)
4. Menampilkan hasil clustering dan visualisasi
5. Menampilkan interpretasi cluster

## Catatan
- Implementasi K-Means di `clustering.py` menggunakan NumPy agar tidak bergantung pada sklearn.
- Jika dataset tidak ditemukan, pastikan file `SpotifyFeatures.csv` berada di folder yang sama dengan `main.py`.

## Lisensi
Bebas digunakan untuk kebutuhan akademik/edukasi.
