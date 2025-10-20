import pandas as pd

# 1. Membaca data dari file CSV
df = pd.read_csv('data_sensor.csv')

print("Data awal:")
print(df.head())

# 2. Pembersihan Data (Data Cleaning)
# Isi nilai kosong dengan metode yang sesuai, misal rata-rata kolom masing-masing
for col in ['kelembapan_tanah', 'suhu', 'kelembapan_udara']:
    if col in df.columns:
        df[col].fillna(df[col].mean(), inplace=True)

print("\nData setelah pembersihan:")
print(df.head())

# 3. Penyaringan Data
# Contoh filter: suhu antara 20 dan 30 derajat, kelembapan tanah > 30%
filtered_df = df[
    (df['suhu'] >= 20) & (df['suhu'] <= 30) & (df['kelembapan_tanah'] > 30)
]

print("\nData setelah penyaringan (suhu 20-30 dan kelembapan tanah > 30):")
print(filtered_df.head())

# 4. Agregasi Data
# Contoh agregasi: rata-rata kelembapan tanah, suhu, dan kelembapan udara per hari
# Asumsi ada kolom 'tanggal' dengan format tanggal
if 'tanggal' in df.columns:
    df['tanggal'] = pd.to_datetime(df['tanggal'])
    agg_df = df.groupby(df['tanggal'].dt.date)[['kelembapan_tanah', 'suhu', 'kelembapan_udara']].mean().reset_index()
    print("\nRata-rata per hari:")
    print(agg_df)
else:
    print("\nKolom 'tanggal' tidak ditemukan, agregasi per hari tidak bisa dilakukan.")
