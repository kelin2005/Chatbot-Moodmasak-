"""
PDF Reader Module
Modul untuk membaca dan mengekstrak resep dari file PDF
"""

import PyPDF2
import re
from typing import List, Dict, Optional

def read_pdf(pdf_path: str) -> str:
    """
    Membaca seluruh teks dari file PDF
    
    Args:
        pdf_path: Path ke file PDF
        
    Returns:
        String berisi seluruh teks dari PDF
    """
    try:
        with open(pdf_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            text = ""
            
            # Ekstrak teks dari setiap halaman
            for page_num in range(len(pdf_reader.pages)):
                page = pdf_reader.pages[page_num]
                text += page.extract_text() + "\n"
            
            return text
    except Exception as e:
        print(f"Error membaca PDF: {e}")
        return ""

def extract_recipes_from_pdf(pdf_path: str) -> List[Dict]:
    """
    Mengekstrak resep dari PDF dan mengkonversi ke format database
    
    Args:
        pdf_path: Path ke file PDF
        
    Returns:
        List of recipe dictionaries
    """
    text = read_pdf(pdf_path)
    if not text:
        return []
    
    recipes = []
    
    # Split berdasarkan pola yang umum untuk pemisah resep
    # Sesuaikan pattern ini dengan format PDF Anda
    recipe_sections = re.split(r'\n(?=Resep \d+|Hari \d+|Day \d+)', text)
    
    for idx, section in enumerate(recipe_sections, 1):
        if len(section.strip()) < 50:  # Skip section yang terlalu pendek
            continue
        
        recipe = parse_recipe_section(section, idx)
        if recipe:
            recipes.append(recipe)
    
    return recipes

def parse_recipe_section(text: str, recipe_id: int) -> Optional[Dict]:
    """
    Parse satu section resep menjadi dictionary
    
    Args:
        text: Teks section resep
        recipe_id: ID untuk resep
        
    Returns:
        Dictionary berisi data resep
    """
    try:
        # Ekstrak nama resep (biasanya di baris pertama atau setelah "Resep:")
        nama_match = re.search(r'(?:Resep|Nama|Judul)[:\s]+([^\n]+)', text, re.IGNORECASE)
        if not nama_match:
            # Coba ambil baris pertama yang tidak kosong
            lines = [l.strip() for l in text.split('\n') if l.strip()]
            nama = lines[0] if lines else f"Resep {recipe_id}"
        else:
            nama = nama_match.group(1).strip()
        
        # Ekstrak bahan-bahan
        bahan = extract_ingredients(text)
        
        # Ekstrak cara memasak
        cara_masak = extract_cooking_steps(text)
        
        # Ekstrak kategori (jika ada)
        kategori = extract_category(text)
        
        # Ekstrak waktu masak (jika ada)
        waktu_masak = extract_cooking_time(text)
        
        # Ekstrak tingkat kesulitan (jika ada)
        tingkat_kesulitan = extract_difficulty(text)
        
        # Deteksi mood dan cuaca berdasarkan keywords dalam teks
        mood = detect_mood_from_text(text)
        cuaca = detect_weather_from_text(text)
        
        # Buat tags berdasarkan konten
        tags = generate_tags(text, nama)
        
        recipe = {
            "id": recipe_id + 100,  # Offset untuk membedakan dari resep existing
            "nama": nama,
            "kategori": kategori,
            "mood": mood,
            "cuaca": cuaca,
            "bahan": bahan,
            "cara_masak": cara_masak,
            "waktu_masak": waktu_masak,
            "tingkat_kesulitan": tingkat_kesulitan,
            "kalori": 300,  # Default, bisa diupdate manual
            "tags": tags
        }
        
        return recipe
        
    except Exception as e:
        print(f"Error parsing recipe section: {e}")
        return None

def extract_ingredients(text: str) -> List[str]:
    """Ekstrak daftar bahan dari teks"""
    bahan = []
    
    # Cari section bahan
    bahan_section = re.search(r'(?:Bahan[- ]?bahan|Ingredients)[:\s]+(.*?)(?=Cara|Langkah|Steps|Instruksi|\n\n\n)', 
                              text, re.IGNORECASE | re.DOTALL)
    
    if bahan_section:
        bahan_text = bahan_section.group(1)
        # Split by newline dan filter yang valid
        lines = bahan_text.split('\n')
        for line in lines:
            line = line.strip()
            # Filter baris yang seperti bahan (biasanya dimulai dengan angka, bullet, atau dash)
            if line and (re.match(r'^[\d\-•\*]', line) or len(line) > 5):
                # Bersihkan prefix
                clean_line = re.sub(r'^[\d\-•\*\.\)]+\s*', '', line)
                if clean_line:
                    bahan.append(clean_line)
    
    # Jika tidak ada bahan ditemukan, return default
    if not bahan:
        bahan = ["Lihat PDF untuk detail bahan"]
    
    return bahan[:15]  # Limit 15 bahan

def extract_cooking_steps(text: str) -> List[str]:
    """Ekstrak langkah-langkah memasak dari teks"""
    steps = []
    
    # Cari section cara masak
    steps_section = re.search(r'(?:Cara|Langkah|Steps|Instruksi)[:\s]+(.*?)(?=\n\n\n|$)', 
                             text, re.IGNORECASE | re.DOTALL)
    
    if steps_section:
        steps_text = steps_section.group(1)
        lines = steps_text.split('\n')
        for line in lines:
            line = line.strip()
            if line and (re.match(r'^[\d\-•\*]', line) or len(line) > 10):
                clean_line = re.sub(r'^[\d\-•\*\.\)]+\s*', '', line)
                if clean_line:
                    steps.append(clean_line)
    
    if not steps:
        steps = ["Lihat PDF untuk detail cara memasak"]
    
    return steps[:10]  # Limit 10 steps

def extract_category(text: str) -> str:
    """Ekstrak kategori resep"""
    categories = {
        'berkuah': ['soto', 'sup', 'bakso', 'kuah', 'soup'],
        'nasi': ['nasi', 'rice', 'goreng'],
        'sayuran': ['sayur', 'vegetable', 'salad', 'gado'],
        'daging': ['daging', 'beef', 'rendang', 'steak'],
        'ayam': ['ayam', 'chicken'],
        'ikan': ['ikan', 'fish', 'lele', 'salmon'],
        'minuman': ['es', 'juice', 'drink', 'minuman'],
        'dessert': ['dessert', 'kue', 'cake', 'manis']
    }
    
    text_lower = text.lower()
    for category, keywords in categories.items():
        if any(keyword in text_lower for keyword in keywords):
            return category.title()
    
    return "Umum"

def extract_cooking_time(text: str) -> str:
    """Ekstrak waktu memasak"""
    time_match = re.search(r'(\d+)\s*(?:menit|minutes|jam|hours)', text, re.IGNORECASE)
    if time_match:
        return time_match.group(0)
    return "30 menit"

def extract_difficulty(text: str) -> str:
    """Ekstrak tingkat kesulitan"""
    text_lower = text.lower()
    if any(word in text_lower for word in ['mudah', 'easy', 'simple', 'gampang']):
        return "Mudah"
    elif any(word in text_lower for word in ['sulit', 'hard', 'difficult', 'susah']):
        return "Sulit"
    else:
        return "Sedang"

def detect_mood_from_text(text: str) -> List[str]:
    """Deteksi mood yang cocok dari teks resep"""
    mood_keywords = {
        "senang": ["perayaan", "pesta", "special", "istimewa"],
        "sedih": ["comfort", "hangat", "nyaman"],
        "lelah": ["praktis", "cepat", "mudah", "simple"],
        "lapar": ["mengenyangkan", "porsi besar", "filling"],
        "sakit": ["sehat", "bergizi", "nutritious"],
        "energik": ["fresh", "segar", "light"],
        "santai": ["santai", "weekend", "leisure"]
    }
    
    detected_moods = []
    text_lower = text.lower()
    
    for mood, keywords in mood_keywords.items():
        if any(keyword in text_lower for keyword in keywords):
            detected_moods.append(mood)
    
    # Default moods jika tidak ada yang terdeteksi
    if not detected_moods:
        detected_moods = ["senang", "lapar"]
    
    return detected_moods

def detect_weather_from_text(text: str) -> List[str]:
    """Deteksi cuaca yang cocok dari teks resep"""
    weather_keywords = {
        "hujan": ["hangat", "berkuah", "soup", "warm"],
        "dingin": ["hangat", "panas", "hot", "warm"],
        "panas": ["dingin", "segar", "cold", "fresh", "es"],
        "cerah": ["fresh", "segar", "light"]
    }
    
    detected_weather = []
    text_lower = text.lower()
    
    for weather, keywords in weather_keywords.items():
        if any(keyword in text_lower for keyword in keywords):
            detected_weather.append(weather)
    
    if not detected_weather:
        detected_weather = ["cerah", "berawan"]
    
    return detected_weather

def generate_tags(text: str, nama: str) -> List[str]:
    """Generate tags untuk resep"""
    tags = []
    text_lower = text.lower()
    nama_lower = nama.lower()
    
    # Tags berdasarkan keywords
    tag_keywords = {
        "pedas": ["pedas", "spicy", "cabai", "chili"],
        "manis": ["manis", "sweet", "gula"],
        "sehat": ["sehat", "healthy", "bergizi"],
        "tradisional": ["tradisional", "traditional", "khas"],
        "modern": ["modern", "fusion", "contemporary"],
        "cepat": ["cepat", "quick", "fast", "praktis"],
        "premium": ["premium", "mewah", "special", "istimewa"]
    }
    
    for tag, keywords in tag_keywords.items():
        if any(keyword in text_lower or keyword in nama_lower for keyword in keywords):
            tags.append(tag)
    
    # Tambah tag dari kategori
    if not tags:
        tags = ["lezat", "favorit"]
    
    return tags[:5]  # Limit 5 tags

def get_pdf_recipes(pdf_path: str = "ref-simple-resep-30-hari.pdf") -> List[Dict]:
    """
    Fungsi utama untuk mendapatkan resep dari PDF
    
    Args:
        pdf_path: Path ke file PDF
        
    Returns:
        List of recipe dictionaries
    """
    try:
        recipes = extract_recipes_from_pdf(pdf_path)
        print(f"✅ Berhasil mengekstrak {len(recipes)} resep dari PDF")
        return recipes
    except Exception as e:
        print(f"❌ Error membaca PDF: {e}")
        return []

# Test function
if __name__ == "__main__":
    # Test baca PDF
    pdf_path = "ref-simple-resep-30-hari.pdf"
    recipes = get_pdf_recipes(pdf_path)
    
    if recipes:
        print(f"\n📚 Total resep ditemukan: {len(recipes)}")
        print("\n🍳 Contoh resep pertama:")
        print(f"Nama: {recipes[0]['nama']}")
        print(f"Kategori: {recipes[0]['kategori']}")
        print(f"Bahan: {len(recipes[0]['bahan'])} items")
        print(f"Langkah: {len(recipes[0]['cara_masak'])} steps")
