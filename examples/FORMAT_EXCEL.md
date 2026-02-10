# Contoh Format Excel untuk Rincian Biaya Perjalanan Dinas

## File Excel harus memiliki struktur berikut:

### Sheet 1 (Default):

| Jenis Biaya          | Jumlah    |
|---------------------|-----------|
| Uang Harian         | 2000000   |
| Akomodasi Hotel     | 3000000   |
| Tiket Pesawat       | 2500000   |
| Transport Lokal     | 1500000   |
| Uang Representasi   | 1000000   |

**Total: Rp 10.000.000**

---

## Aturan Format Excel:

1. **Kolom Pertama (Jenis Biaya)**:
   - Bisa bernama: "Jenis Biaya", "Type", "Expense Type", atau "Biaya"
   - Berisi nama/jenis biaya (text)
   - Contoh: Uang Harian, Hotel, Tiket Pesawat, dll

2. **Kolom Kedua (Jumlah)**:
   - Bisa bernama: "Jumlah", "Amount", "Nominal"
   - Berisi angka murni (number format)
   - **JANGAN** gunakan format mata uang (Rp, titik, koma)
   - Contoh yang BENAR: 2000000
   - Contoh yang SALAH: Rp 2.000.000 atau 2,000,000

3. **Format File**:
   - Ekstensi: .xlsx atau .xls
   - Ukuran maksimal: 16 MB

4. **Baris Data**:
   - Baris pertama adalah header (nama kolom)
   - Baris berikutnya adalah data
   - Baris kosong akan dilewati otomatis

---

## Contoh Variasi Format yang Diterima:

### Versi 1 (Bahasa Indonesia):
```
Jenis Biaya          | Jumlah
---------------------|----------
Uang Harian          | 2000000
Akomodasi Hotel      | 3000000
Tiket Pesawat        | 2500000
```

### Versi 2 (Bahasa Inggris):
```
Expense Type         | Amount
---------------------|----------
Daily Allowance      | 2000000
Hotel Accommodation  | 3000000
Flight Ticket        | 2500000
```

### Versi 3 (Mixed):
```
Type                 | Nominal
---------------------|----------
Uang Harian          | 2000000
Hotel                | 3000000
Tiket                | 2500000
```

---

## Tips Membuat File Excel:

1. Buka Microsoft Excel atau Google Sheets
2. Buat tabel dengan 2 kolom
3. Kolom 1: Tulis header "Jenis Biaya"
4. Kolom 2: Tulis header "Jumlah"
5. Isi data di bawah header
6. Format kolom "Jumlah" sebagai "Number" (bukan "Currency")
7. Save as .xlsx

---

## Contoh Data Lengkap:

| Jenis Biaya                    | Jumlah    |
|-------------------------------|-----------|
| Uang Harian (3 hari @ 500rb)  | 1500000   |
| Akomodasi Hotel (2 malam)     | 2000000   |
| Tiket Pesawat PP              | 3500000   |
| Transport Bandara             | 300000    |
| Transport Lokal               | 500000    |
| Uang Representasi             | 1000000   |
| Konsumsi Rapat                | 700000    |
| Dokumentasi                   | 500000    |

**Total: Rp 10.000.000**

---

## Troubleshooting:

**Error: "Excel file must contain 'Jenis Biaya/Type' and 'Jumlah/Amount' columns"**
- Periksa nama kolom, pastikan mengandung kata kunci yang benar
- Hapus spasi ekstra di nama kolom

**Error: Jumlah tidak terbaca**
- Pastikan kolom "Jumlah" berformat Number, bukan Text
- Hapus format Rp, titik, atau koma
- Gunakan angka murni: 2000000 (bukan 2.000.000)

**Error: File upload failed**
- Cek ekstensi file (.xlsx atau .xls)
- Cek ukuran file (max 16MB)
- Coba save ulang dengan Excel

---

File contoh dapat ditemukan di folder: `examples/contoh_rincian_biaya.xlsx`

Untuk membuat file Excel baru, Anda bisa:
1. Copy file contoh dan edit datanya
2. Atau buat dari nol mengikuti format di atas
