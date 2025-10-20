"""
Script untuk melihat isi PDF dan membantu parsing
"""

from pdf_reader import read_pdf

# Baca PDF
pdf_path = "ref-simple-resep-30-hari.pdf"
text = read_pdf(pdf_path)

if text:
    print("=" * 60)
    print("ISI PDF (1000 karakter pertama):")
    print("=" * 60)
    print(text[:1000])
    print("\n" + "=" * 60)
    print(f"Total karakter: {len(text)}")
    print("=" * 60)
    
    # Simpan ke file text untuk analisis
    with open("pdf_content.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print("\n✅ Isi PDF disimpan ke pdf_content.txt")
else:
    print("❌ Gagal membaca PDF")
