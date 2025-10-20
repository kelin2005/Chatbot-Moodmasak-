# 📖 MoodMasak Chatbot - Use Cases & Skenario Penggunaan

## 🎯 Overview

Dokumen ini menjelaskan berbagai use case dan skenario penggunaan MoodMasak Chatbot dalam kehidupan sehari-hari.

---

## Use Case 1: Rekomendasi Berdasarkan Mood Sedih

**Skenario:** Pengguna merasa sedih dan ingin makanan yang menghibur (comfort food)

**Flow:**
```
User: "Aku lagi sedih nih, pengen makan yang bikin nyaman"

Bot: [Analisis mood: sedih, comfort]
     [Cek cuaca: Jakarta, 28°C, Berawan]
     [Rekomendasi: Soto Ayam, Bubur Ayam, Bakso]

Bot: "Wah, lagi sedih ya? Aku punya beberapa rekomendasi makanan hangat yang bisa bikin mood kamu lebih baik:
     
     1. Soto Ayam - Berkuah hangat, comfort food
     2. Bubur Ayam - Lembut dan menenangkan
     3. Bakso Sapi - Kuah gurih yang menghangatkan
     
     Mau lihat resep yang mana?"

User: "Soto Ayam"

Bot: [Menampilkan detail lengkap resep Soto Ayam]
```

**Expected Output:**
- Deteksi mood: ✅ Sedih
- Rekomendasi relevan: ✅ Makanan berkuah hangat
- Detail resep: ✅ Lengkap dengan bahan dan cara masak

---

## Use Case 2: Pertimbangan Cuaca Hujan

**Skenario:** Cuaca sedang hujan, pengguna bingung mau masak apa

**Flow:**
```
User: "Cuaca lagi hujan deras, masak apa ya yang cocok?"

Bot: [Analisis: preferensi cuaca = hujan]
     [Cek cuaca real-time: Jakarta, 24°C, Hujan]
     [Rekomendasi berdasarkan cuaca hujan]

Bot: "Wah, lagi hujan ya di Jakarta (24°C). Perfect time untuk masak yang hangat-hangat!
     
     Aku rekomendasikan:
     1. Soto Ayam - Kuah hangat yang pas banget buat cuaca hujan
     2. Rawon - Kuah hitam yang kaya rasa
     3. Bakso - Comfort food favorit saat hujan
     
     Gimana, tertarik yang mana?"

User: "Rawon kayaknya enak, tapi susah gak sih?"

Bot: "Rawon memang butuh waktu sekitar 90 menit dan tingkat kesulitannya sedang. 
     Tapi hasilnya worth it banget! Mau aku kasih resep lengkapnya?"
```

**Expected Output:**
- Integrasi cuaca: ✅ Real-time weather data
- Rekomendasi sesuai: ✅ Makanan berkuah untuk hujan
- Informasi detail: ✅ Waktu dan tingkat kesulitan

---

## Use Case 3: Mood Energik & Cuaca Panas

**Skenario:** Pengguna merasa energik di cuaca panas, ingin makanan yang segar

**Flow:**
```
User: "Hari ini aku lagi semangat banget! Cuaca panas, pengen makan yang segar"

Bot: [Analisis mood: energik, segar]
     [Cek cuaca: 32°C, Cerah, Panas]
     [Rekomendasi: makanan segar]

Bot: "Wah, semangat banget! Di cuaca panas 32°C gini, aku rekomendasikan:
     
     1. Gado-Gado - Sayuran segar dengan bumbu kacang
     2. Sayur Asem - Asam segar yang menyegarkan
     3. Es Cendol - Dessert dingin yang perfect!
     
     Semuanya cocok buat boost energi kamu!"
```

**Expected Output:**
- Multi-mood detection: ✅ Energik + Segar
- Cuaca consideration: ✅ Panas
- Varied recommendations: ✅ Makanan dan minuman

---

## Use Case 4: Pencarian Resep Spesifik

**Skenario:** Pengguna ingin mencari resep tertentu

