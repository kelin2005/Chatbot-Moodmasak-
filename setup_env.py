"""
Setup Environment File
Script untuk membuat file .env dengan mudah
"""

import os

print("=" * 60)
print("SETUP API KEYS - MoodMasak Chatbot")
print("=" * 60)

# Cek apakah .env sudah ada
if os.path.exists('.env'):
    print("\n[WARNING] File .env sudah ada!")
    overwrite = input("Apakah ingin overwrite? (y/n): ").lower()
    if overwrite != 'y':
        print("Setup dibatalkan.")
        exit()

print("\n[INFO] Panduan mendapatkan API Key:")
print("\n1. OpenAI API Key (untuk chatbot pintar):")
print("   - Daftar: https://platform.openai.com/signup")
print("   - Dapatkan key: https://platform.openai.com/api-keys")
print("   - Format: sk-proj-xxxxxxxxxxxxxxxxxxxxx")
print("   - Gratis $5 credit untuk akun baru")

print("\n2. Weather API Key (opsional, untuk info cuaca):")
print("   - Daftar: https://openweathermap.org/api")
print("   - Dapatkan key: https://home.openweathermap.org/api_keys")
print("   - Format: 32 karakter")
print("   - Gratis 1000 request/hari")

print("\n" + "=" * 60)
print("INPUT API KEYS")
print("=" * 60)

# Input OpenAI API Key
print("\n1. OpenAI API Key:")
print("   (Tekan Enter untuk skip jika belum punya)")
openai_key = input("   Paste API key: ").strip()

if not openai_key:
    openai_key = "your-openai-api-key-here"
    print("   [SKIP] Chatbot akan jalan dalam mode fallback")
else:
    print(f"   [OK] Tersimpan: {openai_key[:15]}...{openai_key[-4:]}")

# Input Weather API Key
print("\n2. Weather API Key (opsional):")
print("   (Tekan Enter untuk skip)")
weather_key = input("   Paste API key: ").strip()

if not weather_key:
    weather_key = "your-weather-api-key-here"
    print("   [SKIP] Tidak ada info cuaca real-time")
else:
    print(f"   [OK] Tersimpan: {weather_key[:10]}...{weather_key[-4:]}")

# Buat file .env
env_content = f"""# MoodMasak Chatbot - Environment Variables
# File ini dibuat oleh setup_env.py

# OpenAI API Key (Required for smart chatbot)
# Get from: https://platform.openai.com/api-keys
OPENAI_API_KEY={openai_key}

# OpenWeatherMap API Key (Optional, for weather features)
# Get from: https://openweathermap.org/api
WEATHER_API_KEY={weather_key}

# Default city for weather (optional)
DEFAULT_CITY=Jakarta
"""

try:
    with open('.env', 'w', encoding='utf-8') as f:
        f.write(env_content)
    
    print("\n" + "=" * 60)
    print("[SUCCESS] FILE .env BERHASIL DIBUAT!")
    print("=" * 60)
    
    # Test API keys
    print("\n[TEST] Testing API keys...")
    os.system('python test_api_keys.py')
    
    print("\n" + "=" * 60)
    print("NEXT STEPS:")
    print("=" * 60)
    print("1. Jalankan chatbot: streamlit run streamlit_app.py")
    print("2. Test dengan chat: 'Halo'")
    print("3. Jika ada error, lihat TROUBLESHOOTING.md")
    print("\n[INFO] Panduan lengkap: SETUP_API_KEY.md")
    print("=" * 60)
    
except Exception as e:
    print(f"\n[ERROR] {e}")
    print("Coba buat file .env manual")
