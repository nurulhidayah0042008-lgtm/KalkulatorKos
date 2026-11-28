import tkinter as tk
from tkinter import messagebox

# Fungsi untuk menghitung total biaya kos
def hitung_biaya():
    try:
        kos = int(entry_kos.get())
        makan = int(entry_makan.get())
        listrik = int(entry_listrik.get())
        internet = int(entry_internet.get())

        total = kos + makan + listrik + internet

        # Logika if else
        if total <= 1000000:
            kategori = "Hemat"
        elif total <= 2000000:
            kategori = "Sedang"
        else:
            kategori = "Tinggi"

        hasil.config(
            text=f"Total Biaya: Rp {total:,}\n"
                 f"Kategori Pengeluaran: {kategori}"
        )

    except ValueError:
        messagebox.showerror(
            "Error", "Masukkan angka yang benar!"
        )

# Membuat jendela aplikasi
window = tk.Tk()
window.title("Kalkulator Biaya Kos")
window.geometry("400x500")
window.configure(bg="#E8DDF5")

# Judul aplikasi
judul = tk.Label(
    window,
    text="ESTIMASI BIAYA KOS",
    font=("Arial", 18, "bold"),
    bg="#E8DDF5",
    fg="#563879"
)
judul.pack(pady=20)

# Input biaya kos
tk.Label(window, text="Biaya Sewa Kos (Rp)",
         bg="#E8DDF5").pack()
entry_kos = tk.Entry(window)
entry_kos.pack(pady=5)

# Input biaya makan
tk.Label(window, text="Biaya Makan (Rp)",
         bg="#E8DDF5").pack()
entry_makan = tk.Entry(window)
entry_makan.pack(pady=5)

# Input biaya listrik
tk.Label(window, text="Biaya Listrik (Rp)",
         bg="#E8DDF5").pack()
entry_listrik = tk.Entry(window)
entry_listrik.pack(pady=5)

# Input biaya internet
tk.Label(window, text="Biaya Internet (Rp)",
         bg="#E8DDF5").pack()
entry_internet = tk.Entry(window)
entry_internet.pack(pady=5)

# Tombol hitung
tombol = tk.Button(
    window,
    text="HITUNG TOTAL BIAYA",
    command=hitung_biaya,
    bg="#7952A3",
    fg="white",
    font=("Arial", 11, "bold")
)
tombol.pack(pady=20)

# Output hasil perhitungan
hasil = tk.Label(
    window,
    text="Total Biaya: Rp 0",
    font=("Arial", 12, "bold"),
    bg="#E8DDF5",
    fg="#563879"
)
hasil.pack(pady=15)

window.mainloop()