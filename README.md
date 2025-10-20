# 🍳 MoodMasak Chatbot

**MoodMasak** adalah chatbot berbasis AI yang membantu Anda menemukan resep masakan Indonesia berdasarkan mood dan kondisi cuaca. Menggunakan teknologi LLM (Large Language Model) dan integrasi API cuaca real-time untuk memberikan rekomendasi yang personal dan relevan.

## ✨ Fitur Utama

- 🤖 **AI Natural Language Processing**: Memahami bahasa natural Indonesia menggunakan OpenAI GPT
- 🌤️ **Integrasi Cuaca Real-time**: Merekomendasikan resep berdasarkan kondisi cuaca terkini
- 🇮🇩 **Database Resep Lokal**: 12+ resep makanan Indonesia lengkap dengan bahan dan cara memasak
- 😊 **Mood-Based Recommendations**: Analisis mood untuk rekomendasi yang sesuai dengan perasaan Anda
- 💬 **Conversational Interface**: Percakapan natural dengan history management
- 📊 **Informasi Lengkap**: Kalori, waktu masak, tingkat kesulitan setiap resep

## 🎯 Use Case

### 1. Rekomendasi Berdasarkan Mood
```
User: "Aku lagi sedih, pengen makan yang hangat"
Bot: Merekomendasikan Soto Ayam, Bubur Ayam, atau Bakso
```

### 2. Pertimbangan Cuaca
```
User: "Cuaca lagi hujan, masak apa ya?"
Bot: Merekomendasikan makanan berkuah seperti Rawon atau Soto
```

### 3. Detail Resep
```
User: "Gimana cara masak rendang?"
Bot: Menampilkan bahan-bahan dan langkah memasak lengkap
```

### 4. Pencarian Resep
```
User: "Cari resep pedas"
Bot: Menampilkan Ayam Geprek, Pecel Lele, dll
```

## 📋 Prasyarat

- Python 3.8 atau lebih tinggi
- API Key OpenAI (untuk fitur LLM)
- API Key OpenWeatherMap (untuk fitur cuaca)

## 🚀 Instalasi

### 1. Clone atau Download Repository

```bash
git clone <repository-url>
cd moodmasak-chatbot
```

### 2. Buat Virtual Environment (Opsional tapi Direkomendasikan)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables

Copy file `.env.example` menjadi `.env`:

```bash
# Windows
copy .env.example .env

# Linux/Mac
cp .env.example .env
```

Edit file `.env` dan isi dengan API keys Anda:

```env
OPENAI_API_KEY=sk-your-openai-api-key-here
WEATHER_API_KEY=your-weather-api-key-here
```

#### Cara Mendapatkan API Keys:

**OpenAI API Key:**
1. Kunjungi https://platform.openai.com/api-keys
2. Login atau buat akun
3. Klik "Create new secret key"
4. Copy dan paste ke file `.env`

**OpenWeatherMap API Key:**
1. Kunjungi https://openweathermap.org/api
2. Daftar akun gratis
3. Dapatkan API key dari dashboard
4. Copy dan paste ke file `.env`

## 🎮 Cara Menggunakan

### Menjalankan Chatbot

```bash
python chatbot.py
```

### Perintah yang Tersedia

#### Perintah Umum:
- `help` - Menampilkan pesan bantuan
- `exit` atau `quit` - Keluar dari chatbot
- `clear` - Membersihkan layar
- `reset` - Reset percakapan

#### Perintah Resep:
- `cuaca` - Lihat cuaca saat ini
- `kategori` - Lihat semua kategori resep
- `cari [nama]` - Cari resep berdasarkan nama

#### Contoh Percakapan Natural:
```
Kamu: Halo!
MoodMasak: Halo! Gimana mood kamu hari ini? Lagi pengen masak apa?

Kamu: Aku lagi capek banget, pengen makan yang hangat
MoodMasak: [Merekomendasikan Soto Ayam, Bubur Ayam, Bakso]

Kamu: Soto Ayam
MoodMasak: [Menampilkan detail resep lengkap]
```

## ⚙️ Konfigurasi Parameter

File `config.py` berisi semua parameter yang dapat dikonfigurasi:

### LLM Configuration
```python
OPENAI_MODEL = "gpt-3.5-turbo"  # Model yang digunakan
OPENAI_TEMPERATURE = 0.7        # Kreativitas (0.0-1.0)
OPENAI_MAX_TOKENS = 500         # Panjang respons maksimal
```

### Weather Configuration
```python
DEFAULT_CITY = "Jakarta"        # Kota default
WEATHER_CACHE_DURATION = 1800   # Cache duration (detik)
WEATHER_UNITS = "metric"        # Satuan suhu (Celsius)
```

### Chatbot Parameters
```python
MAX_CONVERSATION_HISTORY = 10   # Jumlah history percakapan
CONVERSATION_TIMEOUT = 1800     # Timeout conversation (detik)
MIN_RECIPE_RECOMMENDATIONS = 2  # Min rekomendasi
MAX_RECIPE_RECOMMENDATIONS = 3  # Max rekomendasi
```

