# 🍳 MoodMasak Chatbot - Gemini AI Version

## 📋 Deskripsi Project

**MoodMasak** adalah chatbot berbasis AI yang membantu pengguna menemukan resep masakan berdasarkan mood, cuaca, dan preferensi mereka. Menggunakan Google Gemini AI untuk pemrosesan bahasa alami yang lebih canggih.

## 🎯 Use Case

**Personal Cooking Assistant & Mood-Based Recipe Recommender**

- Memahami mood dan kondisi emosional pengguna
- Merekomendasikan resep yang sesuai dengan mood
- Memberikan detail resep lengkap (bahan & cara masak)
- Integrasi dengan data cuaca real-time
- Memory conversation untuk konteks percakapan
- Ekstraksi resep dari file PDF

## 🤖 AI Model & Technology Stack

### AI Model
- **Google Gemini 1.5 Flash** - LLM untuk natural language understanding
- **Temperature: 0.8** - Kreativitas tinggi untuk respons natural
- **Max Tokens: 1000** - Respons yang cukup panjang dan detail

### Technology Stack
- **Python 3.8+**
- **Streamlit** - Web framework
- **Google Generative AI** - Gemini API
- **PyPDF2** - PDF processing
- **Requests** - Weather API integration
- **Python-dotenv** - Environment management

## 🎨 Parameter Kreatif

### 1. Gaya Bahasa
- **Santai & Friendly** - Seperti ngobrol dengan teman
- **Empati** - Responsif terhadap emosi user
- **Humor** - Bisa bercanda dan santai
- **Bahasa Indonesia Natural** - Tidak kaku

### 2. Domain Pengetahuan
- **Kuliner Indonesia** - 24+ resep tradisional & modern
- **Mood Psychology** - Memahami hubungan mood & makanan
- **Nutrition** - Informasi kalori & tingkat kesulitan
- **Weather Context** - Rekomendasi sesuai cuaca

### 3. Fitur Tambahan
- **Conversation Memory** - Ingat mood & preferensi user
- **Context Awareness** - Nyambung dalam percakapan
- **PDF Integration** - Ekstrak resep dari PDF
- **Weather API** - Info cuaca real-time
- **Multi-turn Conversation** - Dialog yang natural
- **Emotion Detection** - Deteksi mood dari text

## 📁 Struktur File

```
Python/
├── chatbot_gemini.py          # Core chatbot dengan Gemini AI
├── streamlit_gemini_app.py    # Streamlit web interface
├── recipe_dataset.py          # Database resep
├── pdf_recipes.py             # Resep dari PDF
├── config_gemini.py           # Konfigurasi Gemini
├── .env                       # API keys (GEMINI_API_KEY)
├── requirements_gemini.txt    # Dependencies
└── ref-simple-resep-30-hari.pdf  # File PDF resep
```

## 🚀 Cara Setup

### 1. Install Dependencies
```bash
pip install -r requirements_gemini.txt
```

### 2. Dapatkan Gemini API Key
1. Buka: https://makersuite.google.com/app/apikey
2. Klik "Create API Key"
3. Copy API key

### 3. Setup Environment
```bash
# Buat file .env
echo "GEMINI_API_KEY=your-api-key-here" > .env
```

### 4. Jalankan Aplikasi
```bash
streamlit run streamlit_gemini_app.py
```

## 🎯 Fitur Utama

### 1. Natural Language Understanding
- Memahami bahasa gaul dan casual
- Deteksi mood dari text
- Context-aware responses

### 2. Mood-Based Recommendations
- Senang → Makanan celebratory
- Sedih → Comfort food
- Lapar → Makanan mengenyangkan
- Sakit → Makanan hangat & lembut

### 3. Recipe Detail
- Bahan-bahan lengkap
- Cara memasak step-by-step
- Waktu masak & tingkat kesulitan
- Informasi kalori

### 4. PDF Integration
- Ekstrak resep dari PDF
- 12+ resep dari "30 Hari Resep Sederhana"
- Auto-load ke database

