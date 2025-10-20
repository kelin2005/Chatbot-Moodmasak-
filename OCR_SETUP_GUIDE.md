# 🔍 Panduan Setup OCR untuk Membaca PDF

Panduan lengkap untuk setup OCR (Optical Character Recognition) agar bisa membaca PDF yang berisi gambar/scan.

## 📋 Yang Sudah Dibuat

✅ **pdf_ocr_reader.py** - Script OCR untuk membaca PDF gambar  
✅ **Libraries terinstall** - pdf2image, pillow, pytesseract  
⚠️ **Tesseract OCR** - Perlu diinstall manual (gratis)

## 🚀 Cara Install Tesseract OCR

### Windows

#### Step 1: Download Tesseract
1. Buka: https://github.com/UB-Mannheim/tesseract/wiki
2. Download installer Windows (64-bit): `tesseract-ocr-w64-setup-5.x.x.exe`
3. File size ~60MB

#### Step 2: Install Tesseract
1. Jalankan installer yang sudah didownload
2. **PENTING:** Install ke folder default: `C:\Program Files\Tesseract-OCR`
3. Saat install, centang **"Additional language data"**
4. Pilih bahasa: **Indonesian** dan **English**
5. Klik Install

#### Step 3: Verifikasi Instalasi
Buka Command Prompt dan ketik:
```bash
tesseract --version
```

Jika muncul versi Tesseract, berarti berhasil!

### Alternatif: Install ke Folder Lain

Jika install ke folder lain, edit `pdf_ocr_reader.py` line 15:

```python
TESSERACT_PATH = r"D:\TesseractOCR\tesseract.exe"  # Sesuaikan path
```

## 📖 Cara Menggunakan OCR

### 1. Jalankan Script OCR

```bash
python pdf_ocr_reader.py
```

Script akan:
1. ✅ Konversi PDF ke gambar
2. ✅ OCR setiap halaman
3. ✅ Simpan hasil ke `pdf_ocr_result.txt`
4. ✅ Ekstrak resep otomatis
5. ✅ Simpan resep ke `ocr_recipes.py`

### 2. Proses Akan Memakan Waktu

Untuk PDF 30 halaman:
- Konversi: ~2-3 menit
- OCR: ~5-10 menit
- **Total: ~10-15 menit**

### 3. Hasil OCR

File yang dihasilkan:
- `pdf_ocr_result.txt` - Teks mentah hasil OCR
- `ocr_recipes.py` - Resep dalam format Python

## 🔧 Integrasi dengan Chatbot

### Opsi 1: Auto-load dari ocr_recipes.py

Edit `recipe_dataset.py`, tambahkan:

```python
# Di bagian import
try:
    from ocr_recipes import OCR_RECIPES
    RECIPE_DATABASE.extend(OCR_RECIPES)
    print(f"Loaded {len(OCR_RECIPES)} recipes from OCR")
except ImportError:
    pass
```

### Opsi 2: Manual Review & Edit

1. Buka `pdf_ocr_result.txt`
2. Review hasil OCR (mungkin ada typo)
3. Edit `ocr_recipes.py` untuk perbaiki data
4. Import ke `recipe_dataset.py`

## 💡 Tips untuk Hasil OCR Terbaik

### 1. Kualitas PDF
- ✅ PDF dengan resolusi tinggi (300 DPI+)
- ✅ Teks yang jelas dan kontras tinggi
- ⚠️ Hindari PDF yang blur atau gelap

### 2. Bahasa OCR
Script sudah set untuk bahasa Indonesia + English:
```python
text = pytesseract.image_to_string(image, lang='ind+eng')
```

### 3. Post-Processing
Hasil OCR mungkin perlu koreksi manual:
- Typo huruf (l vs I, 0 vs O)
- Format yang berantakan
- Angka yang salah baca

## 🎯 Alternatif Jika OCR Tidak Berfungsi

### Opsi A: Manual Input (Tercepat)

Buat file `manual_recipes.py`:

