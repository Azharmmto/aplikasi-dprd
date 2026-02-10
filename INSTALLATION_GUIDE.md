# PANDUAN INSTALASI DAN MENJALANKAN APLIKASI

## Langkah-langkah Instalasi (Windows)

### 1. Persiapan
- Pastikan Python 3.8 atau lebih baru sudah terinstall
- Download atau clone project ini
- Buka Command Prompt atau PowerShell

### 2. Masuk ke Folder Project
```cmd
cd F:\aplikasi-dprd
```

### 3. Buat Virtual Environment (Opsional tapi Direkomendasikan)
```cmd
python -m venv venv
venv\Scripts\activate
```

### 4. Install Dependencies
```cmd
pip install -r requirements.txt
```

### 5. Setup Environment Variables
```cmd
copy .env.example .env
```

Edit file `.env` dengan text editor (Notepad, VS Code, dll):
- Untuk testing, biarkan `WHATSAPP_ENABLED=False`
- Untuk production, isi API Key WhatsApp dan set `WHATSAPP_ENABLED=True`

### 6. Jalankan Aplikasi
```cmd
python run.py
```

### 7. Buka Browser
Akses: http://localhost:5000

### 8. Login
- Username: `admin`
- Password: `admin123`

---

## Langkah-langkah Instalasi (Linux/Mac)

### 1. Masuk ke Folder Project
```bash
cd /path/to/aplikasi-dprd
```

### 2. Buat Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables
```bash
cp .env.example .env
nano .env  # atau gunakan editor lain
```

### 5. Jalankan Aplikasi
```bash
python run.py
```

### 6. Buka Browser
Akses: http://localhost:5000

---

## Cara Menggunakan Aplikasi

### A. Login
1. Buka browser dan akses http://localhost:5000
2. Masukkan username: `admin` dan password: `admin123`
3. Klik tombol Login

### B. Input Perjalanan Dinas Baru
1. Klik menu "Input Perjalanan Dinas" di sidebar
2. Isi form dengan data:
   - Nama Anggota Dewan
   - Nomor WhatsApp (contoh: 081234567890)
   - Tujuan (contoh: Jakarta)
   - Tanggal Berangkat
   - Tanggal Kembali
   - Total Dana Ditransfer (contoh: 10000000)
3. Upload file Excel rincian biaya
4. Klik "Simpan & Kirim WhatsApp"
5. Sistem akan memproses dan mengirim pesan WhatsApp otomatis

### C. Melihat Detail Perjalanan
1. Di Dashboard, klik tombol "Detail" pada data yang ingin dilihat
2. Anda akan melihat:
   - Informasi anggota dewan
   - Informasi perjalanan
   - Rincian biaya lengkap
   - Riwayat pesan WhatsApp

### D. Mengirim Ulang WhatsApp
1. Buka detail perjalanan dinas
2. Klik tombol "Kirim Ulang WhatsApp"
3. Sistem akan mengirim pesan baru ke nomor yang sama

### E. Melihat Riwayat Pesan
1. Klik menu "Riwayat Pesan" di sidebar
2. Lihat semua pesan WhatsApp yang pernah dikirim
3. Klik "Lihat" untuk melihat isi pesan lengkap

---

## Format File Excel

File Excel yang diupload harus memiliki struktur sebagai berikut:

| Jenis Biaya        | Jumlah    |
|--------------------|-----------|
| Uang Harian        | 2000000   |
| Akomodasi Hotel    | 3000000   |
| Tiket Pesawat      | 2500000   |
| Transport Lokal    | 1500000   |
| Uang Representasi  | 1000000   |

**Catatan Penting:**
- Nama kolom bisa: "Jenis Biaya" atau "Expense Type" atau "Type"
- Nama kolom kedua bisa: "Jumlah" atau "Amount" atau "Nominal"
- Jumlah harus berupa angka murni (tanpa Rp, titik, atau koma)
- File harus dalam format .xlsx atau .xls

File contoh tersedia di: `examples/contoh_rincian_biaya.xlsx`

---

## Konfigurasi WhatsApp API

