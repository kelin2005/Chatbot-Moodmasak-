""" 
MoodMasak Chatbot - AI Cooking Assistant
Chatbot berbasis AI yang merekomendasikan resep berdasarkan mood dan cuaca
"""

import os
import sys
import time
import json
import logging
from datetime import datetime, timedelta
from typing import List, Dict, Optional

# Set UTF-8 encoding for Windows console (skip if running in Streamlit)
if sys.platform == 'win32' and not hasattr(sys.stdout, '_is_wrapped'):
    try:
        import codecs
        if hasattr(sys.stdout, 'buffer'):
            sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
            sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')
    except (AttributeError, OSError):
        # Skip encoding setup if already wrapped (e.g., by Streamlit)
        pass

try:
    import openai
    from openai import OpenAI
except ImportError:
    print("⚠️  OpenAI library tidak ditemukan. Install dengan: pip install openai")
    openai = None

try:
    import requests
except ImportError:
    print("⚠️  Requests library tidak ditemukan. Install dengan: pip install requests")
    requests = None

# Import local modules
import config
from recipe_dataset import (
    RECIPE_DATABASE,
    get_recipes_by_mood,
    get_recipes_by_weather,
    get_recipe_by_id,
    get_recipe_by_name,
    search_recipes,
    get_all_categories,
    get_recipes_by_category,
    format_recipe_detail,
    get_recipe_summary
)


# ==================== LOGGING SETUP ====================

if config.ENABLE_LOGGING:
    logging.basicConfig(
        level=getattr(logging, config.LOG_LEVEL),
        format=config.LOG_FORMAT,
        datefmt=config.LOG_DATE_FORMAT,
        handlers=[
            logging.FileHandler(config.LOG_FILE),
            logging.StreamHandler()
        ]
    )
    logger = logging.getLogger(__name__)
else:
    logger = logging.getLogger(__name__)
    logger.addHandler(logging.NullHandler())


# ==================== WEATHER SERVICE ====================