### Feature Flags
```python
ENABLE_WEATHER_API = True       # Aktifkan integrasi cuaca
ENABLE_LLM = True              # Aktifkan LLM
ENABLE_LOGGING = True          # Aktifkan logging
ENABLE_CONVERSATION_HISTORY = True  # Simpan history
```

## 📁 Struktur Project

```
moodmasak-chatbot/
│
├── chatbot.py              # Main chatbot application
├── config.py               # Configuration & parameters
├── recipe_dataset.py       # Database resep makanan
├── requirements.txt        # Python dependencies
├── .env.example           # Template environment variables
├── .gitignore             # Git ignore file
├── README.md              # Dokumentasi (file ini)
└── moodmasak.log          # Log file (generated)
```

## 🗃️ Database Resep

Dataset berisi 12 resep makanan Indonesia:

1. **Soto Ayam** - Berkuah, hangat, comfort food
2. **Nasi Goreng Spesial** - Cepat, praktis, mengenyangkan
3. **Gado-Gado** - Sehat, segar, sayuran
4. **Rendang Daging** - Istimewa, tradisional, kaya rasa
5. **Es Cendol** - Dingin, manis, menyegarkan
6. **Bakso Sapi** - Hangat, berkuah, favorit
7. **Pecel Lele** - Goreng, pedas, renyah
8. **Sayur Asem** - Sehat, segar, asam
9. **Ayam Geprek** - Pedas, renyah, viral
10. **Bubur Ayam** - Lembut, hangat, sarapan
11. **Sate Ayam** - Bakar, manis, street food
12. **Rawon** - Berkuah, khas, Jawa Timur

Setiap resep memiliki:
- Nama dan kategori
- Bahan-bahan lengkap
- Cara memasak step-by-step
- Waktu masak dan tingkat kesulitan
- Informasi kalori
- Tags mood dan cuaca yang cocok

## 🔧 Troubleshooting

### Error: "OpenAI library tidak ditemukan"
```bash
pip install openai
```

### Error: "Requests library tidak ditemukan"
```bash
pip install requests
```

### Error: API Key Invalid
- Pastikan API key sudah benar di file `.env`
- Cek apakah API key masih aktif
- Untuk OpenAI, pastikan ada credit/balance

### Fitur Cuaca Tidak Bekerja
- Cek koneksi internet
- Pastikan WEATHER_API_KEY sudah diset
- Coba ganti `DEFAULT_CITY` di `config.py`

### LLM Tidak Merespons
- Cek OPENAI_API_KEY
- Pastikan ada credit di akun OpenAI
- Chatbot akan fallback ke mode rule-based jika LLM tidak tersedia

## 🎨 Customization

### Menambah Resep Baru

Edit file `recipe_dataset.py` dan tambahkan resep baru ke `RECIPE_DATABASE`:

```python
{
    "id": 13,
    "nama": "Nama Resep",
    "kategori": "Kategori",
    "mood": ["mood1", "mood2"],
    "cuaca": ["cuaca1", "cuaca2"],
    "bahan": ["bahan1", "bahan2"],
    "cara_masak": ["step1", "step2"],
    "waktu_masak": "30 menit",
    "tingkat_kesulitan": "Mudah",
    "kalori": 300,
    "tags": ["tag1", "tag2"]
}
```

### Menambah Mood Keywords

Edit file `config.py` di bagian `MOOD_KEYWORDS`:

```python
MOOD_KEYWORDS = {
    "mood_baru": ["keyword1", "keyword2", "keyword3"],
    # ... mood lainnya
}
```

### Mengubah System Prompt

Edit `SYSTEM_PROMPT` di `config.py` untuk mengubah kepribadian chatbot.

## 📊 Logging

Log disimpan di file `moodmasak.log` dengan format:

```
2024-01-01 10:00:00 - __main__ - INFO - Weather data fetched for Jakarta
2024-01-01 10:00:05 - __main__ - INFO - Conversation reset
```

Untuk disable logging, set `ENABLE_LOGGING = False` di `config.py`.

## 🤝 Contributing

Kontribusi sangat diterima! Silakan:

1. Fork repository
2. Buat branch baru (`git checkout -b feature/AmazingFeature`)
3. Commit perubahan (`git commit -m 'Add some AmazingFeature'`)
4. Push ke branch (`git push origin feature/AmazingFeature`)
5. Buat Pull Request

## 📝 License

Project ini dibuat untuk tujuan edukasi dan pembelajaran.

## 👨‍💻 Author

Dibuat dengan ❤️ untuk membantu menemukan inspirasi masakan sesuai mood dan cuaca.

## 🙏 Acknowledgments

- OpenAI untuk GPT API
- OpenWeatherMap untuk Weather API
- Komunitas Python Indonesia

## 📞 Support

Jika ada pertanyaan atau masalah, silakan buat issue di repository ini.

---

**Selamat Memasak! 🍳👨‍🍳**
