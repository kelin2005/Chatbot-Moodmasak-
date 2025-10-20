"""
Dataset Resep Makanan Lokal Indonesia
Berisi koleksi resep makanan dengan kategori mood dan cuaca
"""

import os
from typing import List

# Import PDF reader untuk load resep dari PDF
try:
    from pdf_reader import get_pdf_recipes
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False

# Import resep manual dari PDF (30 hari)
try:
    from pdf_recipes import PDF_RECIPES
    print(f"[OK] Loaded {len(PDF_RECIPES)} resep dari PDF (30 Hari)")
except ImportError:
    PDF_RECIPES = []
    print("[WARNING] PDF recipes tidak tersedia")

RECIPE_DATABASE = [
    {
        "id": 1,
        "nama": "Soto Ayam",
        "kategori": "Berkuah",
        "mood": ["sedih", "lelah", "sakit", "dingin"],
        "cuaca": ["hujan", "dingin", "berawan"],
        "bahan": [
            "500g ayam",
            "2 liter air",
            "3 siung bawang putih",
            "5 siung bawang merah",
            "2 batang serai",
            "3 lembar daun jeruk",
            "Kunyit, jahe, lengkuas",
            "Mie/bihun, telur rebus, tauge"
        ],
        "cara_masak": [
            "Rebus ayam hingga empuk, angkat dan suwir",
            "Tumis bumbu halus hingga harum",
            "Masukkan bumbu ke kaldu ayam",
            "Tambahkan serai, daun jeruk, masak 30 menit",
            "Sajikan dengan pelengkap"
        ],
        "waktu_masak": "60 menit",
        "tingkat_kesulitan": "Sedang",
        "kalori": 350,
        "tags": ["hangat", "berkuah", "comfort food", "tradisional"]
    },
    {
        "id": 2,
        "nama": "Nasi Goreng Spesial",
        "kategori": "Nasi",
        "mood": ["senang", "lapar", "buru-buru", "energik"],
        "cuaca": ["cerah", "panas", "mendung"],
        "bahan": [
            "3 piring nasi putih",
            "2 butir telur",
            "100g ayam/udang",
            "3 siung bawang putih",
            "5 siung bawang merah",
            "2 sdm kecap manis",
            "Cabai, garam, merica",
            "Daun bawang, tomat, mentimun"
        ],
        "cara_masak": [
            "Tumis bawang putih dan bawang merah hingga harum",
            "Masukkan telur, orak-arik",
            "Tambahkan ayam/udang, masak hingga matang",
            "Masukkan nasi, aduk rata",
            "Tambahkan kecap, garam, merica",
            "Sajikan dengan pelengkap"
        ],
        "waktu_masak": "20 menit",
        "tingkat_kesulitan": "Mudah",
        "kalori": 450,
        "tags": ["cepat", "praktis", "mengenyangkan", "favorit"]
    },
    {
        "id": 3,
        "nama": "Gado-Gado",
        "kategori": "Sayuran",
        "mood": ["sehat", "segar", "diet", "energik"],
        "cuaca": ["panas", "cerah", "terik"],
        "bahan": [
            "Kangkung, kol, tauge",
            "Kentang, wortel rebus",
            "Tahu, tempe goreng",
            "Telur rebus",
            "Bumbu kacang (kacang tanah, cabai, gula merah, asam jawa)",
            "Kerupuk, bawang goreng"
        ],
        "cara_masak": [
            "Rebus sayuran hingga matang",
            "Goreng tahu dan tempe",
            "Buat bumbu kacang: haluskan kacang, cabai, tambahkan air",
            "Masak bumbu kacang dengan gula merah dan asam",
            "Tata sayuran, siram dengan bumbu kacang",
            "Taburi bawang goreng dan kerupuk"
        ],
        "waktu_masak": "40 menit",
        "tingkat_kesulitan": "Sedang",
        "kalori": 380,
        "tags": ["sehat", "sayuran", "bergizi", "segar"]
    },
    {
        "id": 4,
        "nama": "Rendang Daging",
        "kategori": "Daging",
        "mood": ["spesial", "senang", "perayaan", "berkumpul"],
        "cuaca": ["hujan", "dingin", "berawan"],
        "bahan": [
            "1kg daging sapi",
            "1 liter santan kental",
            "10 siung bawang merah",
            "5 siung bawang putih",
            "Cabai merah, lengkuas, jahe, kunyit",
            "Serai, daun jeruk, daun kunyit",
            "Asam kandis, gula merah"
        ],
        "cara_masak": [
            "Haluskan bumbu: bawang merah, putih, cabai, lengkuas, jahe, kunyit",
            "Tumis bumbu halus hingga harum",
            "Masukkan daging, aduk rata",
            "Tuang santan, tambahkan serai, daun jeruk, daun kunyit",
            "Masak dengan api kecil 3-4 jam hingga bumbu meresap dan mengering",
            "Aduk sesekali agar tidak gosong"
        ],
        "waktu_masak": "240 menit",
        "tingkat_kesulitan": "Sulit",
        "kalori": 550,
        "tags": ["istimewa", "tradisional", "kaya rasa", "premium"]
    },
    {
        "id": 5,
        "nama": "Es Cendol",
        "kategori": "Minuman",
        "mood": ["panas", "haus", "segar", "santai"],
        "cuaca": ["panas", "terik", "cerah"],
        "bahan": [
            "100g tepung hunkwe",
            "2 lembar daun pandan",
            "Pewarna hijau alami (daun suji)",
            "200ml santan kental",
            "150g gula merah",
            "Es batu"
        ],
        "cara_masak": [
            "Masak tepung hunkwe dengan air dan daun pandan",
            "Tambahkan pewarna hijau, aduk hingga kental",
            "Cetak cendol dengan cetakan khusus ke air es",
            "Masak gula merah dengan sedikit air hingga larut",
            "Masak santan dengan garam dan daun pandan",
            "Sajikan cendol dengan es, siram santan dan gula merah"
        ],
        "waktu_masak": "30 menit",
        "tingkat_kesulitan": "Mudah",
        "kalori": 250,
        "tags": ["dingin", "manis", "menyegarkan", "dessert"]
    },
    {
        "id": 6,
        "nama": "Bakso Sapi",
        "kategori": "Berkuah",
        "mood": ["lapar", "dingin", "hujan", "comfort"],
        "cuaca": ["hujan", "dingin", "berawan"],
        "bahan": [
            "500g daging sapi giling",
            "100g tepung tapioka",
            "3 siung bawang putih",
            "1 butir telur",
            "Garam, merica, kaldu bubuk",
            "Mie, bihun, sayuran",
            "Kaldu sapi untuk kuah"
        ],
        "cara_masak": [
            "Haluskan daging sapi dengan bawang putih",
            "Campur dengan tepung tapioka, telur, bumbu",
            "Uleni hingga kalis dan elastis",
            "Bentuk bulat-bulat, rebus dalam air mendidih",
            "Bakso matang akan mengapung",
            "Sajikan dengan kuah kaldu, mie, dan sayuran"
        ],
        "waktu_masak": "50 menit",
        "tingkat_kesulitan": "Sedang",
        "kalori": 400,
        "tags": ["hangat", "mengenyangkan", "favorit", "berkuah"]
    },
    {
        "id": 7,
        "nama": "Pecel Lele",
        "kategori": "Ikan",
        "mood": ["lapar", "pedas", "santai", "berkumpul"],
        "cuaca": ["cerah", "panas", "mendung"],
        "bahan": [
            "4 ekor ikan lele",
            "Bumbu kuning (kunyit, bawang putih, ketumbar)",
            "Garam secukupnya",
            "Minyak untuk menggoreng",
            "Sambal terasi",
            "Lalapan (kubis, timun, kemangi, tomat)"
        ],
        "cara_masak": [
            "Bersihkan ikan lele, lumuri dengan bumbu kuning dan garam",
            "Diamkan 30 menit agar bumbu meresap",
            "Goreng lele hingga kering dan renyah",
            "Buat sambal terasi: cabai, terasi, tomat, garam",
            "Sajikan lele goreng dengan sambal dan lalapan"
        ],
        "waktu_masak": "45 menit",
        "tingkat_kesulitan": "Mudah",
        "kalori": 320,
        "tags": ["goreng", "pedas", "renyah", "lalapan"]
    },
    {
        "id": 8,
        "nama": "Sayur Asem",
        "kategori": "Sayuran",
        "mood": ["segar", "sehat", "ringan", "diet"],
        "cuaca": ["panas", "cerah", "terik"],
        "bahan": [
            "Jagung manis, labu siam, kacang panjang",
            "Melinjo, daun melinjo",
            "Kacang tanah",
            "Asam jawa",
            "Gula merah, garam",
            "Cabai rawit (opsional)"
        ],
        "cara_masak": [
            "Rebus air hingga mendidih",
            "Masukkan jagung dan kacang tanah terlebih dahulu",
            "Tambahkan labu siam, kacang panjang, melinjo",
            "Masukkan asam jawa, gula merah, garam",
            "Masak hingga sayuran empuk",
            "Tambahkan daun melinjo, masak sebentar"
        ],
        "waktu_masak": "35 menit",
        "tingkat_kesulitan": "Mudah",
        "kalori": 180,
        "tags": ["sehat", "segar", "asam", "sayuran"]
    },
    {
        "id": 9,
        "nama": "Ayam Geprek",
        "kategori": "Ayam",
        "mood": ["pedas", "lapar", "energik", "marah"],
        "cuaca": ["cerah", "panas", "mendung"],
        "bahan": [
            "4 potong ayam fillet",
            "Tepung bumbu serbaguna",
            "15 buah cabai rawit",
            "5 siung bawang putih",
            "Garam, gula, kaldu bubuk",
            "Minyak untuk menggoreng",
            "Daun jeruk (opsional)"
        ],
        "cara_masak": [
            "Marinasi ayam dengan garam dan merica",
            "Lumuri ayam dengan tepung bumbu",
            "Goreng ayam hingga kering dan renyah",
            "Ulek cabai rawit dan bawang putih kasar",
            "Tambahkan garam, gula, kaldu bubuk ke sambal",
            "Geprek ayam goreng dengan sambal, sajikan"
        ],
        "waktu_masak": "30 menit",
        "tingkat_kesulitan": "Mudah",
        "kalori": 420,
        "tags": ["pedas", "renyah", "viral", "modern"]
    },
    {
        "id": 10,
        "nama": "Bubur Ayam",
        "kategori": "Bubur",
        "mood": ["sakit", "lelah", "pagi", "comfort"],
        "cuaca": ["hujan", "dingin", "berawan"],
        "bahan": [
            "200g beras",
            "300g ayam fillet",
            "2 liter air/kaldu ayam",
            "Bawang goreng, seledri",
            "Kecap asin, kecap manis",
            "Kerupuk, cakwe (opsional)",
            "Sambal (opsional)"
        ],
        "cara_masak": [
            "Rebus beras dengan air/kaldu hingga menjadi bubur",
            "Rebus ayam terpisah, suwir-suwir",
            "Tumis bawang putih, masukkan ayam suwir",
            "Tambahkan kecap asin dan manis",
            "Sajikan bubur dengan topping ayam, bawang goreng, seledri",
            "Tambahkan kerupuk dan sambal sesuai selera"
        ],
        "waktu_masak": "45 menit",
        "tingkat_kesulitan": "Mudah",
        "kalori": 300,
        "tags": ["lembut", "hangat", "comfort food", "sarapan"]
    },
    {
        "id": 11,
        "nama": "Sate Ayam",
        "kategori": "Ayam",
        "mood": ["senang", "berkumpul", "perayaan", "santai"],
        "cuaca": ["cerah", "panas", "mendung"],
        "bahan": [
            "500g daging ayam potong dadu",
            "Bumbu marinasi (kecap manis, bawang putih, ketumbar)",
            "Tusuk sate",
            "Bumbu kacang untuk saus",
            "Kecap manis",
            "Bawang merah, cabai rawit (pelengkap)"
        ],
        "cara_masak": [
            "Marinasi ayam dengan bumbu minimal 1 jam",
            "Tusuk ayam ke tusuk sate",
            "Bakar sate sambil diolesi bumbu kecap",
            "Balik-balik hingga matang dan kecoklatan",
            "Buat bumbu kacang: haluskan kacang, tambahkan kecap, air",
            "Sajikan sate dengan bumbu kacang, lontong, dan pelengkap"
        ],
        "waktu_masak": "40 menit",
        "tingkat_kesulitan": "Sedang",
        "kalori": 380,
        "tags": ["bakar", "manis", "favorit", "street food"]
    },
    {
        "id": 12,
        "nama": "Rawon",
        "kategori": "Berkuah",
        "mood": ["lapar", "dingin", "istimewa", "tradisional"],
        "cuaca": ["hujan", "dingin", "berawan"],
        "bahan": [
            "500g daging sapi",
            "5 buah kluwek",
            "Bawang merah, bawang putih, kemiri",
            "Lengkuas, serai, daun salam, daun jeruk",
            "Garam, gula, kaldu bubuk",
            "Tauge, telur asin, sambal (pelengkap)"
        ],
        "cara_masak": [
            "Rebus daging sapi hingga empuk",
            "Haluskan bumbu: kluwek, bawang merah, putih, kemiri",
            "Tumis bumbu halus hingga harum",
            "Masukkan bumbu ke kaldu daging",
            "Tambahkan lengkuas, serai, daun salam, daun jeruk",
            "Masak hingga bumbu meresap, sajikan dengan pelengkap"
        ],
        "waktu_masak": "90 menit",
        "tingkat_kesulitan": "Sedang",
        "kalori": 420,
        "tags": ["hitam", "khas", "berkuah", "jawa timur"]
    }
]


