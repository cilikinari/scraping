import pandas as pd

# Settingan wajib biar terminal VS Code gak memotong kolom (muncul titik-titik)
pd.set_option('display.max_columns', None)  
pd.set_option('display.max_rows', None)     
pd.set_option('display.width', 1000)        

file_name = 'Result.xlsx'

try:
    # Langsung tembak ke sheet 'Peringkat_UMKM'
    df_umkm = pd.read_excel(file_name)
    
    print("\n" + "="*70)
    print(" 📊 HASIL ANALISIS REKAP UMKM DENPASAR ")
    print("="*70)
    
    # Cetak semua datanya ke terminal
    print(df_umkm.to_string(index=False))
    
    print("="*70 + "\n")

except FileNotFoundError:
    print(f"[Error] File '{file_name}' gak ada di folder ini, coba cek lagi.")
except Exception as e:
    print(f"[Error] Ada masalah pas baca file: {e}")