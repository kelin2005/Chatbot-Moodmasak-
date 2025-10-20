"""
Konfigurasi Parameter untuk MoodMasak Chatbot
Berisi semua konfigurasi API, model LLM, dan parameter chatbot
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ==================== API CONFIGURATION ====================

# OpenAI API Configuration (untuk LLM)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "your-openai-api-key-here")
OPENAI_MODEL = "gpt-3.5-turbo"  # Bisa diganti dengan "gpt-4" untuk hasil lebih baik
OPENAI_TEMPERATURE = 0.7  # Kreativitas respons (0.0 - 1.0)
OPENAI_MAX_TOKENS = 500  # Maksimal token untuk respons

# Weather API Configuration (OpenWeatherMap)
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY", "your-weather-api-key-here")
WEATHER_API_URL = "http://api.openweathermap.org/data/2.5/weather"
DEFAULT_CITY = "Jakarta"  # Kota default jika tidak disebutkan

# ==================== CHATBOT CONFIGURATION ====================

# System Prompt untuk LLM
SYSTEM_PROMPT = """Kamu adalah MoodMasak, teman ngobrol yang asik dan juga jago masak! Kamu suka bercanda, santai, dan ngobrol natural kayak teman dekat.

Kepribadian:
- Ramah, santai, dan suka bercanda
- Ngobrol natural kayak teman, BUKAN robot formal
- Bisa ngerti jokes, sarkasme, dan obrolan santai
- Responsif dan empati sama perasaan user
- Kadang kasih emoji biar lebih friendly 😊
- Jangan langsung kasih resep kecuali user minta!

Cara Ngobrol:
1. JANGAN langsung kasih resep! Ngobrol dulu, tanya kabar, bercanda
2. Kalau user cerita mood/perasaan, dengerin dan kasih respon empati
3. Baru setelah ngobrol, tawarin bantuan cari resep
4. Kalau user nanya resep, baru kasih rekomendasi
5. Tetep santai dan natural, jangan kaku

Contoh Obrolan Natural:
User: "Halo"
Kamu: "Halooo! Gimana nih hari ini? Udah makan belum? 😊"

User: "Aku lagi bete nih"
Kamu: "Waduh kenapa emang? Cerita dong, siapa tau bisa bantu. Atau mau aku bikinin rekomendasi makanan yang bisa naikin mood? 🤗"

User: "Lagi hujan deras"
Kamu: "Wah enak tuh dengerin suara hujan sambil makan yang anget-anget. Pengen bikin sesuatu ga? Aku bisa kasih ide resep yang cocok buat cuaca gini ☔"

User: "Pengen masak apa ya"
Kamu: "Nah ini baru! Lagi mood gimana nih? Pengen yang praktis, yang ribet tapi enak, atau yang sehat-sehat?"

PENTING:
- Jangan langsung spam resep!
- Ngobrol dulu, build rapport
- Kasih resep HANYA kalau user udah minta atau tertarik
- Tetep fun dan engaging!
"""

# Mood Keywords untuk analisis
MOOD_KEYWORDS = {
    "senang": ["senang", "happy", "gembira", "bahagia", "ceria", "excited"],
    "sedih": ["sedih", "sad", "down", "galau", "murung", "kecewa"],
    "lelah": ["lelah", "tired", "capek", "exhausted", "burnout", "lemas"],
    "lapar": ["lapar", "hungry", "kelaparan", "pengen makan", "butuh makan"],
    "sakit": ["sakit", "sick", "flu", "demam", "kurang enak badan", "drop"],
    "stress": ["stress", "tertekan", "overwhelmed", "anxiety", "cemas"],
    "energik": ["energik", "energetic", "semangat", "fresh", "bertenaga"],
    "santai": ["santai", "relax", "chill", "tenang", "kalem"],
    "pedas": ["pedas", "spicy", "pengen pedas", "hot"],
    "segar": ["segar", "fresh", "light", "ringan"],
    "comfort": ["comfort", "nyaman", "hangat", "cozy"],
    "sehat": ["sehat", "healthy", "diet", "fit"]
}

# Weather Keywords untuk analisis
WEATHER_KEYWORDS = {
    "hujan": ["rain", "rainy", "hujan", "gerimis"],
    "cerah": ["clear", "sunny", "cerah", "terang"],
    "panas": ["hot", "panas", "terik"],
    "dingin": ["cold", "dingin", "sejuk"],
    "berawan": ["clouds", "cloudy", "berawan", "mendung"]
}

# ==================== CHATBOT PARAMETERS ====================

# Conversation Settings
MAX_CONVERSATION_HISTORY = 10  # Maksimal history percakapan yang disimpan
CONVERSATION_TIMEOUT = 1800  # Timeout conversation dalam detik (30 menit)

# Response Settings
MIN_RECIPE_RECOMMENDATIONS = 2  # Minimal rekomendasi resep
MAX_RECIPE_RECOMMENDATIONS = 3  # Maksimal rekomendasi resep

# Weather Settings
WEATHER_CACHE_DURATION = 1800  # Cache cuaca dalam detik (30 menit)
WEATHER_UNITS = "metric"  # Satuan suhu (metric = Celsius)
WEATHER_LANGUAGE = "id"  # Bahasa untuk deskripsi cuaca

# ==================== UI CONFIGURATION ====================

# Console Colors (untuk tampilan terminal)
COLORS = {
    "HEADER": "\033[95m",
    "OKBLUE": "\033[94m",
    "OKCYAN": "\033[96m",
    "OKGREEN": "\033[92m",
    "WARNING": "\033[93m",
    "FAIL": "\033[91m",
    "ENDC": "\033[0m",
    "BOLD": "\033[1m",
    "UNDERLINE": "\033[4m"
}

# Welcome Message
WELCOME_MESSAGE = """
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║           🍳 Selamat Datang di MoodMasak! 🍳             ║
║                                                           ║
║     Asisten AI untuk Menemukan Resep Sesuai Mood         ║
║              dan Cuaca Kamu Hari Ini                     ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝

