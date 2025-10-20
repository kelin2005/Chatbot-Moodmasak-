import math
# Data teman-teman
data = [
 {"nama": "Agnes", "fitur": [1, 0, 1], "makanan": "Seblak"},
 {"nama": "Selvi", "fitur": [0, 1, 1], "makanan": "Es Coklat"},
 {"nama": "Nayra", "fitur": [1, 0, 0], "makanan": "Mie Pedas"},
 {"nama": "Rayi", "fitur": [0, 1, 0], "makanan": "Pancake"},
 {"nama": "Juli", "fitur": [1, 0, 1], "makanan": "Ayam Geprek"},
]
# Data teman baru (Fulan)
fulan_fitur = [1, 0, 1]
# Fungsi Euclidean Distance
def euclidean_distance(a, b):
 return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))
# Hitung jarak Fulan ke semua data
jarak_semua = []
for teman in data:
 jarak = euclidean_distance(teman["fitur"], fulan_fitur)
 jarak_semua.append((teman["nama"], jarak, teman["makanan"]))
# Urutkan berdasarkan jarak terdekat
jarak_semua.sort(key=lambda x: x[1])
# Ambil k tetangga terdekat (k = 3)
k = 3
tetangga_terdekat = jarak_semua[:k]
# Tampilkan tetangga terdekat
print("3 Tetangga Terdekat:")
for nama, jarak, makanan in tetangga_terdekat:
 print(f"- {nama} (jarak: {jarak:.2f}) → {makanan}")
# Voting mayoritas makanan favorit
from collections import Counter
makanan_list = [makanan for _, _, makanan in tetangga_terdekat]
hasil_voting = Counter(makanan_list).most_common(1)[0][0]
# Output rekomendasi
print(f"\nRekomendasi makanan untuk Fulan: {hasil_voting}")