**Flow:**
```
User: "Cari resep pedas"

Bot: [Search function: keyword = "pedas"]
     [Results: Ayam Geprek, Pecel Lele, dll]

Bot: "🔍 Hasil Pencarian untuk 'pedas':
     
     • Ayam Geprek (Ayam) - 30 menit, Mudah, 420 kkal
     • Pecel Lele (Ikan) - 45 menit, Mudah, 320 kkal
     
     Mau detail resep yang mana?"

User: "Ayam Geprek"

Bot: [Menampilkan resep lengkap Ayam Geprek]
```

**Expected Output:**
- Search functionality: ✅ Keyword matching
- Multiple results: ✅ Sorted by relevance
- Quick access: ✅ Direct recipe details

---

## Use Case 5: Kondisi Sakit/Tidak Enak Badan

**Skenario:** Pengguna sedang sakit, butuh makanan yang mudah dicerna

**Flow:**
```
User: "Aku lagi kurang enak badan, demam dikit. Masak apa ya yang gampang dicerna?"

Bot: [Analisis mood: sakit, lelah]
     [Rekomendasi: makanan lembut, mudah dicerna]

Bot: "Oh no, semoga cepat sembuh ya! Untuk kondisi kamu sekarang, aku rekomendasikan:
     
     1. Bubur Ayam - Lembut, mudah dicerna, menghangatkan
     2. Soto Ayam - Kuah hangat yang menenangkan
     
     Keduanya mudah dibuat dan bagus buat pemulihan. Mau resep yang mana?"

User: "Bubur Ayam aja deh"

Bot: [Detail resep Bubur Ayam dengan tips untuk orang sakit]
```

**Expected Output:**
- Health consideration: ✅ Makanan untuk sakit
- Simplified recipes: ✅ Mudah dibuat
- Caring tone: ✅ Empati dalam respons

---

## Use Case 6: Buru-Buru/Tidak Ada Waktu

**Skenario:** Pengguna lapar tapi tidak punya banyak waktu

**Flow:**
```
User: "Lapar banget tapi cuma ada waktu 20 menit, bisa masak apa?"

Bot: [Analisis: lapar, buru-buru, time constraint]
     [Filter: waktu masak ≤ 20 menit]

Bot: "Oke, quick meal coming up! Dalam 20 menit kamu bisa masak:
     
     1. Nasi Goreng Spesial - 20 menit, praktis, mengenyangkan
     
     Cepat, enak, dan pasti bikin kenyang!"

User: "Perfect! Gimana caranya?"

Bot: [Resep step-by-step Nasi Goreng]
```

**Expected Output:**
- Time filtering: ✅ ≤ 20 menit
- Quick recipes: ✅ Praktis dan cepat
- Efficiency: ✅ Langsung ke solusi

---

## Use Case 7: Acara Spesial/Perayaan

**Skenario:** Pengguna ingin masak untuk acara spesial

**Flow:**
```
User: "Besok ada tamu penting, mau masak yang istimewa. Ada saran?"

Bot: [Analisis mood: spesial, perayaan, berkumpul]
     [Rekomendasi: premium recipes]

Bot: "Wah, ada tamu spesial! Aku rekomendasikan yang istimewa:
     
     1. Rendang Daging - Premium, kaya rasa, tradisional Indonesia
     2. Sate Ayam - Favorit untuk gathering
     
     Rendang memang butuh waktu 3-4 jam, tapi hasilnya pasti wow!"

User: "Rendang boleh juga! Tapi susah gak?"

Bot: "Rendang tingkat kesulitannya memang 'Sulit', tapi aku akan kasih 
     step-by-step yang detail. Kuncinya sabar dan masak dengan api kecil.
     Mau lihat resep lengkapnya?"
```

**Expected Output:**
- Occasion detection: ✅ Acara spesial
- Premium recommendations: ✅ Rendang, Sate
- Honest difficulty: ✅ Transparant tentang kesulitan

---

## Use Case 8: Diet/Healthy Lifestyle

**Skenario:** Pengguna sedang diet, ingin makanan sehat

**Flow:**
```
User: "Lagi diet nih, ada rekomendasi makanan yang sehat dan rendah kalori?"

Bot: [Analisis mood: sehat, diet]
     [Filter: kalori rendah, sayuran]

Bot: "Great choice untuk hidup sehat! Aku punya beberapa opsi:
     
     1. Gado-Gado - 380 kkal, sayuran segar, bergizi
     2. Sayur Asem - 180 kkal, rendah kalori, segar
     
     Keduanya kaya serat dan nutrisi!"

User: "Sayur Asem kayaknya cocok"

Bot: [Resep Sayur Asem + info nutrisi]
```