def get_recipes_by_mood(mood):
    """Mendapatkan resep berdasarkan mood pengguna"""
    mood_lower = mood.lower()
    return [recipe for recipe in RECIPE_DATABASE if mood_lower in [m.lower() for m in recipe['mood']]]


def get_recipes_by_weather(weather):
    """Mendapatkan resep berdasarkan cuaca"""
    weather_lower = weather.lower()
    return [recipe for recipe in RECIPE_DATABASE if weather_lower in [c.lower() for c in recipe['cuaca']]]


def get_recipe_by_id(recipe_id):
    """Mendapatkan resep berdasarkan ID"""
    for recipe in RECIPE_DATABASE:
        if recipe['id'] == recipe_id:
            return recipe
    return None


def get_recipe_by_name(name):
    """Mendapatkan resep berdasarkan nama"""
    name_lower = name.lower()
    for recipe in RECIPE_DATABASE:
        if name_lower in recipe['nama'].lower():
            return recipe
    return None


def search_recipes(keyword):
    """Mencari resep berdasarkan keyword"""
    keyword_lower = keyword.lower()
    results = []
    for recipe in RECIPE_DATABASE:
        if (keyword_lower in recipe['nama'].lower() or
            keyword_lower in recipe['kategori'].lower() or
            any(keyword_lower in tag.lower() for tag in recipe['tags'])):
            results.append(recipe)
    return results


