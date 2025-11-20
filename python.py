import datetime

# Daftar siswa
siswa = [
    "Adinda", 
    "Adam", 
    "Azam", 
    "Aji", 
    "Amel"
]

# Menyimpan hasil absensi
absensi = {}

tanggal = datetime.date.today()

print("========== SISTEM ABSENSI KELAS ==========")
print("Tanggal:", tanggal)
print("------------------------------------------")

for nama in siswa:
    print(f"\nAbsensi untuk: {nama}")
    print("[H] Hadir")
    print("[A] Alfa")
    print("[I] Izin")
    print("[S] Sakit")
    
    status = input("Masukkan status (H/A/I/S): ").upper()
    
    while status not in ['H', 'A', 'I', 'S']:
        print("Input salah! Harus H/A/I/S")
        status = input("Masukkan status (H/A/I/S): ").upper()
    
    absensi[nama] = status

# Menyimpan ke file
with open("absensi.txt", "a") as file:
    file.write(f"\n=== ABSENSI {tanggal} ===\n")
    for nama in siswa:
        file.write(f"{nama}: {absensi[nama]}\n")

print("\nAbsensi berhasil disimpan ke file absensi.txt!")
print("===========================================")

# Menampilkan rekap
print("\nRekap Absensi Hari Ini:")
for nama in siswa:
    print(f"{nama}: {absensi[nama]}")