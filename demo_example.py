"""
Demo Example - MoodMasak Chatbot
Contoh penggunaan API dan fungsi-fungsi chatbot tanpa perlu menjalankan interface
"""

from recipe_dataset import (
    RECIPE_DATABASE,
    get_recipes_by_mood,
    get_recipes_by_weather,
    get_recipe_by_name,
    search_recipes,
    format_recipe_detail,
    get_all_categories
)

def print_separator():
    print("\n" + "="*70 + "\n")

def demo_mood_based_search():
    """Demo: Mencari resep berdasarkan mood"""
    print("🎯 DEMO 1: Pencarian Berdasarkan Mood")
    print_separator()
    
    mood = "sedih"
    print(f"Mood: {mood}")
    recipes = get_recipes_by_mood(mood)
    
    print(f"\nDitemukan {len(recipes)} resep untuk mood '{mood}':")
    for recipe in recipes:
        print(f"  • {recipe['nama']} ({recipe['kategori']}) - {recipe['waktu_masak']}")

def demo_weather_based_search():
    """Demo: Mencari resep berdasarkan cuaca"""
    print("🌤️  DEMO 2: Pencarian Berdasarkan Cuaca")
    print_separator()
    
    weather = "hujan"
    print(f"Cuaca: {weather}")
    recipes = get_recipes_by_weather(weather)
    
    print(f"\nDitemukan {len(recipes)} resep untuk cuaca '{weather}':")
    for recipe in recipes:
        print(f"  • {recipe['nama']} ({recipe['kategori']}) - {', '.join(recipe['tags'][:2])}")

def demo_recipe_detail():
    """Demo: Menampilkan detail resep"""
    print("📖 DEMO 3: Detail Resep Lengkap")
    print_separator()
    
    recipe_name = "Nasi Goreng"
    recipe = get_recipe_by_name(recipe_name)
    
    if recipe:
        print(format_recipe_detail(recipe))
    else:
        print(f"Resep '{recipe_name}' tidak ditemukan")

def demo_search_by_keyword():
    """Demo: Pencarian dengan keyword"""
    print("🔍 DEMO 4: Pencarian dengan Keyword")
    print_separator()
    
    keyword = "ayam"
    print(f"Keyword: {keyword}")
    recipes = search_recipes(keyword)
    
    print(f"\nDitemukan {len(recipes)} resep dengan keyword '{keyword}':")
    for recipe in recipes:
        print(f"  • {recipe['nama']} - {recipe['kalori']} kkal, {recipe['tingkat_kesulitan']}")

def demo_categories():
    """Demo: Menampilkan semua kategori"""
    print("📚 DEMO 5: Kategori Resep")
    print_separator()
    
    categories = get_all_categories()
    print(f"Total {len(categories)} kategori:")
    for cat in categories:
        print(f"  • {cat}")

def demo_combined_search():
    """Demo: Kombinasi mood dan cuaca"""
    print("🎯🌤️  DEMO 6: Kombinasi Mood & Cuaca")
    print_separator()
    
    mood = "lapar"
    weather = "hujan"
    
    print(f"Mood: {mood}")
    print(f"Cuaca: {weather}")
    
    # Get recipes by mood
    mood_recipes = get_recipes_by_mood(mood)
    # Get recipes by weather
    weather_recipes = get_recipes_by_weather(weather)
    
    # Find intersection (recipes matching both)
    mood_ids = {r['id'] for r in mood_recipes}
    weather_ids = {r['id'] for r in weather_recipes}
    matching_ids = mood_ids & weather_ids
    
    matching_recipes = [r for r in RECIPE_DATABASE if r['id'] in matching_ids]
    
    print(f"\nResep yang cocok untuk mood '{mood}' DAN cuaca '{weather}':")
    if matching_recipes:
        for recipe in matching_recipes:
            print(f"  • {recipe['nama']} - {', '.join(recipe['tags'][:3])}")
    else:
        print("  Tidak ada resep yang match keduanya")
        print(f"\n  Alternatif dari mood '{mood}':")
        for recipe in mood_recipes[:3]:
            print(f"    • {recipe['nama']}")