def get_all_categories():
    """Mendapatkan semua kategori resep"""
    categories = set()
    for recipe in RECIPE_DATABASE:
        categories.add(recipe['kategori'])
    return sorted(list(categories))


def get_recipes_by_category(category):
    """Mendapatkan resep berdasarkan kategori"""
    category_lower = category.lower()
    return [recipe for recipe in RECIPE_DATABASE if recipe['kategori'].lower() == category_lower]


def format_recipe_detail(recipe):
    """Format detail resep untuk ditampilkan"""
    if not recipe:
        return "Resep tidak ditemukan."
    
    detail = f"""
🍳 **{recipe['nama']}**
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📋 **Informasi:**
   • Kategori: {recipe['kategori']}
   • Waktu Masak: {recipe['waktu_masak']}
   • Tingkat Kesulitan: {recipe['tingkat_kesulitan']}
   • Kalori: {recipe['kalori']} kkal
   • Tags: {', '.join(recipe['tags'])}

🥘 **Bahan-bahan:**
"""
    for bahan in recipe['bahan']:
        detail += f"   • {bahan}\n"
    
    detail += "\n👨‍🍳 **Cara Memasak:**\n"
    for i, cara in enumerate(recipe['cara_masak'], 1):
        detail += f"   {i}. {cara}\n"
    
    return detail


