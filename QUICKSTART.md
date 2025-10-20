# 🚀 Quick Start Guide - MoodMasak Chatbot

Panduan cepat untuk menjalankan MoodMasak Chatbot dalam 5 menit!

## ⚡ Quick Setup (5 Menit)

### Step 1: Install Python Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Setup API Keys

**Opsi A: Menggunakan File .env (Recommended)**
```bash
# Copy template
copy .env.example .env  # Windows
# atau
cp .env.example .env    # Linux/Mac

# Edit .env dan isi API keys
```

**Opsi B: Edit Langsung di config.py**
```python
# Buka config.py dan edit:
OPENAI_API_KEY = "sk-your-key-here"
WEATHER_API_KEY = "your-weather-key-here"
```

### Step 3: Run!
```bash
python chatbot.py
```

---

## 🎯 First Time Usage

### 1. Sapa Chatbot
```
Kamu: Halo!
MoodMasak: Halo! Gimana mood kamu hari ini? Lagi pengen masak apa?
```

### 2. Ceritakan Mood Kamu
```
Kamu: Aku lagi sedih, pengen makan yang hangat
MoodMasak: [Memberikan rekomendasi makanan berkuah]
```

### 3. Lihat Detail Resep
```
Kamu: Soto Ayam
MoodMasak: [Menampilkan resep lengkap]
```

---

## 📝 Cheat Sheet - Perintah Cepat

| Perintah | Fungsi |
|----------|--------|
| `help` | Bantuan |
| `cuaca` | Lihat cuaca |
| `kategori` | List kategori |
| `cari [nama]` | Cari resep |
| `reset` | Reset chat |
| `exit` | Keluar |

---

## 💡 Contoh Percakapan

### Scenario 1: Mood-based
```
Kamu: Lagi capek banget
Bot: [Rekomendasi comfort food]
```

### Scenario 2: Weather-based
```
Kamu: Cuaca lagi hujan
Bot: [Rekomendasi makanan berkuah]
```

### Scenario 3: Direct Search
```
Kamu: Cari resep pedas
Bot: [List resep pedas]
```

---

## ⚠️ Troubleshooting Cepat

### Error: Module not found
```bash
pip install openai requests python-dotenv
```

### Error: API Key Invalid
- Cek file `.env`
- Pastikan format: `OPENAI_API_KEY=sk-...`
- Tidak ada spasi atau quotes

### Bot Tidak Merespons
- Cek koneksi internet
- Cek API keys valid
- Lihat file `moodmasak.log` untuk error details

---

## 🎮 Mode Tanpa API Keys

Chatbot tetap bisa jalan tanpa API keys dengan fitur terbatas:

**Yang Masih Berfungsi:**
- ✅ Rekomendasi resep berdasarkan mood (keyword-based)
- ✅ Pencarian resep
- ✅ Detail resep lengkap
- ✅ Kategori browsing

**Yang Tidak Berfungsi:**
- ❌ Respons natural dari LLM (akan fallback ke rule-based)
- ❌ Integrasi cuaca real-time (akan gunakan default)

**Cara Aktifkan Mode Ini:**
```python
# Di config.py
ENABLE_LLM = False
ENABLE_WEATHER_API = False
```

---

## 🔥 Pro Tips

1. **Ceritakan mood dengan detail** - Semakin detail, semakin akurat rekomendasi
2. **Gunakan bahasa natural** - Tidak perlu formal, chat seperti biasa
3. **Explore kategori** - Ketik `kategori` untuk lihat semua opsi
4. **Save resep favorit** - Screenshot atau copy resep yang kamu suka
5. **Eksperimen dengan mood** - Coba kombinasi mood yang berbeda

---

## 📱 Next Steps

Setelah familiar dengan basic usage:

1. 📖 Baca [README.md](README.md) untuk dokumentasi lengkap
2. 🎯 Lihat [USE_CASES.md](USE_CASES.md) untuk skenario advanced
3. ⚙️ Customize `config.py` sesuai preferensi
4. 🍳 Tambah resep sendiri di `recipe_dataset.py`

---

## 🆘 Butuh Bantuan?

- Ketik `help` di chatbot
- Baca dokumentasi lengkap di README.md
- Check log file: `moodmasak.log`

---

**Happy Cooking! 🍳👨‍🍳**

Mulai dengan percakapan sederhana dan biarkan MoodMasak membantu kamu menemukan resep yang perfect!
