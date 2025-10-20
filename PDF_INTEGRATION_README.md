# 📄 Integrasi PDF untuk MoodMasak Chatbot

Dokumentasi untuk menambahkan resep dari file PDF ke dalam chatbot.

## 🎯 Yang Sudah Dibuat

### 1. **pdf_reader.py** - Modul PDF Reader
Modul untuk membaca dan mengekstrak resep dari file PDF.

**Fitur:**
- ✅ Baca teks dari PDF
- ✅ Ekstrak nama resep
- ✅ Ekstrak bahan-bahan
- ✅ Ekstrak cara memasak
- ✅ Auto-detect kategori, mood, dan cuaca
- ✅ Generate tags otomatis

### 2. **recipe_dataset.py** - Updated
Ditambahkan fungsi untuk integrasi PDF:
- `load_pdf_recipes()` - Load resep dari PDF
- `get_all_recipes_with_pdf()` - Gabungkan resep built-in + PDF
- `initialize_with_pdf()` - Inisialisasi database dengan PDF

## 📋 Catatan Penting tentang PDF Anda

**File:** `ref-simple-resep-30-hari.pdf`

Setelah analisis, PDF ini kemungkinan:
- ❌ **Berisi gambar/scan** (bukan teks yang bisa di-copy)
- ❌ **Format khusus** yang tidak bisa diekstrak sebagai plain text

### Solusi:

#### **Opsi 1: Manual Input (Recommended)**
Karena PDF berisi gambar, cara terbaik adalah input manual ke `recipe_dataset.py`:

```python
# Tambahkan di RECIPE_DATABASE
{
    "id": 13,
    "nama": "Nama Resep dari PDF",
    "kategori": "Kategori",
    "mood": ["senang", "lapar"],
    "cuaca": ["cerah"],
    "bahan": [
        "Bahan 1",
        "Bahan 2",
        # ... dst
    ],
    "cara_masak": [
        "Langkah 1",
        "Langkah 2",
        # ... dst
    ],
    "waktu_masak": "30 menit",
    "tingkat_kesulitan": "Mudah",
    "kalori": 300,
    "tags": ["lezat", "praktis"]
}
```

#### **Opsi 2: OCR (Optical Character Recognition)**
Jika PDF berisi scan/gambar, gunakan OCR:

```bash
# Install library OCR
pip install pytesseract pillow pdf2image

# Install Tesseract OCR
# Windows: Download dari https://github.com/UB-Mannheim/tesseract/wiki
```

Saya bisa buatkan script OCR jika diperlukan.

#### **Opsi 3: PDF dengan Teks yang Bisa Di-copy**
Jika Anda punya PDF lain yang teksnya bisa di-copy, modul `pdf_reader.py` sudah siap digunakan.

## 🚀 Cara Menggunakan (Jika PDF Berisi Teks)

### 1. Otomatis Load saat Import

Edit `recipe_dataset.py`, uncomment baris terakhir:

```python
# Auto-load PDF saat module di-import
initialize_with_pdf()  # <- Uncomment ini
```

### 2. Manual Load dalam Code

```python
from recipe_dataset import initialize_with_pdf

# Load resep dari PDF
initialize_with_pdf("ref-simple-resep-30-hari.pdf")

# Sekarang RECIPE_DATABASE sudah berisi resep dari PDF
```

### 3. Gunakan di Streamlit App

Edit `streamlit_app.py`, tambahkan di awal:

```python
from recipe_dataset import initialize_with_pdf

# Load PDF recipes saat app start
initialize_with_pdf()
```

## 📝 Format PDF yang Didukung

Modul `pdf_reader.py` bisa membaca PDF dengan format:

```
Resep 1: Nama Resep
Bahan-bahan:
- Bahan 1
- Bahan 2

Cara Memasak:
1. Langkah 1
2. Langkah 2

---

Resep 2: Nama Resep Lain
...
```

## 🔧 Kustomisasi Parser

Jika format PDF Anda berbeda, edit fungsi di `pdf_reader.py`:

### Ubah Pattern Pemisah Resep
```python
# Line 51 di pdf_reader.py
recipe_sections = re.split(r'\n(?=Resep \d+|Hari \d+|Day \d+)', text)
```

Ganti pattern sesuai format PDF Anda.

### Ubah Pattern Ekstraksi
```python
# Nama resep
nama_match = re.search(r'(?:Resep|Nama|Judul)[:\s]+([^\n]+)', text)

# Bahan
bahan_section = re.search(r'(?:Bahan[- ]?bahan|Ingredients)[:\s]+...', text)

# Cara masak
steps_section = re.search(r'(?:Cara|Langkah|Steps)[:\s]+...', text)
```

## 🧪 Testing

### Test Baca PDF
```bash
python test_pdf.py
```

### Test Ekstraksi Resep
```bash
python pdf_reader.py
```

### Test Integrasi
```python
from recipe_dataset import get_all_recipes_with_pdf

recipes = get_all_recipes_with_pdf()
print(f"Total resep: {len(recipes)}")
```

## 💡 Rekomendasi

Untuk PDF `ref-simple-resep-30-hari.pdf` Anda:

### **Solusi Terbaik: Input Manual**

Buat file `pdf_recipes.py`:

```python
"""
Resep dari PDF ref-simple-resep-30-hari.pdf
Input manual karena PDF berisi gambar
"""

PDF_RECIPES = [
    {
        "id": 101,
        "nama": "Resep Hari 1",
        "kategori": "Nasi",
        "mood": ["senang", "lapar"],
        "cuaca": ["cerah"],
        "bahan": [
            "Lihat PDF halaman 1 untuk detail"
        ],
        "cara_masak": [
            "Lihat PDF halaman 1 untuk detail"
        ],
        "waktu_masak": "30 menit",
        "tingkat_kesulitan": "Mudah",
        "kalori": 300,
        "tags": ["praktis", "30-hari"]
    },
    # Tambahkan 29 resep lainnya...
]
```

Lalu import di `recipe_dataset.py`:

```python
try:
    from pdf_recipes import PDF_RECIPES
    RECIPE_DATABASE.extend(PDF_RECIPES)
except ImportError:
    pass
```

## 📚 Dependencies

```bash
pip install PyPDF2  # Sudah terinstall
```

Untuk OCR (opsional):
```bash
pip install pytesseract pillow pdf2image
```

## ❓ FAQ

**Q: Kenapa PDF saya tidak bisa dibaca?**  
A: PDF kemungkinan berisi gambar/scan. Gunakan OCR atau input manual.

**Q: Bagaimana cara tahu PDF saya berisi teks atau gambar?**  
A: Buka PDF, coba copy-paste teks. Jika bisa, berarti berisi teks.

**Q: Bisa buatkan script OCR?**  
A: Ya, bisa. Tapi perlu install Tesseract OCR terlebih dahulu.

## 🎯 Kesimpulan

**Status Integrasi PDF:**
- ✅ Modul PDF reader sudah dibuat
- ✅ Integrasi dengan recipe_dataset sudah siap
- ⚠️ PDF Anda berisi gambar, perlu OCR atau input manual
- ✅ Infrastruktur siap untuk PDF yang berisi teks

**Next Steps:**
1. Coba copy-paste teks dari PDF
2. Jika tidak bisa, gunakan input manual atau OCR
3. Atau berikan PDF lain yang berisi teks yang bisa di-copy

---

Butuh bantuan lebih lanjut? Tanya saja! 🚀