def demo_recipe_statistics():
    """Demo: Statistik database resep"""
    print("📊 DEMO 7: Statistik Database")
    print_separator()
    
    total_recipes = len(RECIPE_DATABASE)
    categories = get_all_categories()
    
    # Calculate average cooking time (in minutes)
    total_calories = sum(r['kalori'] for r in RECIPE_DATABASE)
    avg_calories = total_calories / total_recipes
    
    # Count by difficulty
    difficulty_count = {}
    for recipe in RECIPE_DATABASE:
        diff = recipe['tingkat_kesulitan']
        difficulty_count[diff] = difficulty_count.get(diff, 0) + 1
    
    print(f"Total Resep: {total_recipes}")
    print(f"Total Kategori: {len(categories)}")
    print(f"Rata-rata Kalori: {avg_calories:.0f} kkal")
    print(f"\nDistribusi Tingkat Kesulitan:")
    for diff, count in difficulty_count.items():
        print(f"  • {diff}: {count} resep")

def demo_mood_analysis():
    """Demo: Analisis mood keywords"""
    print("😊 DEMO 8: Analisis Mood dari Teks")
    print_separator()
    
    from config import MOOD_KEYWORDS
    
    test_sentences = [
        "Aku lagi sedih banget hari ini",
        "Capek kerja, pengen makan yang enak",
        "Lagi senang dan pengen masak yang spesial",
        "Cuaca panas, pengen yang segar"
    ]
    
    for sentence in test_sentences:
        detected_moods = []
        sentence_lower = sentence.lower()
        
        for mood, keywords in MOOD_KEYWORDS.items():
            if any(keyword in sentence_lower for keyword in keywords):
                detected_moods.append(mood)
        
        print(f"Input: \"{sentence}\"")
        print(f"Mood terdeteksi: {', '.join(detected_moods) if detected_moods else 'Tidak ada'}")
        print()

def demo_recipe_recommendation_algorithm():
    """Demo: Algoritma rekomendasi"""
    print("🤖 DEMO 9: Algoritma Rekomendasi")
    print_separator()
    
    moods = ["lapar", "dingin"]
    weather = "hujan"
    
    print(f"Input:")
    print(f"  Moods: {moods}")
    print(f"  Weather: {weather}")
    
    # Get all matching recipes
    recommendations = set()
    for mood in moods:
        mood_recipes = get_recipes_by_mood(mood)
        for recipe in mood_recipes:
            recommendations.add(recipe['id'])
    
    weather_recipes = get_recipes_by_weather(weather)
    for recipe in weather_recipes:
        recommendations.add(recipe['id'])
    
    # Score each recipe
    scored_recipes = []
    for recipe_id in recommendations:
        recipe = next(r for r in RECIPE_DATABASE if r['id'] == recipe_id)
        score = 0
        
        # Mood match (weight: 2)
        for mood in moods:
            if mood in [m.lower() for m in recipe['mood']]:
                score += 2
        
        # Weather match (weight: 1)
        if weather in [c.lower() for c in recipe['cuaca']]:
            score += 1
        
        scored_recipes.append((recipe, score))
    
    # Sort by score
    scored_recipes.sort(key=lambda x: x[1], reverse=True)
    
    print(f"\nTop 5 Rekomendasi (dengan scoring):")
    for i, (recipe, score) in enumerate(scored_recipes[:5], 1):
        print(f"  {i}. {recipe['nama']} - Score: {score}")
        print(f"     Mood tags: {recipe['mood']}")
        print(f"     Weather tags: {recipe['cuaca']}")
        print()

def main():
    """Run all demos"""
    print("\n" + "="*70)
    print(" "*15 + "🍳 MoodMasak Chatbot - Demo Examples 🍳")
    print("="*70)
    
    demos = [
        demo_mood_based_search,
        demo_weather_based_search,
        demo_recipe_detail,
        demo_search_by_keyword,
        demo_categories,
        demo_combined_search,
        demo_recipe_statistics,
        demo_mood_analysis,
        demo_recipe_recommendation_algorithm
    ]
    
    for i, demo in enumerate(demos, 1):
        print(f"\n[{i}/{len(demos)}]")
        demo()
        
        if i < len(demos):
            input("\nTekan Enter untuk lanjut ke demo berikutnya...")
    
    print("\n" + "="*70)
    print("✅ Semua demo selesai!")
    print("\nUntuk menjalankan chatbot lengkap, jalankan: python chatbot.py")
    print("="*70 + "\n")

if __name__ == "__main__":
    main()
