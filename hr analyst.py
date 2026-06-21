import pandas as pd


df = pd.read_csv('dataku.csv')

print("--- DATA MENTAH KARYAWAN ---")
print(df)
print("\n" + "="*40 + "\n")

# 2. Analisis 1: Menghitung rata-rata nilai performa seluruh karyawan
rata_performa = df['nilai_performa'].mean()
print(f"Rata-rata Performa Karyawan: {rata_performa:.1f}")

# 3. Analisis 2: Mencari siapa saja karyawan yang butuh training (Nilai di bawah 70)
butuh_training = df[df['nilai_performa'] < 70]
print("\nKaryawan yang Butuh Training/Evaluasi:")
print(butuh_training[['nama', 'departemen', 'nilai_performa']])

# 4. Analisis 3: Menghitung jumlah karyawan per departemen
jumlah_per_dept = df['departemen'].value_counts()
print("\nJumlah Karyawan per Departemen:")
print(jumlah_per_dept)

import matplotlib.pyplot as plt

# 5. VISUALISASI DATA: Membuat Grafik Batang Performa Karyawan
plt.figure(figsize=(8, 5))  # Mengatur ukuran gambar grafik

# Membuat grafik batang: Sumbu X adalah nama, Sumbu Y adalah nilai_performa
plt.bar(df['nama'], df['nilai_performa'], color='skyblue', edgecolor='black')

# Menambahkan Judul dan Label Koordinat
plt.title('Grafik Nilai Performa Karyawan', fontsize=14, fontweight='bold')
plt.xlabel('Nama Karyawan', fontsize=12)
plt.ylabel('Nilai Performa', fontsize=12)

# Garis batas standar performa (misal batas aman adalah 70)
plt.axhline(y=70, color='red', linestyle='--', label='Batas Minimum Performa (70)')
plt.legend()

# Menyimpan grafik menjadi file gambar .png secara otomatis!
plt.savefig('grafik_performa.png', dpi=300, bbox_inches='tight')

print("\n[SUKSES] Grafik baru telah dibuat dan disimpan dengan nama 'grafik_performa.png'!")