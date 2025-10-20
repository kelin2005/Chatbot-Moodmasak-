# 🔑 Panduan Setup API Key

Panduan lengkap untuk mendapatkan dan setup API key OpenAI dan Weather API.

## 🎯 Mengapa Perlu API Key?

**Dengan API Key:**
- ✅ Chatbot lebih pintar dan natural (menggunakan GPT)
- ✅ Bisa ngobrol lebih kompleks dan kontekstual
- ✅ Response lebih bervariasi dan personal
- ✅ Bisa cek cuaca real-time

**Tanpa API Key (Fallback Mode):**
- ✅ Tetap bisa ngobrol (rule-based)
- ✅ Tetap bisa kasih rekomendasi resep
- ⚠️ Response lebih terbatas
- ⚠️ Tidak bisa cek cuaca real-time

## 📋 Langkah-Langkah Setup

### 1️⃣ Dapatkan OpenAI API Key (Untuk Chatbot Pintar)

#### Step 1: Buat Akun OpenAI
1. Buka: https://platform.openai.com/signup
2. Daftar dengan email atau Google account
3. Verifikasi email Anda

#### Step 2: Dapatkan API Key
1. Login ke: https://platform.openai.com/
2. Klik profil Anda (pojok kanan atas)
3. Pilih **"API keys"**
4. Klik **"Create new secret key"**
5. Beri nama (contoh: "MoodMasak Chatbot")
6. **COPY dan SIMPAN** key yang muncul (hanya muncul sekali!)
7. Format key: `sk-proj-xxxxxxxxxxxxxxxxxxxxx`

#### Step 3: Top Up Credit (Opsional)
- OpenAI memberikan **$5 free credit** untuk akun baru
- Cukup untuk ~1000-2000 percakapan
- Jika habis, bisa top up mulai dari $5
- Harga: ~$0.002 per percakapan (sangat murah!)

**Link:** https://platform.openai.com/account/billing

---

### 2️⃣ Dapatkan Weather API Key (Untuk Fitur Cuaca)

#### Step 1: Buat Akun OpenWeatherMap
1. Buka: https://openweathermap.org/api
2. Klik **"Sign Up"** atau **"Get API Key"**
3. Daftar dengan email
4. Verifikasi email

#### Step 2: Dapatkan API Key
1. Login ke: https://home.openweathermap.org/api_keys
2. API key sudah otomatis dibuat (nama: "Default")
3. **COPY** API key yang ada
4. Format key: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (32 karakter)

#### Step 3: Aktifkan API Key
- ⏰ API key butuh waktu **10-15 menit** untuk aktif
- Gratis untuk 1000 request/hari (lebih dari cukup!)

**Link:** https://openweathermap.org/price (pilih Free tier)

---

## 🔧 Setup di Project

### Cara 1: Buat File .env (Recommended)

1. **Buat file `.env`** di folder project:
   ```
   c:\Users\acer\Documents\Python\.env
   ```

2. **Copy isi dari `.env.example`:**
   ```bash
   # Windows Command Prompt
   copy .env.example .env
   ```

3. **Edit file `.env`** dengan text editor:
   ```env
   # OpenAI API Key
   OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxx
   
   # Weather API Key
   WEATHER_API_KEY=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
   ```

4. **Ganti dengan API key Anda yang asli!**

5. **Save file**

### Cara 2: Edit Langsung di Code (Tidak Recommended)

Edit `config.py`:
```python
# Line 15-16
OPENAI_API_KEY = "sk-proj-xxxxxxxxxxxxxxxxxxxxx"  # Ganti dengan key Anda
WEATHER_API_KEY = "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"  # Ganti dengan key Anda
```

⚠️ **Jangan share code dengan API key di dalamnya!**

---

## ✅ Verifikasi Setup

### Test API Key

Jalankan script test:
```bash
python test_api_keys.py
```

Atau manual test:

```python
# Test OpenAI
from config import OPENAI_API_KEY
print(f"OpenAI Key: {OPENAI_API_KEY[:10]}...")

# Test Weather
from config import WEATHER_API_KEY
print(f"Weather Key: {WEATHER_API_KEY[:10]}...")
```

### Test Chatbot

```bash
# Jalankan Streamlit
streamlit run streamlit_app.py
```

Coba chat:
- "Halo" → Harus dapat response natural dari GPT
- "Cuaca" → Harus dapat info cuaca real-time

---

## 🔒 Keamanan API Key

### ✅ DO:
- Simpan di file `.env`
- Tambahkan `.env` ke `.gitignore`
- Jangan share API key ke orang lain
- Regenerate key jika bocor

### ❌ DON'T:
- Jangan commit `.env` ke Git
- Jangan hardcode di code
- Jangan share screenshot dengan API key
- Jangan upload ke public repository