class WeatherService:
    """Service untuk mengambil data cuaca dari OpenWeatherMap API"""
    
    def __init__(self):
        self.api_key = config.WEATHER_API_KEY
        self.api_url = config.WEATHER_API_URL
        self.cache = {}
        self.cache_duration = config.WEATHER_CACHE_DURATION
    
    def get_weather(self, city: str = None) -> Optional[Dict]:
        """Mendapatkan data cuaca untuk kota tertentu"""
        if not config.ENABLE_WEATHER_API or not requests:
            logger.warning("Weather API disabled or requests not available")
            return None
        
        if not city:
            city = config.DEFAULT_CITY
        
        # Check cache
        if city in self.cache:
            cached_data, cached_time = self.cache[city]
            if datetime.now() - cached_time < timedelta(seconds=self.cache_duration):
                logger.info(f"Using cached weather data for {city}")
                return cached_data
        
        try:
            params = {
                'q': city,
                'appid': self.api_key,
                'units': config.WEATHER_UNITS,
                'lang': config.WEATHER_LANGUAGE
            }
            
            response = requests.get(self.api_url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            weather_data = {
                'city': data['name'],
                'temperature': data['main']['temp'],
                'feels_like': data['main']['feels_like'],
                'description': data['weather'][0]['description'],
                'main': data['weather'][0]['main'],
                'humidity': data['main']['humidity'],
                'wind_speed': data['wind']['speed']
            }
            
            # Cache the data
            self.cache[city] = (weather_data, datetime.now())
            logger.info(f"Weather data fetched for {city}")
            
            return weather_data
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching weather data: {e}")
            return None
        except (KeyError, json.JSONDecodeError) as e:
            logger.error(f"Error parsing weather data: {e}")
            return None
    
    def get_weather_condition(self, weather_data: Dict) -> str:
        """Mengkonversi kondisi cuaca ke kategori sederhana"""
        if not weather_data:
            return "cerah"
        
        main = weather_data.get('main', '').lower()
        temp = weather_data.get('temperature', 25)
        
        if 'rain' in main or 'drizzle' in main:
            return "hujan"
        elif 'cloud' in main:
            return "berawan"
        elif temp > 30:
            return "panas"
        elif temp < 20:
            return "dingin"
        else:
            return "cerah"
    
    def format_weather_info(self, weather_data: Dict) -> str:
        """Format informasi cuaca untuk ditampilkan"""
        if not weather_data:
            return "Data cuaca tidak tersedia."
        
        return f"""
🌤️  **Cuaca di {weather_data['city']}:**
   • Kondisi: {weather_data['description'].title()}
   • Suhu: {weather_data['temperature']:.1f}°C (Terasa: {weather_data['feels_like']:.1f}°C)
   • Kelembaban: {weather_data['humidity']}%
   • Kecepatan Angin: {weather_data['wind_speed']} m/s
"""


# ==================== LLM SERVICE ====================

class LLMService:
    """Service untuk berinteraksi dengan OpenAI LLM"""
    
    def __init__(self):
        self.api_key = config.OPENAI_API_KEY
        self.model = config.OPENAI_MODEL
        self.temperature = config.OPENAI_TEMPERATURE
        self.max_tokens = config.OPENAI_MAX_TOKENS
        
        if config.ENABLE_LLM and openai:
            self.client = OpenAI(api_key=self.api_key)
        else:
            self.client = None
    
    def generate_response(self, messages: List[Dict]) -> Optional[str]:
        """Generate respons menggunakan LLM"""
        if not config.ENABLE_LLM or not self.client:
            logger.warning("LLM disabled or OpenAI client not available")
            return None
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=self.temperature,
                max_tokens=self.max_tokens
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            logger.error(f"Error generating LLM response: {e}")
            return None
    
    def analyze_mood(self, user_input: str) -> List[str]:
        """Analisis mood dari input pengguna menggunakan keyword matching"""
        detected_moods = []
        user_input_lower = user_input.lower()
        
        for mood, keywords in config.MOOD_KEYWORDS.items():
            if any(keyword in user_input_lower for keyword in keywords):
                detected_moods.append(mood)
        
        return detected_moods
    
    def analyze_weather_preference(self, user_input: str) -> Optional[str]:
        """Analisis preferensi cuaca dari input pengguna"""
        user_input_lower = user_input.lower()
        
        for weather, keywords in config.WEATHER_KEYWORDS.items():
            if any(keyword in user_input_lower for keyword in keywords):
                return weather
        
        return None


# ==================== CHATBOT CORE ====================

class MoodMasakChatbot:
    """Main chatbot class"""
    
    def __init__(self):
        self.weather_service = WeatherService()
        self.llm_service = LLMService()
        self.conversation_history = []
        self.last_interaction = datetime.now()
        self.last_detected_moods = []  # Store last detected moods for context
        
        # Initialize conversation with system prompt
        if config.ENABLE_LLM:
            self.conversation_history.append({
                "role": "system",
                "content": config.SYSTEM_PROMPT
            })
    
    def reset_conversation(self):
        """Reset conversation history"""
        self.conversation_history = []
        self.last_detected_moods = []  # Reset mood memory
        if config.ENABLE_LLM:
            self.conversation_history.append({
                "role": "system",
                "content": config.SYSTEM_PROMPT
            })
        self.last_interaction = datetime.now()
        logger.info("Conversation reset")
    
    def check_timeout(self):
        """Check if conversation has timed out"""
        if datetime.now() - self.last_interaction > timedelta(seconds=config.CONVERSATION_TIMEOUT):
            self.reset_conversation()
            return True
        return False
    
    def add_to_history(self, role: str, content: str):
        """Add message to conversation history"""
        if config.ENABLE_CONVERSATION_HISTORY:
            self.conversation_history.append({
                "role": role,
                "content": content
            })
            
            # Limit history size
            if len(self.conversation_history) > config.MAX_CONVERSATION_HISTORY + 1:  # +1 for system prompt
                # Keep system prompt and recent messages
                self.conversation_history = [self.conversation_history[0]] + \
                                           self.conversation_history[-(config.MAX_CONVERSATION_HISTORY):]
        
        self.last_interaction = datetime.now()
    
    def get_recipe_recommendations(self, moods: List[str], weather_condition: str) -> List[Dict]:
        """Mendapatkan rekomendasi resep berdasarkan mood dan cuaca"""
        recommendations = set()
        
        # Get recipes by mood
        for mood in moods:
            mood_recipes = get_recipes_by_mood(mood)
            for recipe in mood_recipes:
                recommendations.add(recipe['id'])
        
        # Get recipes by weather
        weather_recipes = get_recipes_by_weather(weather_condition)
        for recipe in weather_recipes:
            recommendations.add(recipe['id'])
        
        # Convert IDs to recipe objects
        recommended_recipes = [get_recipe_by_id(rid) for rid in recommendations]
        recommended_recipes = [r for r in recommended_recipes if r is not None]
        
        # Sort by relevance (recipes matching both mood and weather first)
        def relevance_score(recipe):
            score = 0
            for mood in moods:
                if mood in [m.lower() for m in recipe['mood']]:
                    score += 2
            if weather_condition in [c.lower() for c in recipe['cuaca']]:
                score += 1
            return score
        
        recommended_recipes.sort(key=relevance_score, reverse=True)
        
        return recommended_recipes[:config.MAX_RECIPE_RECOMMENDATIONS]
    
    def format_recommendations(self, recipes: List[Dict], moods: List[str], weather: str) -> str:
        """Format rekomendasi resep untuk ditampilkan - conversational style"""
        if not recipes:
            return "Hmm, aku belum nemu resep yang pas nih 🤔 Coba cerita lebih detail dong, lagi pengen yang gimana?"
        
        # Conversational intro
        mood_text = ', '.join(moods) if moods else 'kamu'
        intros = [
            f"Oke! Berdasarkan mood {mood_text} dan cuaca {weather}, aku punya beberapa ide nih:",
            f"Nah cocok! Untuk mood {mood_text} di cuaca {weather}, coba ini:",
            f"Perfect! Aku rekomendasiin yang pas buat {mood_text} di cuaca {weather}:",
        ]
        import random
        response = f"\n{random.choice(intros)}\n\n"
        
        # List recipes (max 3)
        for i, recipe in enumerate(recipes[:3], 1):
            response += f"{i}. **{recipe['nama']}** ({recipe['kategori']})\n"
            response += f"   ⏱️  {recipe['waktu_masak']} | 🔥 {recipe['kalori']} kkal | 📊 {recipe['tingkat_kesulitan']}\n"
            response += f"   💭 {', '.join(recipe['tags'][:3])}\n\n"
        
        # Conversational outro
        outros = [
            "\nMau liat detail resep yang mana? Atau mau rekomendasi lain?",
            "\nGimana, ada yang menarik? Mau aku jelasin detail resepnya?",
            "\nTertarik yang mana nih? Aku bisa kasih tau cara bikinnya!",
        ]
        response += random.choice(outros)
        
        return response
    
    def process_command(self, user_input: str) -> Optional[str]:
        """Process special commands"""
        command = user_input.lower().strip()
        
        if command in ['help', 'bantuan']:
            return config.HELP_MESSAGE
        
        elif command in ['exit', 'quit', 'keluar']:
            return "exit"
        
        elif command in ['clear', 'cls']:
            os.system('cls' if os.name == 'nt' else 'clear')
            return "Screen cleared."
        
        elif command in ['reset']:
            self.reset_conversation()
            return "✅ Percakapan telah direset. Mulai dari awal yuk!"
        
        elif command in ['cuaca', 'weather']:
            weather_data = self.weather_service.get_weather()
            return self.weather_service.format_weather_info(weather_data)
        
        elif command in ['kategori', 'categories']:
            categories = get_all_categories()
            return f"📚 Kategori Resep:\n" + "\n".join([f"  • {cat}" for cat in categories])
        
        elif command.startswith('cari ') and len(command.split()) > 2:
            # Only treat as search if there's a specific keyword after "cari"
            # e.g., "cari ayam" but not "cari resep dong"
            keyword = command[5:].strip()
            if keyword and keyword not in ['resep', 'resep dong', 'menu']:
                results = search_recipes(keyword)
                if results:
                    return "🔍 Hasil Pencarian:\n" + "\n".join([f"  • {get_recipe_summary(r)}" for r in results[:5]])
                else:
                    return f"Tidak ditemukan resep dengan keyword '{keyword}'."
        
        return None
    
    def generate_response(self, user_input: str) -> str:
        """Generate response to user input"""
        # Check for timeout
        if self.check_timeout():
            return "⏰ Sesi percakapan telah timeout. Mulai percakapan baru yuk!"
        
        # Process commands
        command_response = self.process_command(user_input)
        if command_response:
            return command_response
        
        # Add user input to history
        self.add_to_history("user", user_input)
        
        # Analyze mood and weather preference
        detected_moods = self.llm_service.analyze_mood(user_input)
        weather_preference = self.llm_service.analyze_weather_preference(user_input)
        
        # Store detected moods for context (keep last 3 moods)
        if detected_moods:
            self.last_detected_moods.extend(detected_moods)
            self.last_detected_moods = list(set(self.last_detected_moods))[-3:]  # Keep unique, max 3
        
        # Get current weather if no preference specified
        if not weather_preference:
            weather_data = self.weather_service.get_weather()
            weather_condition = self.weather_service.get_weather_condition(weather_data)
        else:
            weather_condition = weather_preference
            weather_data = None
        
        # Check if user is asking for recipe details (HIGH PRIORITY - check before everything)
        recipe_detail_keywords = ['resep', 'cara masak', 'cara bikin', 'gimana masak', 'gimana bikin', 'detail', 'bikin']
        is_asking_recipe_detail = any(keyword in user_input.lower() for keyword in recipe_detail_keywords)
        
        recipe = None
        if is_asking_recipe_detail:
            # Clean the input - remove common words that aren't part of recipe name
            clean_input = user_input.lower()
            remove_words = ['resep', 'cara', 'masak', 'bikin', 'gimana', 'dong', 'nih', 'deh', 'ya', 'detail', 'mau', 'pengen', 'butuh']
            for word in remove_words:
                clean_input = clean_input.replace(word, ' ')
            clean_input = ' '.join(clean_input.split())  # Remove extra spaces
            
            # Try to find recipe by searching with cleaned input
            search_results = search_recipes(clean_input)
            if search_results:
                # ALWAYS use first result when asking for recipe detail
                recipe = search_results[0]
                logger.info(f"Found recipe via search: {recipe['nama']}")
        
        # If not found via search, try direct name match
        if not recipe and not is_asking_recipe_detail:
            recipe = get_recipe_by_name(user_input)
        
        if recipe:
            response = format_recipe_detail(recipe)
            self.add_to_history("assistant", response)
            return response
        
        # Get recipe recommendations if mood detected
        if detected_moods:
            recipes = self.get_recipe_recommendations(detected_moods, weather_condition)
            
            # Create context for LLM
            context = f"\nMood terdeteksi: {', '.join(detected_moods)}\n"
            context += f"Kondisi cuaca: {weather_condition}\n"
            if weather_data:
                context += f"Cuaca saat ini: {weather_data['description']}, {weather_data['temperature']:.1f}°C\n"
            context += f"\nResep yang direkomendasikan:\n"
            for recipe in recipes:
                context += f"- {recipe['nama']} ({recipe['kategori']}): {', '.join(recipe['tags'][:3])}\n"
            
            self.add_to_history("system", context)
        
        # Generate response using LLM
        if config.ENABLE_LLM and self.llm_service.client:
            llm_response = self.llm_service.generate_response(self.conversation_history)
            
            if llm_response:
                self.add_to_history("assistant", llm_response)
                return llm_response
        
        # Fallback response if LLM is not available - More conversational!
        response = self._generate_conversational_fallback(user_input, detected_moods, weather_condition)
        self.add_to_history("assistant", response)
        return response
    
    def _generate_conversational_fallback(self, user_input: str, moods: List[str], weather: str) -> str:
        """Generate natural conversational fallback response"""
        user_lower = user_input.lower()
        
        # Check if user asking "kok" (expressing confusion/complaint)
        if 'kok' in user_lower or 'kenapa' in user_lower or 'masa' in user_lower:
            confused_responses = [
                "Waduh maaf ya! 😅 Aku salah paham. Coba bilang lagi dong, mau yang gimana?",
                "Eh iya maaf! 🙏 Aku kurang ngerti tadi. Mau apa nih sebenernya?",
                "Oops sorry! 😓 Aku ga nyambung ya. Coba jelasin lagi dong?",
                "Maaf maaf! 🤦 Aku salah tangkep. Maksudnya gimana nih?"
            ]
            import random
            return random.choice(confused_responses)
        
        # PRIORITY 1: Check if user wants recipe recommendations (natural language variations)
        recipe_request_keywords = [
            'rekomendasi', 'rekomen', 'saran', 'suggest', 'kasih', 'bikinin',
            'cari resep', 'mau resep', 'pengen resep', 'butuh resep',
            'menu', 'ide masak', 'masak apa', 'makan apa',
            'spill', 'share', 'info', 'ada ga', 'ada gak', 'boleh',
            'pengen', 'mau', 'butuh', 'dong', 'nih', 'deh'
        ]
        
        # Also check for category mentions (berkuah, nasi, ayam, etc)
        category_keywords = ['berkuah', 'nasi', 'ayam', 'ikan', 'sayur', 'dessert', 'minuman']
        
        wants_recipe = (
            any(keyword in user_lower for keyword in recipe_request_keywords) or
            any(cat in user_lower for cat in category_keywords)
        )
        
        # Use stored moods if no new mood detected
        effective_moods = moods if moods else self.last_detected_moods
        
        # PRIORITY 2: Check if user asking for specific category
        requested_category = None
        if True:  # Always check category
            if 'berkuah' in user_lower or 'kuah' in user_lower or 'sop' in user_lower or 'sayur' in user_lower:
                requested_category = 'Berkuah'
            elif 'nasi' in user_lower:
                requested_category = 'Nasi'
            elif 'ayam' in user_lower or 'chicken' in user_lower:
                requested_category = 'Ayam'
            elif 'ikan' in user_lower or 'fish' in user_lower:
                requested_category = 'Ikan'
            elif 'dessert' in user_lower or 'manis' in user_lower or 'camilan' in user_lower:
                requested_category = 'Dessert'
        
        # If user asks for specific category, show those recipes
        if requested_category:
            from recipe_dataset import get_recipes_by_category
            recipes = get_recipes_by_category(requested_category)
            if recipes:
                # Conversational intro based on category
                intros = {
                    'Berkuah': [
                        "Wah enak tuh yang berkuah! 🍲 Aku punya nih:",
                        "Berkuah ya? Hangat dan enak nih! Coba ini:",
                        "Oke! Resep berkuah yang enak-enak nih:"
                    ],
                    'Nasi': [
                        "Nasi! Ga pernah salah ya 🍚 Ini dia:",
                        "Oke! Resep nasi yang enak nih:",
                        "Nasi ya? Aku punya yang enak-enak:"
                    ],
                    'Ayam': [
                        "Ayam! Enak tuh 🍗 Coba ini:",
                        "Oke! Resep ayam favorit nih:",
                        "Ayam ya? Ini yang paling enak:"
                    ],
                    'Ikan': [
                        "Ikan! Sehat tuh 🐟 Ini dia:",
                        "Oke! Resep ikan yang enak nih:",
                        "Ikan ya? Coba yang ini:"
                    ],
                    'Dessert': [
                        "Dessert! Manis-manis nih 🍰 Coba:",
                        "Oke! Camilan enak nih:",
                        "Dessert ya? Ini yang enak:"
                    ]
                }
                import random
                intro = random.choice(intros.get(requested_category, ["Oke! Ini dia:"]))
                
                response = f"{intro}\n\n"
                for i, recipe in enumerate(recipes[:3], 1):
                    response += f"{i}. **{recipe['nama']}**\n"
                    response += f"   ⏱️  {recipe['waktu_masak']} | 🔥 {recipe['kalori']} kkal | 📊 {recipe['tingkat_kesulitan']}\n\n"
                
                response += "Mau liat detail resep yang mana? 😊"
                return response
        
        # If user wants recipe AND we have mood (current or stored), give recommendations!
        if wants_recipe and effective_moods:
            recipes = self.get_recipe_recommendations(effective_moods, weather)
            if recipes:
                return self.format_recommendations(recipes, effective_moods, weather)
        
        # If user wants recipe but no mood detected at all, ask for mood
        if wants_recipe:
            return "Oke! Aku siap kasih rekomendasi nih 😊 Tapi cerita dulu dong, kamu lagi mood gimana? Atau pengen masakan yang gimana?"
        
        # Greeting responses (varied and fun)
        if any(word in user_lower for word in ['halo', 'hai', 'hi', 'hello', 'hey', 'hola', 'p']):
            greetings = [
                "Halooo! 👋 Gimana nih hari ini? Udah makan belum?",
                "Hai hai! 😊 Lagi ngapain? Udah makan atau mau cari ide masakan?",
                "Heyyy! 🙌 Apa kabar? Lagi pengen ngobrol atau butuh bantuan masak?",
                "Hola! 👋 Gimana mood hari ini? Lagi pengen makan apa?",
                "Haiii! 😄 Udah makan belum nih? Atau lagi bingung mau masak apa?"
            ]
            import random
            return random.choice(greetings)
        
        # Mood-based responses (empathetic) - offer recipes if mood detected
        if any(word in user_lower for word in ['sedih', 'bete', 'down', 'galau', 'kecewa']):
            if effective_moods:
                recipes = self.get_recipe_recommendations(effective_moods, weather)
                if recipes:
                    intro = "Waduh kenapa emang? 🤗 Aku punya ide nih, kadang makan yang enak bisa bikin mood lebih baik loh!\n\n"
                    return intro + self.format_recommendations(recipes, effective_moods, weather)
            return "Waduh kenapa emang? 🤗 Cerita dong, siapa tau bisa bantu. Atau mau aku bikinin rekomendasi makanan yang bisa naikin mood?"
        
        if any(word in user_lower for word in ['capek', 'lelah', 'tired', 'burnout']):
            if effective_moods:
                recipes = self.get_recipe_recommendations(effective_moods, weather)
                if recipes:
                    intro = "Wah kayaknya butuh istirahat nih. Aku kasih rekomendasi yang gampang dibikin tapi enak ya! 😊\n\n"
                    return intro + self.format_recommendations(recipes, effective_moods, weather)
            return "Wah kayaknya butuh istirahat nih. Gimana kalau aku kasih rekomendasi makanan yang gampang dibikin tapi enak?"
        
        if any(word in user_lower for word in ['lapar', 'laper', 'kelaparan']):
            if effective_moods:
                recipes = self.get_recipe_recommendations(effective_moods, weather)
                if recipes:
                    intro = "Wah lapar nih! 😄 Aku punya beberapa rekomendasi yang bikin kenyang:\n\n"
                    return intro + self.format_recommendations(recipes, effective_moods, weather)
            return "Wah lapar nih! 😄 Pengen makan yang gimana? Yang cepet, yang enak-enak, atau yang bikin kenyang banget?"
        
        if any(word in user_lower for word in ['senang', 'happy', 'gembira', 'bahagia']):
            if effective_moods:
                recipes = self.get_recipe_recommendations(effective_moods, weather)
                if recipes:
                    intro = "Wah seneng deh liat kamu happy! 🎉 Aku punya ide masakan buat celebrate nih:\n\n"
                    return intro + self.format_recommendations(recipes, effective_moods, weather)
            return "Wah seneng deh liat kamu happy! 🎉 Lagi pengen masak sesuatu buat celebrate? Atau lagi pengen makan apa nih?"
        
        # Weather-based responses
        if any(word in user_lower for word in ['hujan', 'gerimis']):
            return "Wah enak tuh dengerin suara hujan sambil makan yang anget-anget ☔ Pengen bikin sesuatu ga? Aku bisa kasih ide resep yang cocok buat cuaca hujan gini!"
        
        if any(word in user_lower for word in ['panas', 'terik']):
            return "Panas banget ya hari ini! 🌞 Pengen yang seger-seger ga? Atau yang ringan-ringan aja?"
        
        if any(word in user_lower for word in ['dingin', 'sejuk']):
            return "Dingin ya? Enak nih makan yang hangat-hangat 🍲 Mau aku kasih rekomendasi?"
        
        # Cooking intent
        if any(word in user_lower for word in ['masak', 'bikin', 'buat', 'cook']):
            return "Nah ini baru! Mau masak nih 🍳 Pengen yang gimana? Yang praktis, yang ribet tapi enak, atau yang sehat-sehat?"
        
        if any(word in user_lower for word in ['resep', 'recipe']):
            return "Cari resep ya? Oke! Kamu lagi mood gimana nih? Atau ada makanan tertentu yang pengen dibikin?"
        
        # Food category mentions
        if any(word in user_lower for word in ['ayam', 'chicken']):
            return "Ayam! Enak tuh 🍗 Mau yang gimana? Goreng crispy, kecap manis, atau yang lain?"
        
        if any(word in user_lower for word in ['ikan', 'fish']):
            return "Ikan ya! Sehat tuh 🐟 Mau yang digoreng, pepes, atau gimana?"
        
        if any(word in user_lower for word in ['nasi', 'rice']):
            return "Nasi! Ga pernah salah ya 🍚 Mau nasi goreng, nasi uduk, atau yang lain?"
        
        # If mood detected, offer recipes
        if moods:
            recipes = self.get_recipe_recommendations(moods, weather)
            if recipes:
                response = f"Oke aku ngerti mood kamu lagi {', '.join(moods)} nih. "
                response += f"Gimana kalau aku kasih beberapa rekomendasi yang cocok? Atau mau ngobrol dulu? 😊"
                return response
        
        # Check for thanks/appreciation
        if any(word in user_lower for word in ['makasih', 'thanks', 'terima kasih', 'tengkyu', 'thx']):
            thanks_responses = [
                "Sama-sama! 😊 Ada lagi yang bisa aku bantu?",
                "Hehe sama-sama! Seneng bisa bantu 🤗",
                "No problem! Kapan-kapan tanya lagi ya! 😄",
                "Sama-sama yaa! Semoga masakannya enak! 🍳"
            ]
            import random
            return random.choice(thanks_responses)
        
        # Check for jokes/fun expressions
        if any(word in user_lower for word in ['wkwk', 'haha', 'hehe', 'wkwkwk', 'lol', 'kwkwk']):
            laugh_responses = [
                "Hahaha iya kan! 😂 Btw lagi pengen makan apa nih?",
                "Wkwkwk iya! 😄 Udah makan belum?",
                "Hehe lucu ya! 😆 Mau aku kasih ide masakan ga?",
                "Hahaha! 😂 Lagi pengen ngobrol atau butuh resep nih?"
            ]
            import random
            return random.choice(laugh_responses)
        
        # Check for agreement
        if any(word in user_lower for word in ['iya', 'ya', 'betul', 'bener', 'setuju', 'ok', 'oke', 'yoi']):
            agree_responses = [
                "Nah kan! 😄 Terus gimana? Mau lanjut ngobrol atau butuh bantuan?",
                "Iya kan! Hehe 😊 Ada yang bisa aku bantu?",
                "Betul! 👍 Lagi pengen apa nih?",
                "Oke deh! Mau ngobrol atau cari resep? 😊"
            ]
            import random
            return random.choice(agree_responses)
        
        # General fallback - conversational and context-aware
        responses = [
            "Hmm, cerita lebih banyak dong! Lagi ngapain nih? 😊",
            "Iya nih, terus gimana? Cerita dong! 💬",
            "Wah gitu ya. Btw udah makan belum? Atau lagi pengen masak sesuatu? 🍳",
            "Oke oke, terus? Ada yang bisa aku bantu ga? 😄",
            "Hmm interesting! Lagi pengen ngobrol atau butuh bantuan cari resep nih? 🤔",
            "Haha iya bener! Terus gimana? 😄",
            "Wah seru! Lagi pengen apa nih? Ngobrol atau butuh ide masakan? 🍴",
            "Oke deh! Ada yang mau diceritain atau butuh bantuan? 😊",
            "Hmm gitu ya... Lagi pengen makan apa nih? Atau mau ngobrol aja? 💭",
            "Hehe iya! Btw aku bisa bantu cariin resep loh kalau mau 🍳",
            "Wah asik! Cerita lagi dong! Atau mau aku bantuin cari masakan? 🍽️",
            "Oke sip! Lagi butuh apa nih? Temen ngobrol atau temen masak? 👨‍🍳"
        ]
        
        import random
        return random.choice(responses)


# ==================== MAIN INTERFACE ====================

def print_colored(text: str, color: str = "ENDC", end: str = "\n"):
    """Print colored text to console"""
    if color in config.COLORS:
        print(f"{config.COLORS[color]}{text}{config.COLORS['ENDC']}", end=end)
    else:
        print(text, end=end)


def main():
    """Main function to run the chatbot"""
    # Clear screen
    os.system('cls' if os.name == 'nt' else 'clear')
    
    # Print welcome message
    print_colored(config.WELCOME_MESSAGE, "OKCYAN")
    
    # Print config status
    config.print_config_status()
    
    # Validate configuration
    errors = config.validate_config()
    if errors:
        print_colored("\n⚠️  Peringatan: Beberapa fitur mungkin tidak berfungsi optimal.", "WARNING")
        print_colored("Lihat dokumentasi untuk setup API keys.\n", "WARNING")
    
    # Initialize chatbot
    chatbot = MoodMasakChatbot()
    
    print_colored("\n💬 Chatbot siap! Mulai percakapan...\n", "OKGREEN")
    
    # Main conversation loop
    while True:
        try:
            # Get user input
            print_colored("Kamu: ", "BOLD", end="")
            user_input = input().strip()
            
            if not user_input:
                continue
            
            # Generate response
            response = chatbot.generate_response(user_input)
            
            # Check for exit command
            if response == "exit":
                print_colored("\n👋 Terima kasih sudah menggunakan MoodMasak! Selamat memasak!\n", "OKCYAN")
                break
            
            # Print response
            print_colored(f"\nMoodMasak: {response}\n", "OKBLUE")
            
        except KeyboardInterrupt:
            print_colored("\n\n👋 Terima kasih sudah menggunakan MoodMasak! Selamat memasak!\n", "OKCYAN")
            break
        except Exception as e:
            logger.error(f"Error in main loop: {e}")
            print_colored(f"\n❌ Terjadi error: {e}\n", "FAIL")


if __name__ == "__main__":
    main()
