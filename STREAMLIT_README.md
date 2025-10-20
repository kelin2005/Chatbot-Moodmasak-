# 🍳 MoodMasak Chatbot - Streamlit Version

Aplikasi web chatbot sederhana menggunakan **Streamlit** - hanya Python, tanpa HTML/CSS!

## 🚀 Cara Menjalankan

### 1. Install Streamlit (sudah terinstall)
```bash
pip install streamlit
```

### 2. Jalankan Aplikasi
```bash
streamlit run streamlit_app.py
```

### 3. Buka di Browser
Aplikasi akan otomatis terbuka di browser:
```
http://localhost:8501
```

## ✨ Keunggulan Streamlit

✅ **Hanya Python** - Tidak perlu HTML/CSS/JavaScript  
✅ **Sangat Sederhana** - Hanya 1 file Python (~100 baris)  
✅ **Auto-reload** - Otomatis refresh saat edit code  
✅ **Built-in UI** - Chat interface sudah tersedia  
✅ **Responsive** - Otomatis mobile-friendly  

## 📁 File yang Dibutuhkan

```
Python/
├── streamlit_app.py         # File utama Streamlit (BARU!)
├── chatbot.py               # Logic chatbot (sudah ada)
├── config.py                # Konfigurasi (sudah ada)
└── recipe_dataset.py        # Database resep (sudah ada)
```

## 💬 Fitur

- ✅ Chat interface yang clean
- ✅ Riwayat percakapan
- ✅ Tombol reset
- ✅ Sidebar dengan tips & contoh
- ✅ Quick action buttons
- ✅ Emoji support
- ✅ Markdown formatting

## 🎨 Kustomisasi

Edit `streamlit_app.py` untuk mengubah:
- Judul dan icon halaman
- Warna tema (via `.streamlit/config.toml`)
- Layout dan konten sidebar
- Pesan selamat datang

### Contoh Ubah Tema
Buat file `.streamlit/config.toml`:
```toml
[theme]
primaryColor = "#4CAF50"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#262730"
font = "sans serif"
```

## 📊 Perbandingan dengan Flask

| Fitur | Streamlit | Flask |
|-------|-----------|-------|
| Kode | 1 file Python | 4 files (HTML/CSS/JS/Python) |
| Baris kode | ~100 | ~400+ |
| Setup | Sangat mudah | Perlu template/static |
| UI Components | Built-in | Manual |
| Learning curve | Sangat mudah | Sedang |

## 🔧 Perintah Berguna

```bash
# Jalankan app
streamlit run streamlit_app.py

# Jalankan dengan port custom
streamlit run streamlit_app.py --server.port 8080

# Jalankan tanpa auto-open browser
streamlit run streamlit_app.py --server.headless true

# Clear cache
streamlit cache clear
```

## 📱 Deployment

### Deploy ke Streamlit Cloud (GRATIS!)
1. Push code ke GitHub
2. Buka [streamlit.io/cloud](https://streamlit.io/cloud)
3. Connect repository
4. Deploy!

### Deploy ke Heroku
```bash
# Buat Procfile
echo "web: streamlit run streamlit_app.py --server.port $PORT" > Procfile

# Deploy
git push heroku main
```

## 💡 Tips

- **Session State**: Streamlit menyimpan state per user
- **Cache**: Gunakan `@st.cache_data` untuk data yang jarang berubah
- **Rerun**: App otomatis rerun saat ada interaksi
- **Sidebar**: Gunakan `st.sidebar` untuk menu tambahan

## 🐛 Troubleshooting

### Port sudah digunakan
```bash
streamlit run streamlit_app.py --server.port 8502
```

### App tidak reload otomatis
Pastikan `runOnSave = true` di config

### Error import module
```bash
pip install -r requirements.txt
```

## 📚 Dokumentasi

- [Streamlit Docs](https://docs.streamlit.io)
- [Chat Elements](https://docs.streamlit.io/library/api-reference/chat)
- [Session State](https://docs.streamlit.io/library/api-reference/session-state)

## 🎉 Kesimpulan

Streamlit adalah pilihan terbaik untuk membuat web app chatbot dengan Python karena:
- ✅ Sangat sederhana dan cepat
- ✅ Tidak perlu belajar HTML/CSS/JavaScript
- ✅ UI yang modern dan responsive
- ✅ Deployment gratis ke Streamlit Cloud
- ✅ Perfect untuk prototype dan demo

---

**Selamat mencoba! 🚀**

Untuk pertanyaan atau masalah, lihat dokumentasi Streamlit atau buka issue.