```python
MANUAL_RECIPES = [
    {
        "id": 101,
        "nama": "Resep Hari 1 - [Nama dari PDF]",
        "kategori": "Nasi",
        "mood": ["senang", "lapar"],
        "cuaca": ["cerah"],
        "bahan": [
            "Bahan 1",
            "Bahan 2",
            # ... copy dari PDF
        ],
        "cara_masak": [
            "Langkah 1",
            "Langkah 2",
            # ... copy dari PDF
        ],
        "waktu_masak": "30 menit",
        "tingkat_kesulitan": "Mudah",
        "kalori": 300,
        "tags": ["praktis", "30-hari"]
    },
    # ... 29 resep lainnya
]
```

### Opsi B: Online OCR Tools

Jika install Tesseract sulit, gunakan online OCR:
1. https://www.onlineocr.net/
2. https://www.i2ocr.com/
3. Upload PDF → Download hasil TXT
4. Copy-paste ke `pdf_ocr_result.txt`

### Opsi C: Google Drive OCR

1. Upload PDF ke Google Drive
2. Klik kanan → Open with → Google Docs
3. Google akan auto-OCR
4. Copy teks ke file

## 📊 Perbandingan Metode

| Metode | Waktu | Akurasi | Effort |
|--------|-------|---------|--------|
| **OCR Otomatis** | 10-15 min | 85-95% | Rendah |
| **Manual Input** | 2-3 jam | 100% | Tinggi |
| **Online OCR** | 30 min | 80-90% | Sedang |
| **Google Drive** | 20 min | 85-90% | Sedang |

## 🐛 Troubleshooting

### Error: "Tesseract not found"
**Solusi:**
1. Pastikan Tesseract terinstall di `C:\Program Files\Tesseract-OCR`
2. Atau edit path di `pdf_ocr_reader.py`

### Error: "poppler not found"
**Solusi:**
```bash
# Download poppler untuk Windows
# https://github.com/oschwartz10612/poppler-windows/releases
# Extract dan tambahkan ke PATH
```

### OCR Hasil Buruk
**Solusi:**
1. Cek kualitas PDF (harus jelas, tidak blur)
2. Tingkatkan DPI: ubah `dpi=300` jadi `dpi=600`
3. Pre-process gambar (brightness, contrast)

### Proses Terlalu Lama
**Solusi:**
1. Proses per halaman, bukan sekaligus
2. Kurangi DPI jadi 200
3. Gunakan online OCR untuk PDF besar

## 📝 Contoh Output

### pdf_ocr_result.txt
```
--- HALAMAN 1 ---

Resep Hari 1: Nasi Goreng Sederhana

Bahan-bahan:
- 2 piring nasi putih
- 2 butir telur
- 3 siung bawang putih
...
```

### ocr_recipes.py
```python
OCR_RECIPES = [
    {
        "id": 101,
        "nama": "Nasi Goreng Sederhana",
        "kategori": "Nasi",
        ...
    },
]
```

## ✅ Checklist Setup

- [ ] Download Tesseract OCR
- [ ] Install Tesseract ke `C:\Program Files\Tesseract-OCR`
- [ ] Verifikasi dengan `tesseract --version`
- [ ] Jalankan `python pdf_ocr_reader.py`
- [ ] Review hasil di `pdf_ocr_result.txt`
- [ ] Edit `ocr_recipes.py` jika perlu
- [ ] Import ke `recipe_dataset.py`
- [ ] Test chatbot dengan resep baru

## 🎉 Setelah Setup Berhasil

Chatbot akan punya:
- ✅ 12 resep built-in
- ✅ 30 resep dari PDF (via OCR)
- ✅ **Total: 42+ resep!**

## 📞 Bantuan

Jika ada masalah:
1. Cek error message
2. Lihat troubleshooting di atas
3. Atau gunakan alternatif manual input

---

**Good luck! 🚀**

Setelah Tesseract terinstall, jalankan:
```bash
python pdf_ocr_reader.py
```
