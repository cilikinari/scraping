import json
import pandas as pd

# Daftar file JSON kamu (pastikan 3 file ini ada di folder yang sama)
NAMA_FILE_JSON = ['data2.json', 'data-ig.json', 'data3.json', 'data4.json', 'data5.json']  

gabungan_data = []

for nama_file in NAMA_FILE_JSON:
    try:
        with open(nama_file, 'r', encoding='utf-8') as file:
            data = json.load(file)
            
            if isinstance(data, list):
                gabungan_data.extend(data) 
            else:
                gabungan_data.append(data)
                
            print(f"[OK] Berhasil membaca file: {nama_file}")
    except FileNotFoundError:
        print(f"[Error] File '{nama_file}' tidak ditemukan! Melewati...")
        continue

if not gabungan_data:
    print("\nWaduh, tidak ada data JSON yang berhasil dibaca. Script dihentikan.")
    exit()

df = pd.json_normalize(gabungan_data)

if 'likesCount' not in df.columns: df['likesCount'] = 0
if 'commentsCount' not in df.columns: df['commentsCount'] = 0
if 'caption' not in df.columns: df['caption'] = ""

df['likesCount'] = pd.to_numeric(df['likesCount'], errors='coerce').fillna(0).astype(int)
df['commentsCount'] = pd.to_numeric(df['commentsCount'], errors='coerce').fillna(0).astype(int)


DAFTAR_MAKANAN = [
    'seblak', 'cilok', 'cireng', 'batagor', 'siomay', 'telur gulung', 
    'sempol', 'martabak', 'terang bulan', 'lumpia', 'makaroni pedas', 'tahu walik', 
    'pisang keju', 'piscok', 'corndog', 'jasuke', 'roti bakar', 'kebab', 'crepes', 'dimsum', # <-- KUNCI PERBAIKANNYA ADA KOMA DI SINI
    
    'es teh', 'es jeruk', 'es campur', 'es daluman', 'rujak kuah pindang', 
    'rujak gula bali', 'jus buah', 'es boba', 'kopi susu', 'es kuwut', 'thai tea', 'kopi', 'coffee', 'matcha', 'es kopi', 'es kopi susu', 'es kopi hitam'
]

hasil_ekstrak = []

for index, row in df.iterrows():
    caption = str(row['caption']).lower()
    likes = row['likesCount']
    komentar = row['commentsCount']
    
    for makanan in DAFTAR_MAKANAN:
        if makanan in caption:
            hasil_ekstrak.append({
                'Nama_Makanan': makanan,
                'Likes': likes,
                'Komentar': komentar
            })

df_hasil = pd.DataFrame(hasil_ekstrak)

if not df_hasil.empty:
    rekap_makanan = df_hasil.groupby('Nama_Makanan').agg(
        Jumlah_Postingan_IG=('Nama_Makanan', 'count'),
        Total_Likes=('Likes', 'sum'),
        Total_Komentar=('Komentar', 'sum')
    ).reset_index()

    rekap_makanan = rekap_makanan.sort_values(by='Jumlah_Postingan_IG', ascending=False)

    NAMA_OUTPUT = 'Result.xlsx'
    rekap_makanan.to_excel(NAMA_OUTPUT, index=False)

    print("\n[SUKSES] Data JSON berhasil diproses!")
    print(f"Silakan buka file laporan PKL kamu: {NAMA_OUTPUT}")
    
    print("\n TOP 10 MAKANAN PALING BANYAK DIMENTION")
    print(rekap_makanan.head(10).to_string(index=False))
else:
    print("\nWaduh, tidak ada makanan dari daftar yang cocok dengan data caption.")