### 5. Conversation Memory
- Ingat mood user
- Context dari percakapan sebelumnya
- Multi-turn dialog

## 💡 Contoh Percakapan

```
User: Halo!
Bot: Halooo! 👋 Gimana nih hari ini? Udah makan belum?

User: Mood ku lagi sedih nih
Bot: Waduh kenapa emang? 🤗 Aku punya ide nih, kadang makan 
     yang enak bisa bikin mood lebih baik loh!
     
     Aku rekomendasiin:
     1. Soto Ayam - Hangat, comfort food
     2. Bubur Ayam - Lembut, menenangkan
     
     Mau liat detail resep yang mana?

User: Resep soto ayam dong
Bot: Oke! Ini dia resep Soto Ayam:
     
     Bahan:
     - 500g daging ayam
     - 2 liter air
     ...
     
     Cara Masak:
     1. Rebus ayam hingga empuk
     2. Tumis bumbu halus
     ...
```

## 🔧 Konfigurasi AI

### Gemini Model Parameters
```python
generation_config = {
    "temperature": 0.8,        # Kreativitas tinggi
    "top_p": 0.95,            # Nucleus sampling
    "top_k": 40,              # Top-k sampling
    "max_output_tokens": 1000, # Respons panjang
}

safety_settings = [
    {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_NONE"},
    {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_NONE"},
]
```

### System Prompt
```
Kamu adalah MoodMasak, teman ngobrol yang asik dan jago masak!
- Ramah, santai, suka bercanda
- Ngobrol natural kayak teman
- Responsif dan empati
- Jangan langsung spam resep, ngobrol dulu!
```

## 📊 Database Resep

### Built-in Recipes: 12 resep
- Nasi Goreng, Soto Ayam, Rendang, dll

### PDF Recipes: 12 resep
- Dari "30 Hari Resep Sederhana"
- Nasi Goreng Kampung, Sop Ayam Bening, dll

**Total: 24 resep**

## 🎨 UI/UX Features

### Streamlit Interface
- Clean & modern design
- Chat-like interface
- Sidebar dengan tips & contoh
- Reset conversation button
- Responsive layout

### Visual Elements
- Emoji untuk mood expression
- Color-coded messages
- Recipe cards dengan icons
- Loading animations

## 🔐 Security & Best Practices

- API key di environment variable
- .env di .gitignore
- Error handling yang proper
- Input validation
- Rate limiting awareness

## 📈 Metrics & Performance

- Response time: < 2 detik
- Context memory: 10 percakapan terakhir
- Recipe search: O(n) linear search
- PDF parsing: One-time on startup

## 🎓 Learning Points

1. **LLM Integration** - Gemini API usage
2. **Prompt Engineering** - System prompt design
3. **Context Management** - Conversation memory
4. **NLP** - Mood detection, intent recognition
5. **Web Development** - Streamlit app
6. **Data Processing** - PDF extraction
7. **API Integration** - Weather API

## 🚀 Future Enhancements

- [ ] Voice input/output
- [ ] Image generation untuk resep
- [ ] User preferences storage
- [ ] Recipe rating system
- [ ] Shopping list generator
- [ ] Nutrition calculator
- [ ] Multi-language support

## 📞 Support

Jika ada masalah:
1. Cek API key sudah benar
2. Pastikan internet connection
3. Lihat TROUBLESHOOTING.md
4. Check Gemini API quota

## 🎉 Kesimpulan

MoodMasak adalah chatbot yang:
- ✅ Menggunakan Gemini AI (LLM)
- ✅ Natural language processing
- ✅ Mood-based recommendations
- ✅ PDF integration
- ✅ Conversation memory
- ✅ Web interface (Streamlit)
- ✅ Gaya bahasa santai & friendly
- ✅ Domain kuliner Indonesia

**Siap digunakan untuk tugas AI Chatbot! 🚀**