### File `.gitignore` (Sudah Ada)
```
.env
*.env
```

---

## 💰 Biaya & Limit

### OpenAI API
| Tier | Credit | Harga per 1K tokens |
|------|--------|---------------------|
| Free Trial | $5 | $0.002 |
| Pay as you go | Top up | $0.002 |

**Estimasi:**
- 1 percakapan = ~500 tokens
- $5 = ~2500 percakapan
- Sangat murah untuk personal use!

### Weather API
| Plan | Request/hari | Harga |
|------|--------------|-------|
| Free | 1,000 | $0 |
| Startup | 100,000 | $40/bulan |

**Free tier lebih dari cukup!**

---

## 🐛 Troubleshooting

### Error: "Invalid API Key"

**OpenAI:**
```
Error code: 401 - Invalid API key
```

**Solusi:**
1. Cek API key di `.env` sudah benar
2. Pastikan format: `sk-proj-xxxxx` atau `sk-xxxxx`
3. Cek di https://platform.openai.com/api-keys
4. Regenerate key jika perlu

**Weather:**
```
401 Client Error: Unauthorized
```

**Solusi:**
1. Tunggu 10-15 menit setelah buat key
2. Cek key di https://home.openweathermap.org/api_keys
3. Pastikan 32 karakter

### Error: "Insufficient Credits"

```
Error code: 429 - You exceeded your current quota
```

**Solusi:**
1. Cek credit di https://platform.openai.com/account/usage
2. Top up credit jika habis
3. Atau gunakan fallback mode (tanpa API key)

### File .env Tidak Terbaca

**Solusi:**
1. Pastikan file bernama `.env` (dengan titik di depan)
2. Pastikan di folder yang sama dengan `chatbot.py`
3. Restart aplikasi setelah edit `.env`

---

## 🎁 Alternatif Gratis

### Jika Tidak Mau Pakai API Key

Chatbot tetap berfungsi dengan **Fallback Mode**:
- ✅ Rule-based responses (sudah conversational!)
- ✅ Rekomendasi resep berdasarkan mood
- ✅ 24 resep tersedia
- ⚠️ Tidak bisa cek cuaca real-time
- ⚠️ Response lebih terbatas

**Cara aktifkan:**
Edit `config.py`:
```python
ENABLE_LLM = False  # Matikan OpenAI
ENABLE_WEATHER_API = False  # Matikan Weather API
```

---

## 📝 Template File .env

Copy dan paste ke file `.env` Anda:

```env
# MoodMasak Chatbot - Environment Variables

# OpenAI API Key (Required for smart chatbot)
# Get from: https://platform.openai.com/api-keys
OPENAI_API_KEY=sk-proj-paste-your-key-here

# OpenWeatherMap API Key (Required for weather features)
# Get from: https://openweathermap.org/api
WEATHER_API_KEY=paste-your-32-character-key-here

# Optional: Default city for weather
DEFAULT_CITY=Jakarta
```

---

## 🚀 Quick Start

### Langkah Cepat (5 Menit):

1. **Daftar OpenAI**: https://platform.openai.com/signup
2. **Dapatkan API key**: https://platform.openai.com/api-keys
3. **Buat file `.env`**: Copy dari `.env.example`
4. **Paste API key** ke `.env`
5. **Jalankan**: `streamlit run streamlit_app.py`
6. **Test**: Chat "Halo" dan lihat response!

### Opsional (Weather):

1. **Daftar OpenWeatherMap**: https://openweathermap.org/api
2. **Copy API key**: https://home.openweathermap.org/api_keys
3. **Paste ke `.env`**
4. **Tunggu 10 menit**
5. **Test**: Chat "cuaca"

---

## ✅ Checklist Setup

- [ ] Buat akun OpenAI
- [ ] Dapatkan OpenAI API key
- [ ] Buat file `.env`
- [ ] Paste OpenAI key ke `.env`
- [ ] (Opsional) Daftar OpenWeatherMap
- [ ] (Opsional) Dapatkan Weather API key
- [ ] (Opsional) Paste Weather key ke `.env`
- [ ] Restart Streamlit
- [ ] Test chatbot

---

## 📞 Bantuan

**Jika ada masalah:**
1. Cek file `TROUBLESHOOTING.md`
2. Lihat log error di console
3. Pastikan API key format benar
4. Coba regenerate API key

**Link Penting:**
- OpenAI Dashboard: https://platform.openai.com/
- OpenAI API Keys: https://platform.openai.com/api-keys
- OpenAI Usage: https://platform.openai.com/account/usage
- Weather API: https://home.openweathermap.org/api_keys

---

**Selamat mencoba! 🎉**

Jika sudah setup API key, chatbot akan jauh lebih pintar dan natural!
