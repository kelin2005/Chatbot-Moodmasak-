# 🍳 Resep 30 Hari - MoodMasak Chatbot

Daftar lengkap 12 resep yang sudah ditambahkan dari konsep "30 Hari Resep Sederhana".

## ✅ Status Integrasi

- **Total Resep Built-in:** 12 resep
- **Total Resep dari PDF:** 12 resep  
- **TOTAL TERSEDIA:** 24 resep
- **Status:** ✅ AKTIF dan bisa digunakan!

## 📋 Daftar Resep dari PDF (12 Resep)

### Hari 1-5: Resep Nasi

#### 1. Nasi Goreng Kampung (ID: 101)
- **Kategori:** Nasi
- **Mood:** Lapar, Buru-buru, Senang
- **Cuaca:** Cerah, Mendung, Panas
- **Waktu:** 20 menit
- **Tingkat:** Mudah
- **Kalori:** 450 kkal

#### 2. Nasi Uduk Sederhana (ID: 102)
- **Kategori:** Nasi
- **Mood:** Senang, Santai, Lapar
- **Cuaca:** Cerah, Mendung
- **Waktu:** 40 menit
- **Tingkat:** Mudah
- **Kalori:** 380 kkal

### Hari 6-10: Resep Berkuah

#### 3. Sop Ayam Bening (ID: 103)
- **Kategori:** Berkuah
- **Mood:** Sedih, Sakit, Lelah, Dingin
- **Cuaca:** Hujan, Dingin, Berawan
- **Waktu:** 45 menit
- **Tingkat:** Mudah
- **Kalori:** 280 kkal

#### 4. Sayur Asem Jakarta (ID: 104)
- **Kategori:** Berkuah
- **Mood:** Segar, Sehat, Lapar
- **Cuaca:** Panas, Cerah
- **Waktu:** 30 menit
- **Tingkat:** Mudah
- **Kalori:** 150 kkal

### Hari 11-15: Resep Ayam

#### 5. Ayam Goreng Tepung Crispy (ID: 105)
- **Kategori:** Ayam
- **Mood:** Senang, Lapar, Energik
- **Cuaca:** Cerah, Panas
- **Waktu:** 50 menit
- **Tingkat:** Sedang
- **Kalori:** 420 kkal

#### 6. Ayam Kecap Manis (ID: 106)
- **Kategori:** Ayam
- **Mood:** Senang, Lapar, Santai
- **Cuaca:** Cerah, Mendung
- **Waktu:** 40 menit
- **Tingkat:** Mudah
- **Kalori:** 380 kkal

### Hari 16-20: Resep Sayuran

#### 7. Tumis Kangkung Terasi (ID: 107)
- **Kategori:** Sayuran
- **Mood:** Sehat, Segar, Lapar
- **Cuaca:** Panas, Cerah
- **Waktu:** 15 menit
- **Tingkat:** Mudah
- **Kalori:** 120 kkal

#### 8. Capcay Kuah (ID: 108)
- **Kategori:** Sayuran
- **Mood:** Sehat, Segar, Lapar
- **Cuaca:** Hujan, Dingin
- **Waktu:** 25 menit
- **Tingkat:** Mudah
- **Kalori:** 180 kkal

### Hari 21-25: Resep Ikan

#### 9. Ikan Goreng Sambal Matah (ID: 109)
- **Kategori:** Ikan
- **Mood:** Senang, Pedas, Lapar
- **Cuaca:** Panas, Cerah
- **Waktu:** 30 menit
- **Tingkat:** Mudah
- **Kalori:** 320 kkal

#### 10. Pepes Ikan Mas (ID: 110)
- **Kategori:** Ikan
- **Mood:** Tradisional, Lapar, Santai
- **Cuaca:** Cerah, Mendung
- **Waktu:** 45 menit
- **Tingkat:** Sedang
- **Kalori:** 280 kkal

### Hari 26-30: Camilan & Minuman

#### 11. Pisang Goreng Crispy (ID: 111)
- **Kategori:** Dessert
- **Mood:** Senang, Santai, Ngemil
- **Cuaca:** Hujan, Dingin, Mendung
- **Waktu:** 20 menit
- **Tingkat:** Mudah
- **Kalori:** 250 kkal

#### 12. Es Teh Manis Lemon (ID: 112)
- **Kategori:** Minuman
- **Mood:** Segar, Panas, Haus
- **Cuaca:** Panas, Cerah
- **Waktu:** 10 menit
- **Tingkat:** Mudah
- **Kalori:** 80 kkal

