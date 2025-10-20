"""
Test API Keys
Script untuk test apakah API keys sudah benar
"""

import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

print("=" * 60)
print("TEST API KEYS - MoodMasak Chatbot")
print("=" * 60)

# Test OpenAI API Key
print("\n1. OpenAI API Key:")
openai_key = os.getenv("OPENAI_API_KEY", "")

if not openai_key or openai_key == "your-openai-api-key-here":
    print("   ❌ BELUM DISET")
    print("   → Dapatkan dari: https://platform.openai.com/api-keys")
else:
    print(f"   ✅ TERDETEKSI: {openai_key[:15]}...{openai_key[-4:]}")
    
    # Test connection
    try:
        from openai import OpenAI
        client = OpenAI(api_key=openai_key)
        
        # Simple test
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Hi"}],
            max_tokens=10
        )
        print("   ✅ CONNECTION: OK")
        print(f"   ✅ RESPONSE: {response.choices[0].message.content}")
    except Exception as e:
        print(f"   ❌ CONNECTION ERROR: {str(e)[:100]}")
        if "401" in str(e):
            print("   → API key tidak valid, regenerate di OpenAI dashboard")
        elif "429" in str(e):
            print("   → Credit habis, top up di OpenAI billing")

# Test Weather API Key
print("\n2. Weather API Key:")
weather_key = os.getenv("WEATHER_API_KEY", "")

if not weather_key or weather_key == "your-weather-api-key-here":
    print("   ❌ BELUM DISET")
    print("   → Dapatkan dari: https://openweathermap.org/api")
else:
    print(f"   ✅ TERDETEKSI: {weather_key[:10]}...{weather_key[-4:]}")
    
    # Test connection
    try:
        import requests
        url = f"http://api.openweathermap.org/data/2.5/weather"
        params = {
            "q": "Jakarta",
            "appid": weather_key,
            "units": "metric",
            "lang": "id"
        }
        response = requests.get(url, params=params, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            print("   ✅ CONNECTION: OK")
            print(f"   ✅ WEATHER: {data['weather'][0]['description']}, {data['main']['temp']:.1f}°C")
        else:
            print(f"   ❌ CONNECTION ERROR: {response.status_code}")
            if response.status_code == 401:
                print("   → API key tidak valid atau belum aktif (tunggu 10-15 menit)")
    except Exception as e:
        print(f"   ❌ CONNECTION ERROR: {str(e)[:100]}")

# Summary
print("\n" + "=" * 60)
print("SUMMARY:")
print("=" * 60)

openai_ok = openai_key and openai_key != "your-openai-api-key-here"
weather_ok = weather_key and weather_key != "your-weather-api-key-here"

if openai_ok and weather_ok:
    print("✅ SEMUA API KEY SUDAH DISET!")
    print("   Chatbot siap dengan fitur lengkap!")
elif openai_ok:
    print("⚠️  OpenAI OK, Weather belum diset")
    print("   Chatbot pintar tapi tanpa info cuaca real-time")
elif weather_ok:
    print("⚠️  Weather OK, OpenAI belum diset")
    print("   Ada info cuaca tapi chatbot mode fallback")
else:
    print("⚠️  BELUM ADA API KEY YANG DISET")
    print("   Chatbot akan jalan dalam mode fallback (rule-based)")
    print("   Tetap bisa ngobrol dan kasih rekomendasi resep!")

print("\n📖 Lihat SETUP_API_KEY.md untuk panduan lengkap")
print("=" * 60)
