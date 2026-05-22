def diagnosa_padi():
    print("=== SISTEM PAKAR DIAGNOSA PENYAKIT PADI ===")
    print("Masukkan 'y' untuk ya, 't' untuk tidak pada gejala berikut:")
    
    # Input Gejala
    gejala = {
        "G01": input("Apakah daun menguning? (y/t): ").lower() == 'y',
        "G05": input("Apakah tepi daun mengering? (y/t): ").lower() == 'y',
        "G06": input("Apakah ada bercak garis berair? (y/t): ").lower() == 'y',
        "G03": input("Apakah ada bercak belah ketupat? (y/t): ").lower() == 'y',
        "G04": input("Apakah tengah bercak berwarna abu-abu? (y/t): ").lower() == 'y',
        "G11": input("Apakah malai (bulir) hampa? (y/t): ").lower() == 'y'
    }

    print("\n=== HASIL DIAGNOSA & REASONING ===")
    working_memory = []
    diagnosis = "Penyakit tidak dikenali dalam sistem."

    # Engine (Forward Chaining)
    # Rules P1: Hawar Daun
    if gejala["G06"]:
        working_memory.append("Gejala Awal = Bakteri (karena ada bercak berair)")
        if gejala["G01"] and gejala["G05"]:
            working_memory.append("Gejala Lanjut = Kekeringan Daun (karena daun kuning & tepi kering)")
            diagnosis = "P1 (Hawar Daun Bakteri / Kresek)"
            
    # Rules P2: Blas
    elif gejala["G03"]:
        working_memory.append("Ciri Khas = Lesi Blas (karena ada bercak belah ketupat)")
        if gejala["G04"] and gejala["G11"]:
            working_memory.append("Penyakit Daun = Blas Daun (karena tengah abu-abu & malai hampa)")
            diagnosis = "P2 (Penyakit Blas)"

    # Output Output dan Reasoning
    print(f"Diagnosa Akhir: {diagnosis}")
    print("Penjelasan Reasoning (Step-by-Step):")
    if working_memory:
        for i, step in enumerate(working_memory, 1):
            print(f"  Step {i}: Sistem menyimpulkan '{step}'")
        print(f"  Final : Berdasarkan kombinasi di atas, diagnosis ditetapkan sebagai {diagnosis}.")
    else:
        print("  Step 1: Gejala tidak memicu rule apapun di dalam Knowledge Base.")

# Jalankan prototype
if __name__ == "__main__":
    diagnosa_padi()