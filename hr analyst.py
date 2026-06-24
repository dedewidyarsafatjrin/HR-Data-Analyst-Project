import pandas as pd


df = pd.read_csv('dataku.csv')

print("--- DATA MENTAH KARYAWAN ---")
print(df)
print("\n" + "="*40 + "\n")


rata_performa = df['nilai_performa'].mean()
print(f"Rata-rata Performa Karyawan: {rata_performa:.1f}")


butuh_training = df[df['nilai_performa'] < 70]
print("\nKaryawan yang Butuh Training/Evaluasi:")
print(butuh_training[['nama', 'departemen', 'nilai_performa']])


jumlah_per_dept = df['departemen'].value_counts()
print("\nJumlah Karyawan per Departemen:")
print(jumlah_per_dept)

import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5)) 


plt.bar(df['nama'], df['nilai_performa'], color='skyblue', edgecolor='black')

plt.title('Grafik Nilai Performa Karyawan', fontsize=14, fontweight='bold')
plt.xlabel('Nama Karyawan', fontsize=12)
plt.ylabel('Nilai Performa', fontsize=12)


plt.axhline(y=70, color='red', linestyle='--', label='Batas Minimum Performa (70)')
plt.legend()


plt.savefig('grafik_performa.png', dpi=300, bbox_inches='tight')

print("\n[SUKSES] Grafik baru telah dibuat dan disimpan dengan nama 'grafik_performa.png'!")