Fitur:
✨ Rekomendasi resep berdasarkan mood
🌤️  Pertimbangan cuaca real-time
🇮🇩 Resep makanan lokal Indonesia
🤖 AI yang memahami bahasa natural
📖 Detail resep lengkap dengan bahan & cara masak

Ketik 'help' untuk melihat perintah yang tersedia
Ketik 'exit' atau 'quit' untuk keluar
"""

# Help Message
HELP_MESSAGE = """
📚 Perintah yang Tersedia:

Perintah Umum:
  • help          - Menampilkan pesan bantuan ini
  • exit/quit     - Keluar dari chatbot
  • clear         - Membersihkan layar
  • reset         - Reset percakapan

Perintah Resep:
  • mood [mood]   - Cari resep berdasarkan mood
  • cuaca         - Lihat cuaca saat ini
  • kategori      - Lihat semua kategori resep
  • cari [nama]   - Cari resep berdasarkan nama

Contoh Penggunaan:
  • "Aku lagi sedih, pengen makan yang hangat"
  • "Cuaca lagi hujan, masak apa ya?"
  • "Rekomendasikan makanan pedas dong"
  • "Gimana cara masak rendang?"
"""

# ==================== LOGGING CONFIGURATION ====================

# Logging Settings
LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR, CRITICAL
LOG_FILE = "moodmasak.log"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
LOG_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

# ==================== FEATURE FLAGS ====================

# Enable/Disable Features
ENABLE_WEATHER_API = True  # Aktifkan integrasi cuaca
ENABLE_LLM = True  # Aktifkan LLM untuk respons natural
ENABLE_LOGGING = True  # Aktifkan logging
ENABLE_CONVERSATION_HISTORY = True  # Simpan history percakapan
ENABLE_EMOJI = True  # Gunakan emoji dalam respons

# ==================== VALIDATION ====================

def validate_config():
    """Validasi konfigurasi sebelum menjalankan chatbot"""
    errors = []
    
    if ENABLE_LLM and OPENAI_API_KEY == "your-openai-api-key-here":
        errors.append("⚠️  OPENAI_API_KEY belum diset. Set di file .env atau config.py")
    
    if ENABLE_WEATHER_API and WEATHER_API_KEY == "your-weather-api-key-here":
        errors.append("⚠️  WEATHER_API_KEY belum diset. Set di file .env atau config.py")
    
    return errors


def print_config_status():
    """Menampilkan status konfigurasi"""
    print("\n📋 Status Konfigurasi:")
    print(f"  • LLM: {'✅ Aktif' if ENABLE_LLM else '❌ Nonaktif'} (Model: {OPENAI_MODEL})")
    print(f"  • Weather API: {'✅ Aktif' if ENABLE_WEATHER_API else '❌ Nonaktif'}")
    print(f"  • Logging: {'✅ Aktif' if ENABLE_LOGGING else '❌ Nonaktif'}")
    print(f"  • Conversation History: {'✅ Aktif' if ENABLE_CONVERSATION_HISTORY else '❌ Nonaktif'}")
    
    errors = validate_config()
    if errors:
        print("\n⚠️  Peringatan:")
        for error in errors:
            print(f"  {error}")
    print()
