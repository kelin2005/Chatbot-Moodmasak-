from recipe_dataset import RECIPE_DATABASE, get_recipes_by_mood

print(f"Total resep tersedia: {len(RECIPE_DATABASE)}")
print(f"\nResep pertama: {RECIPE_DATABASE[0]['nama']}")
print(f"Resep terakhir: {RECIPE_DATABASE[-1]['nama']}")

print("\n=== Test Rekomendasi Berdasarkan Mood ===")
mood_test = "lapar"
recipes = get_recipes_by_mood(mood_test)
print(f"\nResep untuk mood '{mood_test}': {len(recipes)} resep")
for i, recipe in enumerate(recipes[:5], 1):
    print(f"{i}. {recipe['nama']} ({recipe['kategori']})")
