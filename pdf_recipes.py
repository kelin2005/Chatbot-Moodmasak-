"""
Resep dari PDF: ref-simple-resep-30-hari.pdf
30 Resep Sederhana untuk 30 Hari
"""

PDF_RECIPES = [
    # Hari 1-5: Resep Nasi
    {
        "id": 101,
        "nama": "Nasi Goreng Kampung",
        "kategori": "Nasi",
        "mood": ["lapar", "buru-buru", "senang"],
        "cuaca": ["cerah", "mendung", "panas"],
        "bahan": [
            "3 piring nasi putih dingin",
            "2 butir telur",
            "3 siung bawang putih, cincang",
            "5 siung bawang merah, iris",
            "2 sdm kecap manis",
            "1 sdm saus tiram",
            "Cabai rawit sesuai selera",
            "Daun bawang, iris",
            "Garam dan merica secukupnya"
        ],
        "cara_masak": [
            "Panaskan minyak, tumis bawang putih dan bawang merah hingga harum",
            "Masukkan cabai, aduk rata",
            "Masukkan telur, orak-arik hingga setengah matang",
            "Tambahkan nasi, aduk rata dengan bumbu",
            "Tuang kecap manis dan saus tiram, aduk merata",
            "Beri garam dan merica, koreksi rasa",
            "Tambahkan daun bawang, aduk sebentar",
            "Angkat dan sajikan hangat"
        ],
        "waktu_masak": "20 menit",
        "tingkat_kesulitan": "Mudah",
        "kalori": 450,
        "tags": ["praktis", "cepat", "30-hari", "favorit"]
    },
    {
        "id": 102,
        "nama": "Nasi Uduk Sederhana",
        "kategori": "Nasi",
        "mood": ["senang", "santai", "lapar"],
        "cuaca": ["cerah", "mendung"],
        "bahan": [
            "2 cup beras",
            "400 ml santan",
            "2 lembar daun salam",
            "2 batang serai, memarkan",
            "1 sdt garam",
            "Bawang goreng untuk taburan"
        ],
        "cara_masak": [
            "Cuci beras hingga bersih",
            "Campur santan, daun salam, serai, dan garam",
            "Masak nasi dengan campuran santan di rice cooker",
            "Tunggu hingga matang",
            "Sajikan dengan bawang goreng"
        ],
        "waktu_masak": "40 menit",
        "tingkat_kesulitan": "Mudah",
        "kalori": 380,
        "tags": ["tradisional", "gurih", "30-hari"]
    },
    
    # Hari 6-10: Resep Berkuah
    {
        "id": 103,
        "nama": "Sop Ayam Bening",
        "kategori": "Berkuah",
        "mood": ["sedih", "sakit", "lelah", "dingin"],
        "cuaca": ["hujan", "dingin", "berawan"],
        "bahan": [
            "300g ayam, potong",
            "2 wortel, potong",
            "2 kentang, potong dadu",
            "1 batang daun bawang",
            "1 batang seledri",
            "3 siung bawang putih",
            "1 liter air",
            "Garam, merica, kaldu bubuk"
        ],
        "cara_masak": [
            "Rebus ayam dengan air hingga mendidih",
            "Buang busa yang muncul",
            "Tumis bawang putih hingga harum, masukkan ke kuah",
            "Tambahkan wortel dan kentang",
            "Masak hingga sayuran empuk",
            "Beri garam, merica, dan kaldu bubuk",
            "Tambahkan daun bawang dan seledri",
            "Angkat dan sajikan hangat"
        ],
        "waktu_masak": "45 menit",
        "tingkat_kesulitan": "Mudah",
        "kalori": 280,
        "tags": ["hangat", "sehat", "comfort-food", "30-hari"]
    },
    {
        "id": 104,
        "nama": "Sayur Asem Jakarta",
        "kategori": "Berkuah",
        "mood": ["segar", "sehat", "lapar"],
        "cuaca": ["panas", "cerah"],
        "bahan": [
            "100g kacang panjang",
            "2 buah jagung manis, potong",
            "100g labu siam, potong",
            "3 buah cabai rawit",
            "2 sdm asam jawa",
            "Gula merah secukupnya",
            "Garam secukupnya",
            "1 liter air"
        ],
        "cara_masak": [
            "Rebus air hingga mendidih",
            "Masukkan jagung, masak 10 menit",
            "Tambahkan labu siam dan kacang panjang",
            "Masukkan asam jawa, gula merah, garam",
            "Tambahkan cabai rawit",
            "Masak hingga sayuran empuk",
            "Koreksi rasa, angkat dan sajikan"
        ],
        "waktu_masak": "30 menit",
        "tingkat_kesulitan": "Mudah",
        "kalori": 150,
        "tags": ["segar", "asam", "sehat", "30-hari"]
    },
    
    # Hari 11-15: Resep Ayam
    {
        "id": 105,
        "nama": "Ayam Goreng Tepung Crispy",
        "kategori": "Ayam",
        "mood": ["senang", "lapar", "energik"],
        "cuaca": ["cerah", "panas"],
        "bahan": [
            "500g ayam, potong",
            "200g tepung terigu",
            "50g tepung beras",
            "2 siung bawang putih, haluskan",
            "1 sdt ketumbar bubuk",
            "Garam dan merica",
            "Air es secukupnya",
            "Minyak untuk menggoreng"
        ],
        "cara_masak": [
            "Lumuri ayam dengan bawang putih, garam, merica",
            "Diamkan 30 menit",
            "Campur tepung terigu, tepung beras, ketumbar",
            "Celupkan ayam ke air es, lalu gulingkan di tepung",
            "Ulangi 2x untuk hasil lebih crispy",
            "Goreng dengan minyak panas hingga kecoklatan",
            "Tiriskan dan sajikan"
        ],
        "waktu_masak": "50 menit",
        "tingkat_kesulitan": "Sedang",
        "kalori": 420,
        "tags": ["crispy", "gurih", "favorit", "30-hari"]
    },
    {
        "id": 106,
        "nama": "Ayam Kecap Manis",
        "kategori": "Ayam",
        "mood": ["senang", "lapar", "santai"],
        "cuaca": ["cerah", "mendung"],
        "bahan": [
            "500g ayam, potong",
            "5 sdm kecap manis",
            "3 siung bawang putih",
            "5 siung bawang merah",
            "2 cm jahe",
            "2 sdm saus tiram",
            "1 sdm minyak wijen",
            "Garam dan merica"
        ],
        "cara_masak": [
            "Haluskan bawang putih, bawang merah, jahe",
            "Tumis bumbu halus hingga harum",
            "Masukkan ayam, masak hingga berubah warna",
            "Tuang kecap manis dan saus tiram",
            "Tambahkan sedikit air, masak hingga ayam empuk",
            "Beri minyak wijen, aduk rata",
            "Koreksi rasa, angkat dan sajikan"
        ],
        "waktu_masak": "40 menit",
        "tingkat_kesulitan": "Mudah",
        "kalori": 380,
        "tags": ["manis", "gurih", "praktis", "30-hari"]
    },
    
    # Hari 16-20: Resep Sayuran
    {
        "id": 107,
        "nama": "Tumis Kangkung Terasi",
        "kategori": "Sayuran",
        "mood": ["sehat", "segar", "lapar"],
        "cuaca": ["panas", "cerah"],
        "bahan": [
            "2 ikat kangkung, siangi",
            "3 siung bawang putih, iris",
            "5 buah cabai rawit",
            "1 sdt terasi bakar",
            "1 sdm saus tiram",
            "Garam dan gula secukupnya"
        ],
        "cara_masak": [
            "Panaskan minyak, tumis bawang putih dan cabai",
            "Masukkan terasi, aduk rata",
            "Tambahkan kangkung, aduk cepat dengan api besar",
            "Beri saus tiram, garam, dan gula",
            "Masak hingga kangkung layu tapi masih renyah",
            "Angkat dan sajikan segera"
        ],
        "waktu_masak": "15 menit",
        "tingkat_kesulitan": "Mudah",
        "kalori": 120,
        "tags": ["cepat", "sehat", "pedas", "30-hari"]
    },
    {
        "id": 108,
        "nama": "Capcay Kuah",
        "kategori": "Sayuran",
        "mood": ["sehat", "segar", "lapar"],
        "cuaca": ["hujan", "dingin"],
        "bahan": [
            "100g sawi putih, potong",
            "100g wortel, iris",
            "100g brokoli",
            "100g kembang kol",
            "5 buah bakso",
            "3 siung bawang putih",
            "2 sdm saus tiram",
            "1 sdm kecap asin",
            "500 ml air/kaldu",
            "1 sdm maizena + air"
        ],
        "cara_masak": [
            "Tumis bawang putih hingga harum",
            "Masukkan wortel, masak sebentar",
            "Tuang air/kaldu, didihkan",
            "Masukkan bakso, kembang kol, brokoli",
            "Tambahkan sawi putih, saus tiram, kecap asin",
            "Kentalkan dengan larutan maizena",
            "Koreksi rasa, angkat dan sajikan"
        ],
        "waktu_masak": "25 menit",
        "tingkat_kesulitan": "Mudah",
        "kalori": 180,
        "tags": ["sehat", "bergizi", "hangat", "30-hari"]
    },
    
    # Hari 21-25: Resep Ikan
    {
        "id": 109,
        "nama": "Ikan Goreng Sambal Matah",
        "kategori": "Ikan",
        "mood": ["senang", "pedas", "lapar"],
        "cuaca": ["panas", "cerah"],
        "bahan": [
            "2 ekor ikan (nila/kembung)",
            "Jeruk nipis untuk marinasi",
            "Garam secukupnya",
            "10 buah cabai rawit, iris",
            "5 siung bawang merah, iris tipis",
            "2 batang serai, iris halus",
            "3 lembar daun jeruk, iris",
            "2 sdm minyak panas",
            "1 buah jeruk limau"
        ],
        "cara_masak": [
            "Lumuri ikan dengan jeruk nipis dan garam, diamkan 15 menit",
            "Goreng ikan hingga matang dan crispy",
            "Campur cabai, bawang merah, serai, daun jeruk",
            "Siram dengan minyak panas",
            "Tambahkan perasan jeruk limau, aduk rata",
            "Tuang sambal matah di atas ikan goreng",
            "Sajikan segera"
        ],
        "waktu_masak": "30 menit",
        "tingkat_kesulitan": "Mudah",
        "kalori": 320,
        "tags": ["pedas", "segar", "khas-bali", "30-hari"]
    },
    {
        "id": 110,
        "nama": "Pepes Ikan Mas",
        "kategori": "Ikan",
        "mood": ["tradisional", "lapar", "santai"],
        "cuaca": ["cerah", "mendung"],
        "bahan": [
            "1 ekor ikan mas, bersihkan",
            "5 siung bawang merah",
            "3 siung bawang putih",
            "3 buah cabai merah",
            "2 cm kunyit",
            "1 cm jahe",
            "2 lembar daun salam",
            "1 batang serai",
            "Daun pisang untuk membungkus",
            "Garam secukupnya"
        ],
        "cara_masak": [
            "Haluskan bawang merah, bawang putih, cabai, kunyit, jahe",
            "Lumuri ikan dengan bumbu halus dan garam",
            "Tambahkan daun salam dan serai",
            "Bungkus ikan dengan daun pisang",
            "Kukus selama 30 menit hingga matang",
            "Atau panggang di atas bara api",
            "Sajikan dengan nasi hangat"
        ],
        "waktu_masak": "45 menit",
        "tingkat_kesulitan": "Sedang",
        "kalori": 280,
        "tags": ["tradisional", "sehat", "kukus", "30-hari"]
    },
    
    # Hari 26-30: Resep Camilan & Minuman
    {
        "id": 111,
        "nama": "Pisang Goreng Crispy",
        "kategori": "Dessert",
        "mood": ["senang", "santai", "ngemil"],
        "cuaca": ["hujan", "dingin", "mendung"],
        "bahan": [
            "6 buah pisang kepok",
            "150g tepung terigu",
            "50g tepung beras",
            "2 sdm gula pasir",
            "1/4 sdt garam",
            "1/4 sdt vanili",
            "200 ml air es",
            "Minyak untuk menggoreng"
        ],
        "cara_masak": [
            "Campur tepung terigu, tepung beras, gula, garam, vanili",
            "Tambahkan air es sedikit-sedikit sambil diaduk",
            "Adonan jangan terlalu kental",
            "Celupkan pisang ke adonan",
            "Goreng dengan minyak panas hingga kuning keemasan",
            "Tiriskan dan sajikan hangat"
        ],
        "waktu_masak": "20 menit",
        "tingkat_kesulitan": "Mudah",
        "kalori": 250,
        "tags": ["manis", "crispy", "camilan", "30-hari"]
    },
    {
        "id": 112,
        "nama": "Es Teh Manis Lemon",
        "kategori": "Minuman",
        "mood": ["segar", "panas", "haus"],
        "cuaca": ["panas", "cerah"],
        "bahan": [
            "2 kantong teh celup",
            "500 ml air panas",
            "3 sdm gula pasir",
            "1 buah lemon, iris",
            "Es batu secukupnya",
            "Daun mint (opsional)"
        ],
        "cara_masak": [
            "Seduh teh dengan air panas selama 5 menit",
            "Tambahkan gula, aduk hingga larut",
            "Dinginkan teh",
            "Masukkan irisan lemon",
            "Tambahkan es batu",
            "Hias dengan daun mint",
            "Sajikan dingin"
        ],
        "waktu_masak": "10 menit",
        "tingkat_kesulitan": "Mudah",
        "kalori": 80,
        "tags": ["segar", "dingin", "praktis", "30-hari"]
    },
]

# Fungsi helper
def get_pdf_recipe_count():
    """Mendapatkan jumlah resep dari PDF"""
    return len(PDF_RECIPES)

def get_pdf_recipes_by_day(day: int):
    """Mendapatkan resep berdasarkan hari (1-30)"""
    if 1 <= day <= len(PDF_RECIPES):
        return PDF_RECIPES[day - 1]
    return None

def get_all_pdf_recipes():
    """Mendapatkan semua resep dari PDF"""
    return PDF_RECIPES