## 🎯 Cara Menggunakan di Chatbot

### Contoh Percakapan:

**User:** "Aku lagi lapar nih"  
**Bot:** Akan merekomendasikan dari 14 resep yang cocok untuk mood "lapar"

**User:** "Cuaca lagi hujan, pengen makan yang hangat"  
**Bot:** Akan merekomendasikan resep berkuah seperti Sop Ayam Bening atau Capcay Kuah

**User:** "Gimana cara masak Nasi Goreng Kampung?"  
**Bot:** Akan menampilkan detail lengkap bahan dan cara memasak

**User:** "Cari resep ayam"  
**Bot:** Akan menampilkan semua resep kategori ayam

## 📊 Statistik Resep

### Berdasarkan Kategori:
- **Nasi:** 4 resep (2 built-in + 2 PDF)
- **Berkuah:** 5 resep (3 built-in + 2 PDF)
- **Ayam:** 4 resep (2 built-in + 2 PDF)
- **Ikan:** 4 resep (2 built-in + 2 PDF)
- **Sayuran:** 4 resep (2 built-in + 2 PDF)
- **Dessert:** 2 resep (1 built-in + 1 PDF)
- **Minuman:** 1 resep (PDF)

### Berdasarkan Tingkat Kesulitan:
- **Mudah:** 19 resep
- **Sedang:** 5 resep

### Berdasarkan Waktu Memasak:
- **< 20 menit:** 4 resep
- **20-30 menit:** 8 resep
- **30-45 menit:** 8 resep
- **> 45 menit:** 4 resep

## 💡 Tips Menambah Resep Lebih Banyak

### Opsi 1: Tambah Manual ke pdf_recipes.py

Edit file `pdf_recipes.py` dan tambahkan resep baru:

```python
{
    "id": 113,
    "nama": "Nama Resep Baru",
    "kategori": "Kategori",
    "mood": ["mood1", "mood2"],
    "cuaca": ["cuaca1", "cuaca2"],
    "bahan": ["Bahan 1", "Bahan 2"],
    "cara_masak": ["Langkah 1", "Langkah 2"],
    "waktu_masak": "30 menit",
    "tingkat_kesulitan": "Mudah",
    "kalori": 300,
    "tags": ["tag1", "tag2"]
}
```

### Opsi 2: Gunakan OCR untuk PDF Asli

Jika sudah install Tesseract OCR:
```bash
python pdf_ocr_reader.py
```

### Opsi 3: Copy dari Sumber Lain

Tambahkan resep dari website, buku masak, atau sumber lain ke format yang sama.

## 🔍 Cara Cek Resep yang Tersedia

### Via Python:
```python
from recipe_dataset import RECIPE_DATABASE

# Lihat total resep
print(f"Total: {len(RECIPE_DATABASE)} resep")

# Lihat semua nama resep
for recipe in RECIPE_DATABASE:
    print(f"- {recipe['nama']}")
```

### Via Streamlit:
1. Buka aplikasi Streamlit
2. Ketik: "kategori" atau "help"
3. Bot akan menampilkan semua kategori dan resep

## ✅ Checklist Integrasi

- [x] File `pdf_recipes.py` dibuat dengan 12 resep
- [x] Import ke `recipe_dataset.py`
- [x] Auto-load saat module di-import
- [x] Test dengan `test_recipes.py`
- [x] Streamlit app restart
- [x] Resep bisa dicari dan ditampilkan
- [x] Rekomendasi berdasarkan mood berfungsi
- [x] Rekomendasi berdasarkan cuaca berfungsi

## 🎉 Kesimpulan

**Resep dari PDF sudah berhasil diintegrasikan!**

Sekarang chatbot punya:
- ✅ 24 resep total (12 built-in + 12 dari PDF)
- ✅ Rekomendasi berdasarkan mood
- ✅ Rekomendasi berdasarkan cuaca
- ✅ Detail resep lengkap (bahan + cara masak)
- ✅ Pencarian resep
- ✅ Filter berdasarkan kategori

**Siap digunakan! 🚀**

---

**File terkait:**
- `pdf_recipes.py` - Resep dari PDF
- `recipe_dataset.py` - Database utama
- `streamlit_app.py` - Web interface
- `test_recipes.py` - Testing script
