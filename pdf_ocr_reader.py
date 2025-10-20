"""
PDF OCR Reader
Membaca PDF yang berisi gambar/scan menggunakan OCR (Optical Character Recognition)
"""

import os
from typing import List, Dict
from pdf2image import convert_from_path
import pytesseract

# PENTING: Set path ke Tesseract executable
# Download Tesseract dari: https://github.com/UB-Mannheim/tesseract/wiki
# Setelah install, set path di bawah ini
TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Cek apakah Tesseract sudah terinstall
if os.path.exists(TESSERACT_PATH):
    pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH
    TESSERACT_AVAILABLE = True
else:
    TESSERACT_AVAILABLE = False
    print("WARNING: Tesseract OCR belum terinstall!")
    print("Download dari: https://github.com/UB-Mannheim/tesseract/wiki")

def read_pdf_with_ocr(pdf_path: str, language: str = 'ind+eng') -> str:
    """
    Membaca PDF menggunakan OCR
    
    Args:
        pdf_path: Path ke file PDF
        language: Bahasa OCR ('ind' untuk Indonesia, 'eng' untuk English)
        
    Returns:
        String berisi teks hasil OCR
    """
    if not TESSERACT_AVAILABLE:
        print("ERROR: Tesseract OCR tidak tersedia")
        print("Install Tesseract terlebih dahulu:")
        print("1. Download: https://github.com/UB-Mannheim/tesseract/wiki")
        print("2. Install ke C:\\Program Files\\Tesseract-OCR")
        print("3. Jalankan script ini lagi")
        return ""
    
    if not os.path.exists(pdf_path):
        print(f"ERROR: File tidak ditemukan: {pdf_path}")
        return ""
    
    try:
        print(f"Membaca PDF: {pdf_path}")
        print("Ini mungkin memakan waktu beberapa menit...")
        
        # Convert PDF ke gambar
        print("Step 1: Mengkonversi PDF ke gambar...")
        images = convert_from_path(pdf_path, dpi=300)
        print(f"  - Ditemukan {len(images)} halaman")
        
        # OCR setiap halaman
        print("Step 2: Melakukan OCR pada setiap halaman...")
        full_text = ""
        
        for i, image in enumerate(images, 1):
            print(f"  - Memproses halaman {i}/{len(images)}...")
            
            # Lakukan OCR
            text = pytesseract.image_to_string(image, lang=language)
            full_text += f"\n\n--- HALAMAN {i} ---\n\n"
            full_text += text
        
        print("Selesai!")
        return full_text
        
    except Exception as e:
        print(f"ERROR: {e}")
        return ""

def save_ocr_result(text: str, output_file: str = "pdf_ocr_result.txt"):
    """
    Simpan hasil OCR ke file
    
    Args:
        text: Teks hasil OCR
        output_file: Nama file output
    """
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(text)
        print(f"Hasil OCR disimpan ke: {output_file}")
    except Exception as e:
        print(f"ERROR menyimpan file: {e}")

def extract_recipes_from_ocr_text(text: str) -> List[Dict]:
    """
    Ekstrak resep dari hasil OCR
    
    Args:
        text: Teks hasil OCR
        
    Returns:
        List of recipe dictionaries
    """
    # Import fungsi parsing dari pdf_reader
    from pdf_reader import extract_recipes_from_pdf, parse_recipe_section
    
    # Gunakan fungsi yang sama untuk parsing
    # Tapi kali ini dari teks OCR, bukan dari PyPDF2
    recipes = []
    
    # Split berdasarkan halaman atau pola resep
    sections = text.split("--- HALAMAN")
    
    for idx, section in enumerate(sections, 1):
        if len(section.strip()) < 100:
            continue
        
        # Coba parse sebagai resep
        recipe = parse_recipe_section(section, idx + 100)
        if recipe:
            recipes.append(recipe)
    
    return recipes

# ==================== MAIN FUNCTION ====================

def process_pdf_with_ocr(pdf_path: str = "ref-simple-resep-30-hari.pdf"):
    """
    Fungsi utama untuk memproses PDF dengan OCR
    
    Args:
        pdf_path: Path ke file PDF
    """
    print("=" * 60)
    print("PDF OCR READER - MoodMasak Chatbot")
    print("=" * 60)
    
    # Baca PDF dengan OCR
    text = read_pdf_with_ocr(pdf_path)
    
    if not text:
        print("\nGagal membaca PDF")
        return
    
    # Simpan hasil OCR
    save_ocr_result(text)
    
    # Tampilkan preview
    print("\n" + "=" * 60)
    print("PREVIEW HASIL OCR (500 karakter pertama):")
    print("=" * 60)
    print(text[:500])
    print("\n...")
    
    # Ekstrak resep
    print("\n" + "=" * 60)
    print("EKSTRAK RESEP:")
    print("=" * 60)
    
    recipes = extract_recipes_from_ocr_text(text)
    
    if recipes:
        print(f"\nBerhasil mengekstrak {len(recipes)} resep!")
        print("\nContoh resep pertama:")
        print(f"  Nama: {recipes[0]['nama']}")
        print(f"  Kategori: {recipes[0]['kategori']}")
        print(f"  Bahan: {len(recipes[0]['bahan'])} items")
        
        # Simpan resep ke file Python
        save_recipes_to_python(recipes)
    else:
        print("\nTidak ada resep yang berhasil diekstrak")
        print("Silakan edit file pdf_ocr_result.txt secara manual")

def save_recipes_to_python(recipes: List[Dict], output_file: str = "ocr_recipes.py"):
    """
    Simpan resep ke file Python
    
    Args:
        recipes: List of recipe dictionaries
        output_file: Nama file output
    """
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write('"""\n')
            f.write('Resep dari PDF (hasil OCR)\n')
            f.write('Auto-generated by pdf_ocr_reader.py\n')
            f.write('"""\n\n')
            f.write('OCR_RECIPES = [\n')
            
            for recipe in recipes:
                f.write('    {\n')
                for key, value in recipe.items():
                    if isinstance(value, str):
                        f.write(f'        "{key}": "{value}",\n')
                    elif isinstance(value, list):
                        f.write(f'        "{key}": {value},\n')
                    else:
                        f.write(f'        "{key}": {value},\n')
                f.write('    },\n')
            
            f.write(']\n')
        
        print(f"\nResep disimpan ke: {output_file}")
        print("Anda bisa import file ini di recipe_dataset.py")
        
    except Exception as e:
        print(f"ERROR menyimpan resep: {e}")

# ==================== TESTING ====================

if __name__ == "__main__":
    # Cek Tesseract
    if not TESSERACT_AVAILABLE:
        print("\n" + "=" * 60)
        print("TESSERACT OCR BELUM TERINSTALL")
        print("=" * 60)
        print("\nLangkah-langkah install:")
        print("1. Download Tesseract OCR:")
        print("   https://github.com/UB-Mannheim/tesseract/wiki")
        print("\n2. Install ke: C:\\Program Files\\Tesseract-OCR")
        print("\n3. Jalankan script ini lagi")
        print("\n" + "=" * 60)
    else:
        # Proses PDF
        process_pdf_with_ocr("ref-simple-resep-30-hari.pdf")
