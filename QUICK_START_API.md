# ⚡ Quick Start - Setup API Key

Panduan super cepat untuk setup API key dalam 5 menit!

## 🚀 Cara Tercepat

### Opsi 1: Pakai Script Setup (Recommended)

```bash
python setup_env.py
```

Script akan:
1. ✅ Tanya API key OpenAI
2. ✅ Tanya API key Weather (opsional)
3. ✅ Buat file `.env` otomatis
4. ✅ Test API keys
5. ✅ Siap digunakan!

### Opsi 2: Manual (Copy-Paste)

1. **Copy file template:**
   ```bash
   copy .env.example .env
   ```

2. **Edit file `.env`** dengan Notepad:
   ```
   OPENAI_API_KEY=sk-proj-paste-key-anda-disini
   WEATHER_API_KEY=paste-key-anda-disini
   ```

3. **Save dan restart Streamlit**

---

## 🔑 Dapatkan API Key

### OpenAI (5 Menit)

1. **Daftar:** https://platform.openai.com/signup
2. **Login:** https://platform.openai.com/
3. **Klik:** API keys (sidebar kiri)
4. **Klik:** "Create new secret key"
5. **Copy:** Key yang muncul (format: `sk-proj-xxxxx`)
6. **Paste:** Ke file `.env`

**Gratis:** $5 credit untuk akun baru (cukup untuk 2000+ percakapan)

### Weather (5 Menit) - Opsional

1. **Daftar:** https://openweathermap.org/api
2. **Login:** https://home.openweathermap.org/
3. **Copy:** API key yang sudah ada (32 karakter)
4. **Paste:** Ke file `.env`
5. **Tunggu:** 10-15 menit untuk aktif

**Gratis:** 1000 request/hari (lebih dari cukup!)

---

## ✅ Test Setup

```bash
# Test API keys
python test_api_keys.py

# Jalankan chatbot
streamlit run streamlit_app.py
```

**Test di chatbot:**
- Ketik: "Halo" → Harus dapat response dari GPT
- Ketik: "cuaca" → Harus dapat info cuaca Jakarta

---

## 🎯 Hasil yang Diharapkan

### ✅ Dengan API Key (Recommended)
```
User: "Halo"
Bot: "Halooo! 👋 Gimana nih hari ini? Udah makan belum?"
     (Response dari GPT - lebih natural dan bervariasi)

User: "cuaca"
Bot: "Cuaca di Jakarta sekarang: Cerah, 28.5°C"
     (Data real-time dari Weather API)
```

### ⚠️ Tanpa API Key (Fallback Mode)
```
User: "Halo"
Bot: "Halooo! 👋 Gimana nih hari ini? Udah makan belum?"
     (Response dari rule-based - tetap conversational!)

User: "cuaca"
Bot: "Maaf, fitur cuaca belum tersedia."
```

**Catatan:** Chatbot tetap berfungsi tanpa API key!

---

## 🐛 Troubleshooting Cepat

### Error: "Invalid API Key"
- ✅ Cek format key benar (sk-proj-xxxxx)
- ✅ Tidak ada spasi di awal/akhir
- ✅ Regenerate key di OpenAI dashboard

### Error: "Insufficient Credits"
- ✅ Cek credit: https://platform.openai.com/account/usage
- ✅ Top up jika habis
- ✅ Atau gunakan fallback mode

### Weather Tidak Jalan
- ✅ Tunggu 10-15 menit setelah daftar
- ✅ Cek key di: https://home.openweathermap.org/api_keys
- ✅ Pastikan 32 karakter

---

## 📁 Struktur File

```
Python/
├── .env                 ← File API keys (JANGAN di-commit!)
├── .env.example         ← Template
├── setup_env.py         ← Script setup otomatis
├── test_api_keys.py     ← Script test
├── streamlit_app.py     ← Main app
└── SETUP_API_KEY.md     ← Panduan lengkap
```

---

## 💡 Tips

1. **Jangan share API key** ke siapa pun
2. **Jangan commit `.env`** ke Git (sudah di-ignore)
3. **Regenerate key** jika bocor
4. **Monitor usage** di OpenAI dashboard
5. **Fallback mode** tetap bagus jika tidak mau pakai API

---

## 🎁 Bonus

### Tanpa API Key Tetap Oke!

Chatbot sudah punya:
- ✅ 20+ conversational responses
- ✅ Rule-based yang natural
- ✅ 24 resep tersedia
- ✅ Rekomendasi berdasarkan mood
- ✅ Empati dan bercanda

**API key hanya membuat chatbot lebih pintar, tapi tidak wajib!**

---

## 📞 Butuh Bantuan?

**File dokumentasi:**
- `SETUP_API_KEY.md` - Panduan lengkap
- `TROUBLESHOOTING.md` - Solusi masalah
- `README.md` - Overview project

**Link penting:**
- OpenAI: https://platform.openai.com/
- Weather: https://openweathermap.org/

---

**Selamat mencoba! 🚀**

Total waktu setup: **5-10 menit**