def get_recipe_summary(recipe):
    """Mendapatkan ringkasan resep"""
    if not recipe:
        return "Resep tidak ditemukan."
    
    return f"{recipe['nama']} ({recipe['kategori']}) - {recipe['waktu_masak']}, {recipe['tingkat_kesulitan']}, {recipe['kalori']} kkal"


# ==================== PDF INTEGRATION ====================

def load_pdf_recipes(pdf_path: str = "ref-simple-resep-30-hari.pdf") -> List:
    """
    Load resep dari file PDF dan tambahkan ke database
    
    Args:
        pdf_path: Path ke file PDF
        
    Returns:
        List of recipes from PDF
    """
    if not PDF_AVAILABLE:
        print("⚠️  PDF reader tidak tersedia")
        return []
    
    if not os.path.exists(pdf_path):
        print(f"⚠️  File PDF tidak ditemukan: {pdf_path}")
        return []
    
    try:
        pdf_recipes = get_pdf_recipes(pdf_path)
        print(f"✅ Berhasil load {len(pdf_recipes)} resep dari PDF")
        return pdf_recipes
    except Exception as e:
        print(f"❌ Error loading PDF recipes: {e}")
        return []


def get_all_recipes_with_pdf(pdf_path: str = "ref-simple-resep-30-hari.pdf") -> List:
    """
    Mendapatkan semua resep (built-in + PDF)
    
    Args:
        pdf_path: Path ke file PDF
        
    Returns:
        Combined list of all recipes
    """
    all_recipes = RECIPE_DATABASE.copy()
    
    # Tambahkan resep dari PDF
    pdf_recipes = load_pdf_recipes(pdf_path)
    if pdf_recipes:
        all_recipes.extend(pdf_recipes)
    
    return all_recipes


def initialize_with_pdf(pdf_path: str = "ref-simple-resep-30-hari.pdf"):
    """
    Inisialisasi database dengan resep dari PDF
    Menggabungkan RECIPE_DATABASE dengan resep dari PDF
    
    Args:
        pdf_path: Path ke file PDF
    """
    global RECIPE_DATABASE
    
    pdf_recipes = load_pdf_recipes(pdf_path)
    if pdf_recipes:
        # Tambahkan resep PDF ke database
        RECIPE_DATABASE.extend(pdf_recipes)
        print(f"📚 Total resep sekarang: {len(RECIPE_DATABASE)}")
    else:
        print(f"📚 Menggunakan {len(RECIPE_DATABASE)} resep built-in")


# Auto-load resep dari PDF (30 hari) ke database
if PDF_RECIPES:
    RECIPE_DATABASE.extend(PDF_RECIPES)
    print(f"[INFO] Total resep tersedia: {len(RECIPE_DATABASE)} (12 built-in + {len(PDF_RECIPES)} dari PDF)")

# Auto-load PDF saat module di-import (opsional)
# Uncomment baris di bawah untuk auto-load PDF dengan OCR
# initialize_with_pdf()
