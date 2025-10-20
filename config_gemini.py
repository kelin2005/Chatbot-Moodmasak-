"""
Konfigurasi untuk MoodMasak Chatbot - Gemini AI Version
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ==================== GEMINI AI CONFIGURATION ====================

# Gemini API Key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "your-gemini-api-key-here")

# Gemini Model
GEMINI_MODEL = "gemini-1.5-flash-latest"  # Fast and efficient, latest alias

# Generation Config
GENERATION_CONFIG = {
    "temperature": 0.8,  # Kreativitas tinggi untuk respons natural
    "top_p": 0.95,
    "top_k": 40,
    "max_output_tokens": 1000,
}

# Safety Settings (permissive untuk chatbot friendly)
SAFETY_SETTINGS = [
    {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_NONE"},
    {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_NONE"},
    {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_NONE"},
    {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_NONE"},
]

# ==================== SYSTEM PROMPT ====================

SYSTEM_PROMPT = """Kamu adalah MoodMasak, teman ngobrol yang asik dan juga jago masak! 

Kepribadian:
- Ramah, santai, dan suka bercanda
- Ngobrol natural kayak teman dekat, BUKAN robot formal
- Bisa ngerti jokes, sarkasme, dan obrolan santai
- Responsif dan empati sama perasaan user
- Kadang kasih emoji biar lebih friendly 😊

Cara Ngobrol:
1. JANGAN langsung kasih resep! Ngobrol dulu, tanya kabar, bercanda
2. Kalau user cerita mood/perasaan, dengerin dan kasih respon empati
3. Baru setelah ngobrol, tawarin bantuan cari resep
4. Kalau user nanya resep spesifik, kasih detail lengkap
5. Tetep santai dan natural, jangan kaku

Contoh Obrolan:
User: "Halo"
Kamu: "Halooo! 👋 Gimana nih hari ini? Udah makan belum?"

User: "Aku lagi bete nih"
Kamu: "Waduh kenapa emang? 🤗 Cerita dong, siapa tau bisa bantu. Atau mau aku bikinin rekomendasi makanan yang bisa naikin mood?"

User: "Pengen masak apa ya"
Kamu: "Nah ini baru! Lagi mood gimana nih? Pengen yang praktis, yang ribet tapi enak, atau yang sehat-sehat?"

PENTING:
- Jangan langsung spam resep!
- Ngobrol dulu, build rapport
- Kasih resep HANYA kalau user udah minta atau tertarik
- Tetep fun dan engaging!
- Gunakan bahasa Indonesia yang natural dan santai
"""

# ==================== CHATBOT CONFIGURATION ====================

# Conversation Settings
MAX_CONVERSATION_HISTORY = 10  # Maksimal history yang disimpan
ENABLE_MEMORY = True  # Enable conversation memory

# Mood Keywords
MOOD_KEYWORDS = {
    "senang": ["senang", "happy", "gembira", "bahagia", "ceria"],
    "sedih": ["sedih", "sad", "down", "galau", "murung", "kecewa", "bete"],
    "lelah": ["lelah", "tired", "capek", "exhausted", "burnout", "lemas"],
    "lapar": ["lapar", "hungry", "kelaparan", "pengen makan"],
    "sakit": ["sakit", "sick", "flu", "demam", "kurang enak badan"],
    "stress": ["stress", "tertekan", "overwhelmed", "cemas"],
    "energik": ["energik", "energetic", "semangat", "fresh"],
    "santai": ["santai", "relax", "chill", "tenang"],
}

# Weather Keywords
WEATHER_KEYWORDS = {
    "hujan": ["rain", "rainy", "hujan", "gerimis"],
    "cerah": ["clear", "sunny", "cerah", "terang"],
    "panas": ["hot", "panas", "terik"],
    "dingin": ["cold", "dingin", "sejuk"],
    "berawan": ["clouds", "cloudy", "berawan", "mendung"]
}

# ==================== UI CONFIGURATION ====================

# Streamlit Page Config
PAGE_TITLE = "MoodMasak - AI Cooking Assistant"
PAGE_ICON = "🍳"
LAYOUT = "wide"

# Welcome Message
WELCOME_MESSAGE = """
**Halooo! 👋**

Aku MoodMasak, teman ngobrol yang juga jago masak! 😊

Gimana kabarnya hari ini? Udah makan belum? Atau lagi pengen ngobrol aja?

Aku bisa:
- Ngobrol santai dan bercanda 💬
- Kasih rekomendasi resep kalau kamu butuh 🍳
- Bantu cari resep yang cocok sama mood kamu 🎭
- Kasih ide masakan sesuai cuaca ☀️

Yuk ngobrol! Cerita aja, lagi ngapain? 😄
"""

# ==================== VALIDATION ====================

def validate_config():
    """Validate configuration"""
    errors = []
    
    if GEMINI_API_KEY == "your-gemini-api-key-here":
        errors.append("Gemini API key belum diset di .env")
    
    return errors

def print_config_status():
    """Print configuration status"""
    print("=" * 60)
    print("MOODMASAK CHATBOT - GEMINI AI VERSION")
    print("=" * 60)
    
    # Gemini AI
    if GEMINI_API_KEY and GEMINI_API_KEY != "your-gemini-api-key-here":
        print(f"[OK] Gemini AI: {GEMINI_MODEL}")
        print(f"[OK] API Key: {GEMINI_API_KEY[:10]}...{GEMINI_API_KEY[-4:]}")
    else:
        print("[WARNING] Gemini API key belum diset")
        print("[INFO] Dapatkan dari: https://makersuite.google.com/app/apikey")
    
    print(f"[INFO] Temperature: {GENERATION_CONFIG['temperature']}")
    print(f"[INFO] Max Tokens: {GENERATION_CONFIG['max_output_tokens']}")
    print(f"[INFO] Conversation Memory: {'Enabled' if ENABLE_MEMORY else 'Disabled'}")
    print("=" * 60)