### Mode Testing (Default)
Aplikasi akan berjalan dalam mode simulasi tanpa mengirim WhatsApp sungguhan.
File `.env`:
```
WHATSAPP_ENABLED=False
```

### Mode Production dengan Fonnte
1. Daftar di https://fonnte.com
2. Dapatkan API Key
3. Edit file `.env`:
   ```
   WHATSAPP_API_URL=https://api.fonnte.com/send
   WHATSAPP_API_KEY=isi-dengan-api-key-anda
   WHATSAPP_ENABLED=True
   ```
4. Restart aplikasi

### Mode Production dengan Twilio
1. Daftar di https://www.twilio.com
2. Setup WhatsApp API
3. Modifikasi file `app/utils/whatsapp_sender.py` untuk menggunakan Twilio SDK
4. Update konfigurasi di `.env`

---

## Troubleshooting

### Error: "ModuleNotFoundError"
**Solusi:**
```bash
pip install -r requirements.txt
```

### Error: "Database is locked"
**Solusi:**
1. Tutup semua aplikasi yang menjalankan database
2. Hapus file database dan buat ulang:
   ```bash
   # Backup dulu jika perlu
   del instance\dprd_travel.db  # Windows
   # atau
   rm instance/dprd_travel.db   # Linux/Mac
   
   # Jalankan ulang aplikasi
   python run.py
   ```

### Error: "File upload failed"
**Solusi:**
- Pastikan folder `uploads/` ada
- Cek ukuran file (maksimal 16MB)
- Pastikan format file .xlsx atau .xls
- Pastikan Excel memiliki kolom yang benar

### WhatsApp tidak terkirim
**Solusi:**
1. Cek file `.env`, pastikan `WHATSAPP_ENABLED=True` (jika ingin kirim sungguhan)
2. Validasi API Key sudah benar
3. Periksa format nomor WhatsApp (08xxx atau 628xxx)
4. Lihat response di menu "Riwayat Pesan"

### Lupa Password Admin
**Solusi:**
1. Hapus database:
   ```bash
   del instance\dprd_travel.db  # Windows
   rm instance/dprd_travel.db   # Linux/Mac
   ```
2. Jalankan ulang aplikasi, user admin akan dibuat ulang dengan password default `admin123`

---

## Menghentikan Aplikasi

Tekan `Ctrl + C` di terminal/command prompt yang menjalankan aplikasi.

---

## Tips Penggunaan

1. **Backup Database Berkala**
   - Database ada di: `instance/dprd_travel.db`
   - Copy file ini secara berkala untuk backup

2. **Test di Mode Simulasi Dulu**
   - Pastikan semua fitur bekerja dengan `WHATSAPP_ENABLED=False`
   - Baru aktifkan WhatsApp API setelah yakin semua berjalan

3. **Gunakan File Excel yang Benar**
   - Download contoh dari folder `examples/`
   - Modifikasi sesuai kebutuhan
   - Jangan ubah nama kolom

4. **Validasi Nomor WhatsApp**
   - Format yang benar: 081234567890 atau 6281234567890
   - Pastikan nomor aktif dan terdaftar di WhatsApp

---

## Untuk Mahasiswa KKN

### Yang Perlu Dipahami:
1. **Python Basics** - Variabel, function, class
2. **Flask Framework** - Routing, template, form handling
3. **Database** - SQLAlchemy ORM, relational database
4. **HTML/CSS** - Basic web development
5. **Bootstrap** - CSS framework untuk UI

### Latihan Modifikasi:
1. Ubah warna tema aplikasi di template
2. Tambah field "Jabatan" di form anggota dewan
3. Ubah format pesan WhatsApp
4. Tambah validasi tambahan di form
5. Buat halaman laporan bulanan

### Referensi Belajar:
- Flask: https://flask.palletsprojects.com/
- SQLAlchemy: https://www.sqlalchemy.org/
- Bootstrap: https://getbootstrap.com/
- Python: https://docs.python.org/3/

---

**Selamat mencoba! Semoga bermanfaat.**
