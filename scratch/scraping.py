from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time
import pandas as pd

# 1. Setup Browser otomatis (Chrome)
options = webdriver.ChromeOptions()
# Biar gak gampang ketahuan kalau ini bot otomatis
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option('useAutomationExtension', False)

# Jalankan Chrome (sengaja dimunculin biar kamu bisa liat prosesnya bekerja)
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# 2. Tentukan Hashtag Kuliner Denpasar yang mau dicari
HASHTAG = 'jajananviraldenpasar'  # Kamu bisa ganti ini gantian nanti
url = f"https://www.tiktok.com/tag/{HASHTAG}"

print(f"Membuka halaman TikTok untuk #{HASHTAG}...")
driver.get(url)

# Kasih waktu 5 detik buat loading halaman awal
time.sleep(5) 

# 3. Proses Scroll Otomatis (Biar video di bawahnya kebuka)
print("Sedang men-scroll kebawah buat ngumpulin video...")
for i in range(5):  # Angka 5 ini bisa kamu gedein (misal 10 atau 20) kalau mau data lebih banyak
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(3) # Jeda tiap scroll biar ga lag

# 4. Ambil semua elemen video
# TikTok pake format link yang konsisten yaitu ada kata '/video/' di dalamnya
video_elements = driver.find_elements(By.XPATH, "//a[contains(@href, '/video/')]")

data_tiktok = []

print(f"Mulai mendata video yang ditemukan...")
for element in video_elements:
    try:
        link = element.get_attribute('href')
        # Mengambil teks di dalam kotak video (biasanya berisi jumlah views)
        views_text = element.text 
        
        # Filter dikit biar data sampah gak masuk
        if link not in [d['Link Video'] for d in data_tiktok]:
            data_tiktok.append({
                'Hashtag': f"#{HASHTAG}",
                'Link Video': link,
                'Informasi/Views': views_text.replace('\n', ' ') # Biar rapi jd 1 baris
            })
    except:
        continue

# 5. Bungkus jadi Excel/CSV pake Pandas
df = pd.DataFrame(data_tiktok)

if not df.empty:
    df.to_csv('kuliner_viral_tiktok.csv', index=False)
    print("\n=========================================")
    print("MANTAP! Data TikTok berhasil disimpan di 'kuliner_viral_tiktok.csv'")
    print(f"Berhasil mengamankan {len(df)} video kuliner hits!")
    print("=========================================")
else:
    print("\nYah, gagal dapet data. Coba cek internet atau jalankan ulang.")

# Tutup browser otomatisnya
driver.quit()