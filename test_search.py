from recipe_dataset import search_recipes

results = search_recipes('soto ayam')
print(f'Found {len(results)} results for "soto ayam"')
for r in results:
    print(f'- {r["nama"]}')

results2 = search_recipes('resep soto ayam dong')
print(f'\nFound {len(results2)} results for "resep soto ayam dong"')
for r in results2:
    print(f'- {r["nama"]}')
