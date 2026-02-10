# 🎯 QUICK START GUIDE - APLIKASI DPRD MAKASSAR

## ⚡ Instalasi Super Cepat (5 Menit)

### Windows:
```cmd
cd F:\aplikasi-dprd
pip install -r requirements.txt
copy .env.example .env
python run.py
```

### Linux/Mac:
```bash
cd /path/to/aplikasi-dprd
pip install -r requirements.txt
cp .env.example .env
python run.py
```

**Buka Browser:** http://localhost:5000  
**Login:** admin / admin123

---

## 📋 Checklist Setup

- [ ] Python 3.8+ terinstall
- [ ] Semua dependencies terinstall (`pip install -r requirements.txt`)
- [ ] File `.env` sudah dibuat
- [ ] Folder `uploads/` ada
- [ ] Jalankan `python run.py`
- [ ] Buka http://localhost:5000
- [ ] Login berhasil

---

## 🎮 Cara Pakai (First Time)

### 1️⃣ Login
- Username: `admin`
- Password: `admin123`

### 2️⃣ Input Data Perjalanan Dinas Pertama
1. Klik "Input Perjalanan Dinas" di sidebar
2. Isi form:
   - Nama: Ahmad Fauzi
   - No WA: 081234567890
   - Tujuan: Jakarta
   - Tanggal Berangkat: 2026-02-15
   - Tanggal Kembali: 2026-02-17
   - Total Dana: 10000000
3. Upload file Excel dari `examples/contoh_data.csv` (convert ke xlsx dulu)
4. Klik "Simpan & Kirim WhatsApp"

### 3️⃣ Lihat Hasil
- Dashboard: lihat statistik
- Detail: klik tombol "Detail" pada data
- Riwayat Pesan: lihat log WhatsApp yang terkirim

---

## 📂 File Penting

| File | Deskripsi |
|------|-----------|
| `run.py` | File untuk menjalankan aplikasi |
| `config.py` | Konfigurasi aplikasi |
| `.env` | Environment variables (API key, etc) |
| `requirements.txt` | Daftar dependency Python |
| `README.md` | Dokumentasi lengkap |
| `INSTALLATION_GUIDE.md` | Panduan instalasi detail |

---

## 🔧 Konfigurasi WhatsApp

### Mode Testing (Default):
File `.env`:
```
WHATSAPP_ENABLED=False
```
→ Pesan tidak dikirim sungguhan (simulasi)

### Mode Production:
File `.env`:
```
WHATSAPP_ENABLED=True
WHATSAPP_API_KEY=your-fonnte-api-key
```
→ Pesan dikirim via Fonnte API

---

## 📊 Format Excel

File Excel harus punya 2 kolom:

| Jenis Biaya | Jumlah |
|------------|--------|
| Uang Harian | 2000000 |
| Hotel | 3000000 |
| Tiket | 2500000 |

❗ Jumlah = angka murni (tanpa Rp, titik, koma)

---

## 🐛 Troubleshooting Cepat

**Error: ModuleNotFoundError**
```bash
pip install -r requirements.txt
```

**Error: Database locked**
```bash
# Tutup aplikasi, hapus database, jalankan lagi
rm instance/dprd_travel.db
python run.py
```

**WhatsApp tidak terkirim**
- Cek `.env` → WHATSAPP_ENABLED=False (mode testing)
- Untuk production, set True dan isi API key

**File upload gagal**
- Cek format file (.xlsx atau .xls)
- Cek ukuran (max 16MB)
- Pastikan ada kolom "Jenis Biaya" dan "Jumlah"

---

## 🚀 Command Reference

```bash
# Install dependencies
pip install -r requirements.txt

# Run application
python run.py

# Test setup
python test_setup.py

# Access application
http://localhost:5000

# Stop application
Ctrl + C
```

---

## 📞 Default Login

| Username | Password |
|----------|----------|
| admin | admin123 |

⚠️ **WAJIB ganti password setelah login pertama!**

---

## 🎯 Menu Aplikasi

1. **Dashboard** - Lihat statistik & data terbaru
2. **Input Perjalanan Dinas** - Form input data baru
3. **Anggota Dewan** - Daftar semua anggota
4. **Riwayat Pesan** - Log WhatsApp yang terkirim

---

## ✅ Fitur Utama

- ✅ Login admin
- ✅ Input data perjalanan dinas
- ✅ Upload & parsing Excel otomatis
- ✅ Kirim WhatsApp otomatis
- ✅ Riwayat pesan WhatsApp
- ✅ Dashboard monitoring
- ✅ Resend message jika gagal

---

## 📚 Dokumentasi Lengkap

1. **README.md** - Overview & cara pakai
2. **INSTALLATION_GUIDE.md** - Instalasi step-by-step
3. **ARCHITECTURE.md** - Arsitektur sistem
4. **WHATSAPP_API_EXAMPLES.md** - Contoh API WhatsApp
5. **PROJECT_SUMMARY.md** - Ringkasan project
6. **examples/FORMAT_EXCEL.md** - Format file Excel

---

## 💡 Tips

1. **Backup Database**
   - File: `instance/dprd_travel.db`
   - Copy berkala untuk backup

2. **Test Dulu**
   - Pakai mode simulasi (WHATSAPP_ENABLED=False)
   - Test semua fitur sebelum production

3. **Nomor WhatsApp**
   - Format: 081234567890 atau 6281234567890
   - Pastikan nomor aktif

4. **File Excel**
   - Gunakan template dari folder `examples/`
   - Jangan ubah nama kolom

---

## 🎓 Untuk Mahasiswa KKN

### Belajar dari Project Ini:
- Flask framework
- Database dengan SQLAlchemy
- Upload & parsing Excel
- WhatsApp API integration
- Bootstrap UI

### Latihan Modifikasi:
1. Ubah warna tema
2. Tambah field baru di form
3. Ubah format pesan WhatsApp
4. Buat halaman laporan
5. Export data ke PDF

---

## 📈 Next Steps

Setelah berhasil install & run:

1. ✅ Ganti password default
2. ✅ Test input 1 data dummy
3. ✅ Lihat hasil di dashboard
4. ✅ Cek riwayat pesan
5. ✅ Baca dokumentasi lengkap
6. ✅ Setup WhatsApp API (jika perlu)
7. ✅ Deploy ke production server

---

## 🌟 Production Deployment

### Menggunakan Gunicorn:
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```

### Dengan Systemd Service:
```bash
sudo nano /etc/systemd/system/dprd-app.service
sudo systemctl start dprd-app
sudo systemctl enable dprd-app
```

### Dengan Docker:
```bash
# Buat Dockerfile
docker build -t dprd-app .
docker run -p 5000:5000 dprd-app
```

---

## 🔐 Security Checklist (Production)

- [ ] Ganti SECRET_KEY di .env
- [ ] Ganti password admin
- [ ] Set debug=False
- [ ] Gunakan HTTPS
- [ ] Backup database berkala
- [ ] Update dependencies
- [ ] Monitoring & logging
- [ ] Firewall rules

---

## ✨ Kesimpulan

Aplikasi sudah siap pakai untuk:
- ✅ Development/Testing
- ✅ Production (dengan konfigurasi tambahan)
- ✅ Pembelajaran (KKN/TA)
- ✅ Implementasi di DPRD

**Selamat mencoba! 🎉**

---

**Support:** Lihat file INSTALLATION_GUIDE.md untuk troubleshooting detail

**Dibuat dengan ❤️ untuk DPRD Kota Makassar**
