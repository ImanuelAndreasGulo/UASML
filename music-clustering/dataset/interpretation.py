# ==================================================
# Modul: interpretation
# Tugas: interpretasi sederhana hasil cluster
# ==================================================


def interpret_clusters(df):
    """Menampilkan interpretasi sederhana setiap cluster."""
    print("\nInterpretasi cluster (contoh sederhana):")
    for cluster_id in sorted(df["cluster"].unique()):
        if cluster_id == 0:
            kategori = "Lagu santai"
        elif cluster_id == 1:
            kategori = "Lagu party"
        elif cluster_id == 2:
            kategori = "Lagu energik"
        else:
            kategori = "Lagu lainnya (campuran karakteristik)"
        print(f"- Cluster {cluster_id}: {kategori}")
