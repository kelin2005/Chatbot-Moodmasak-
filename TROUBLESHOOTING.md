# 🔧 Troubleshooting - MoodMasak Chatbot

Solusi untuk masalah umum yang mungkin terjadi.

## ❌ Error: AttributeError: '_io.BufferedWriter' object has no attribute 'buffer'

### Gejala
```
AttributeError: '_io.BufferedWriter' object has no attribute 'buffer'
File "chatbot.py", line 17, in <module>
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
```

### Penyebab
Konflik encoding setup antara chatbot.py dan Streamlit. Streamlit sudah menghandle encoding sendiri.

### Solusi
✅ **Sudah diperbaiki!** 

File `chatbot.py` sudah diupdate untuk skip encoding setup jika running di Streamlit.

### Jika Masih Error
Edit `chatbot.py` line 14-23, ganti dengan:

```python
# Skip encoding setup completely
pass
```

---

## ❌ Error: Tesseract not found

### Gejala
```
TesseractNotFoundError: tesseract is not installed
```

### Solusi
1. Download Tesseract: https://github.com/UB-Mannheim/tesseract/wiki
2. Install ke: `C:\Program Files\Tesseract-OCR`
3. Atau edit `pdf_ocr_reader.py` line 15 dengan path yang benar

---

## ❌ Error: Module 'recipe_dataset' not found

### Gejala
```
ModuleNotFoundError: No module named 'recipe_dataset'
```

### Solusi
Pastikan file `recipe_dataset.py` ada di folder yang sama dengan `chatbot.py`

---

## ❌ Error: OpenAI API Key Invalid

### Gejala
```
Error code: 401 - Invalid API key
```

### Solusi
1. Buat file `.env` dari `.env.example`
2. Tambahkan API key yang valid:
   ```
   OPENAI_API_KEY=sk-your-actual-api-key-here
   ```
3. Atau set `ENABLE_LLM = False` di `config.py` untuk mode fallback

---

## ❌ Streamlit Port Already in Use

### Gejala
```
OSError: [Errno 98] Address already in use
```

### Solusi
Gunakan port lain:
```bash
streamlit run streamlit_app.py --server.port 8503
```

Atau kill process yang menggunakan port:
```bash
# Windows
netstat -ano | findstr :8501
taskkill /PID <PID> /F

# Linux/Mac
lsof -i :8501
kill -9 <PID>
```

---

## ⚠️ Warning: PDF tidak bisa dibaca

### Gejala
```
Berhasil mengekstrak 0 resep dari PDF
```

### Penyebab
PDF berisi gambar/scan, bukan teks yang bisa di-copy.

### Solusi
1. **Gunakan OCR**: Jalankan `python pdf_ocr_reader.py`
2. **Online OCR**: Upload ke https://www.onlineocr.net/
3. **Manual Input**: Copy resep manual ke `recipe_dataset.py`

---

## ❌ Streamlit App Blank/Tidak Muncul

### Solusi
1. Refresh browser (Ctrl+F5)
2. Clear browser cache
3. Coba browser lain
4. Restart Streamlit:
   ```bash
   # Kill process
   taskkill /F /IM python.exe
   
   # Jalankan lagi
   streamlit run streamlit_app.py
   ```

---

## ❌ Error: No module named 'streamlit'

### Solusi
```bash
pip install streamlit
```

Atau install semua dependencies:
```bash
pip install -r requirements.txt
```

---

## ❌ Chatbot Tidak Merespons

### Gejala
User mengirim pesan tapi bot tidak reply.

### Solusi
1. **Cek console** untuk error messages
2. **Cek API keys** di `.env`
3. **Mode fallback**: Set `ENABLE_LLM = False` di `config.py`
4. **Restart app**: Stop dan jalankan ulang

---

## ❌ Unicode/Emoji Error di Console

### Gejala
```
UnicodeEncodeError: 'charmap' codec can't encode character
```

### Solusi
Sudah diperbaiki di `chatbot.py`. Jika masih error:

```bash
# Windows: Set console encoding
chcp 65001
```

Atau jalankan via Streamlit (tidak ada masalah encoding).

---

## 🔍 Debug Mode

### Aktifkan Logging
Edit `config.py`:
```python
ENABLE_LOGGING = True
LOG_LEVEL = "DEBUG"
```

Lihat log di file `moodmasak.log`

### Streamlit Debug
```bash
streamlit run streamlit_app.py --logger.level=debug
```

---

## 📞 Masih Ada Masalah?

1. **Cek error message** di console
2. **Lihat log file** `moodmasak.log`
3. **Cek dokumentasi**:
   - README.md
   - STREAMLIT_README.md
   - PDF_INTEGRATION_README.md
   - OCR_SETUP_GUIDE.md

---

## ✅ Quick Fixes

### Reset Everything
```bash
# Kill all Python processes
taskkill /F /IM python.exe

# Clear cache
streamlit cache clear

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Run fresh
streamlit run streamlit_app.py
```

### Minimal Working Setup
Jika semua gagal, gunakan setup minimal:

1. **Disable LLM**: `ENABLE_LLM = False` di `config.py`
2. **Disable Weather**: `ENABLE_WEATHER_API = False` di `config.py`
3. **Gunakan resep built-in** saja (12 resep)
4. **Jalankan Streamlit**: `streamlit run streamlit_app.py`

Chatbot akan tetap berfungsi dengan mode fallback!

---

**Updated:** Oct 20, 2025