**Expected Output:**
- Health focus: ✅ Makanan sehat
- Calorie info: ✅ Informasi kalori jelas
- Nutritional value: ✅ Penjelasan nutrisi

---

## Use Case 9: Eksplorasi Kategori

**Skenario:** Pengguna ingin explore berbagai kategori makanan

**Flow:**
```
User: "Kategori"

Bot: "📚 Kategori Resep:
     • Berkuah
     • Nasi
     • Sayuran
     • Daging
     • Minuman
     • Ikan
     • Ayam
     • Bubur
     
     Mau explore kategori yang mana?"

User: "Ikan"

Bot: [List resep kategori Ikan]
     "Resep Ikan yang tersedia:
     • Pecel Lele - Goreng, pedas, renyah"
```

**Expected Output:**
- Category browsing: ✅ Semua kategori
- Easy navigation: ✅ User-friendly
- Organized data: ✅ Terstruktur

---

## Use Case 10: Conversational & Context Aware

**Skenario:** Percakapan natural dengan context awareness

**Flow:**
```
User: "Halo!"

Bot: "Halo! Gimana mood kamu hari ini? Lagi pengen masak apa?"

User: "Lagi bingung sih, cuaca mendung gini"

Bot: [Context: cuaca mendung, mood uncertain]
     "Cuaca mendung gini enak masak yang hangat-hangat. 
     Kamu lagi pengen yang berkuah atau yang lain?"

User: "Berkuah boleh"

Bot: [Context maintained: berkuah + cuaca mendung]
     "Perfect! Untuk cuaca mendung, aku rekomendasikan:
     1. Soto Ayam
     2. Bakso
     3. Rawon
     
     Semuanya hangat dan cocok buat cuaca gini!"

User: "Yang paling gampang yang mana?"

Bot: [Context: dari 3 pilihan sebelumnya, cari yang termudah]
     "Yang paling gampang itu Bakso! Tingkat kesulitan Sedang dan 
     cuma butuh 50 menit. Mau resepnya?"
```

**Expected Output:**
- Context retention: ✅ Mengingat percakapan sebelumnya
- Natural flow: ✅ Seperti chat dengan teman
- Intelligent responses: ✅ Memahami pertanyaan follow-up

---

## 🔧 Technical Implementation

### Mood Detection
- **Method:** Keyword matching dari `MOOD_KEYWORDS`
- **Multiple moods:** Support deteksi beberapa mood sekaligus
- **Fallback:** Jika tidak ada mood terdeteksi, tanya user

### Weather Integration
- **API:** OpenWeatherMap
- **Caching:** 30 menit untuk efisiensi
- **Fallback:** Jika API gagal, gunakan default "cerah"

### LLM Integration
- **Model:** GPT-3.5-turbo (configurable)
- **Temperature:** 0.7 untuk balance kreativitas dan akurasi
- **Context:** System prompt + conversation history
- **Fallback:** Rule-based response jika LLM tidak tersedia

### Recipe Recommendation Algorithm
```python
Score = (Mood Match × 2) + (Weather Match × 1)
Sort by: Highest score first
Limit: Top 3 recommendations
```

---

## 📊 Success Metrics

1. **Mood Detection Accuracy:** >85%
2. **Relevant Recommendations:** >90%
3. **User Satisfaction:** Positive feedback
4. **Response Time:** <2 seconds
5. **Conversation Flow:** Natural dan engaging

---

## 🚀 Future Enhancements

1. **Ingredient-based search:** "Aku punya ayam dan tomat"
2. **Dietary restrictions:** Vegetarian, halal, allergies
3. **Cooking skill level:** Beginner, intermediate, expert
4. **Meal planning:** Rencana menu seminggu
5. **Shopping list:** Generate list belanja otomatis
6. **Image recognition:** Upload foto bahan, dapat rekomendasi
7. **Voice interface:** Integrasi voice command
8. **Multi-language:** Support English dan bahasa lain

---

**Dokumen ini akan terus diupdate seiring perkembangan fitur MoodMasak Chatbot.**
