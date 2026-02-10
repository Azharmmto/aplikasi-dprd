# APLIKASI SISTEM PERJALANAN DINAS DPRD KOTA MAKASSAR

## Deskripsi Aplikasi

Aplikasi web berbasis Flask untuk mengelola data perjalanan dinas anggota DPRD Kota Makassar dengan fitur otomatis pengiriman rincian biaya via WhatsApp.

## Fitur Utama

1. **Login Admin** - Autentikasi untuk bagian keuangan
2. **Input Data Perjalanan Dinas** - Form input data lengkap
3. **Upload Excel** - Upload file rincian biaya dalam format Excel
4. **Otomatis Parse Excel** - Membaca dan memproses data dari Excel
5. **Kirim WhatsApp Otomatis** - Mengirim rincian biaya ke nomor WA anggota dewan
6. **Riwayat Pesan** - Tracking pesan WhatsApp yang terkirim
7. **Dashboard** - Monitoring data perjalanan dinas

## Arsitektur Aplikasi

```
aplikasi-dprd/
│
├── app/
│   ├── __init__.py              # Inisialisasi Flask extensions
│   ├── app_factory.py           # Application factory pattern
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   └── models.py            # Database models (User, CouncilMember, OfficialTravel, Expense, WhatsAppMessage)
│   │
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── auth.py              # Login/Logout routes
│   │   └── main.py              # Main application routes
│   │
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── file_handler.py      # Excel file processing
│   │   └── whatsapp_sender.py   # WhatsApp API integration
│   │
│   ├── templates/               # Jinja2 HTML templates
│   │   ├── base.html
│   │   ├── login.html
│   │   ├── dashboard.html
│   │   ├── travel_form.html
│   │   ├── travel_detail.html
│   │   ├── members.html
│   │   └── messages.html
│   │
│   └── static/                  # CSS, JS, images
│       ├── css/
│       └── js/
│
├── uploads/                     # Folder untuk file Excel yang diupload
├── examples/                    # Contoh file Excel
├── instance/                    # Database SQLite (auto-generated)
│
├── config.py                    # Konfigurasi aplikasi
├── requirements.txt             # Dependencies Python
├── run.py                       # Entry point aplikasi
├── .env.example                 # Template environment variables
└── README.md                    # Dokumentasi ini
```

## Teknologi yang Digunakan

- **Backend**: Python 3.8+
- **Framework**: Flask 3.0
- **Database**: SQLite (dapat diganti MySQL)
- **ORM**: SQLAlchemy
- **Excel Processing**: Pandas & OpenPyXL
- **Authentication**: Flask-Login
- **Frontend**: Bootstrap 5, Bootstrap Icons
- **WhatsApp API**: Fonnte / Twilio / Custom Gateway

## Database Schema

### Table: users
- id (Primary Key)
- username (Unique)
- password_hash
- full_name
- role
- created_at

### Table: council_members
- id (Primary Key)
- name
- phone_number
- position
- created_at

### Table: official_travels
- id (Primary Key)
- member_id (Foreign Key → council_members)
- destination
- departure_date
- return_date
- total_amount
- excel_file
- status
- created_by (Foreign Key → users)
- created_at

### Table: expenses
- id (Primary Key)
- travel_id (Foreign Key → official_travels)
- expense_type
- amount
- created_at

### Table: whatsapp_messages
- id (Primary Key)
- travel_id (Foreign Key → official_travels)
- phone_number
- message_content
- status
- response
- sent_at

## Instalasi dan Setup

### 1. Persiapan Environment

```bash
# Clone atau download project
cd aplikasi-dprd

# Buat virtual environment (opsional tapi direkomendasikan)
python -m venv venv

# Aktifkan virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Konfigurasi Environment

```bash
# Copy file .env.example menjadi .env
cp .env.example .env

# Edit file .env sesuai kebutuhan
# Untuk testing, biarkan WHATSAPP_ENABLED=False
```

**Isi file .env:**
```env
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///dprd_travel.db
WHATSAPP_API_URL=https://api.fonnte.com/send
WHATSAPP_API_KEY=your-fonnte-api-key
WHATSAPP_ENABLED=False
```

### 4. Jalankan Aplikasi

```bash
python run.py
```

Aplikasi akan berjalan di: **http://localhost:5000**

### 5. Login Pertama Kali

- **Username**: `admin`
- **Password**: `admin123`

⚠️ **PENTING**: Segera ganti password default setelah login pertama!

## Format File Excel

File Excel harus memiliki 2 kolom dengan nama sebagai berikut:

| Jenis Biaya        | Jumlah    |
|--------------------|-----------|
| Uang Harian        | 2000000   |
| Akomodasi Hotel    | 3000000   |
| Tiket Pesawat      | 2500000   |
| Transport Lokal    | 1500000   |
| Uang Representasi  | 1000000   |

**Catatan:**
- Kolom pertama bisa bernama: "Jenis Biaya", "Type", "Expense Type"
- Kolom kedua bisa bernama: "Jumlah", "Amount", "Nominal"
- Jumlah ditulis dalam angka tanpa format (2000000, bukan Rp 2.000.000)
- File disimpan dalam format .xlsx atau .xls

File contoh tersedia di folder `examples/contoh_rincian_biaya.xlsx`

## Integrasi WhatsApp API

### Menggunakan Fonnte (Recommended untuk Indonesia)

1. Daftar di https://fonnte.com
2. Dapatkan API Key
3. Update file `.env`:
   ```env
   WHATSAPP_API_URL=https://api.fonnte.com/send
   WHATSAPP_API_KEY=your-fonnte-api-key-here
   WHATSAPP_ENABLED=True
   ```

### Menggunakan Twilio

1. Daftar di https://www.twilio.com
2. Setup WhatsApp Sandbox atau Business API
3. Update `app/utils/whatsapp_sender.py` dengan Twilio SDK
4. Update konfigurasi di `.env`

### Mode Simulasi (Testing)

Untuk testing tanpa API WhatsApp aktual, set:
```env
WHATSAPP_ENABLED=False
```

Aplikasi akan tetap menyimpan pesan dan menandai sebagai "simulated".

## Contoh Request WhatsApp API (Fonnte)

```python
import requests

url = "https://api.fonnte.com/send"
headers = {
    'Authorization': 'your-api-key'
}
data = {
    'target': '6281234567890',
    'message': '''Yth. Bapak/Ibu *Ahmad Fauzi*,

Berikut adalah rincian biaya perjalanan dinas Anda:

1. Uang Harian: Rp 2.000.000
2. Akomodasi Hotel: Rp 3.000.000
3. Tiket Pesawat: Rp 2.500.000
4. Transport Lokal: Rp 1.500.000
5. Uang Representasi: Rp 1.000.000

*Total yang Diterima: Rp 10.000.000*

Terima kasih.

_Bagian Keuangan DPRD Kota Makassar_'''
}

response = requests.post(url, headers=headers, data=data)
print(response.text)
```

## Alur Kerja Aplikasi

1. **Admin Login** → Masuk ke sistem dengan username dan password
2. **Input Data** → Klik "Input Perjalanan Dinas Baru"
3. **Isi Form**:
   - Nama anggota dewan
   - Nomor WhatsApp
   - Tujuan perjalanan
   - Tanggal berangkat & kembali
   - Total dana yang ditransfer
4. **Upload Excel** → Upload file rincian biaya
5. **Submit** → Sistem akan:
   - Menyimpan data ke database
   - Parsing file Excel
   - Generate pesan WhatsApp
   - Mengirim pesan ke nomor WA anggota dewan
   - Menyimpan riwayat pengiriman
6. **View Detail** → Lihat detail perjalanan dan status pengiriman
7. **Resend** → Jika gagal, bisa kirim ulang

## Penggunaan untuk Mahasiswa KKN

### Level Pemahaman:

1. **Beginner (Memahami)**:
   - Struktur project Flask
   - Konsep MVC (Model-View-Controller)
   - Database relational
   - HTML templating dengan Jinja2

2. **Intermediate (Modifikasi)**:
   - Menambah field baru di form
   - Mengubah tampilan UI
   - Menambah validasi data
   - Kustomisasi format pesan WhatsApp

3. **Advanced (Pengembangan)**:
   - Menambah fitur laporan PDF
   - Integrasi dengan database MySQL
   - Menambah role user (approval workflow)
   - Export data ke Excel
   - Dashboard analytics

### Tips Pengembangan:

1. **Menambah Field di Database**:
   - Edit `app/models/models.py`
   - Tambah kolom di model yang diinginkan
   - Hapus database lama atau gunakan migration (Flask-Migrate)

2. **Mengubah Tampilan**:
   - Edit file di folder `app/templates/`
   - Gunakan Bootstrap classes untuk styling

3. **Menambah Route Baru**:
   - Edit `app/routes/main.py`
   - Tambahkan function dengan decorator `@main_bp.route()`

4. **Debugging**:
   - Set `debug=True` di `run.py`
   - Lihat error di terminal atau browser
   - Gunakan `print()` untuk debugging sederhana

## Troubleshooting

### Error: Module not found
```bash
pip install -r requirements.txt
```

### Error: Database locked
```bash
# Matikan aplikasi yang sedang berjalan
# Hapus file database dan buat ulang
rm instance/dprd_travel.db
python run.py
```

### Error: File upload gagal
- Pastikan folder `uploads/` ada dan writable
- Periksa ukuran file (max 16MB)
- Pastikan format file .xlsx atau .xls

### WhatsApp tidak terkirim
- Periksa `WHATSAPP_ENABLED` di .env
- Validasi API key
- Cek nomor WhatsApp (format: 628xxx atau 08xxx)
- Lihat response API di menu "Riwayat Pesan"

## Keamanan

⚠️ **Sebelum Production:**

1. Ganti `SECRET_KEY` dengan random string yang kuat
2. Ganti password default admin
3. Gunakan HTTPS untuk production
4. Set `debug=False` di production
5. Backup database secara berkala
6. Validasi input user dengan ketat
7. Lindungi API key (jangan commit ke git)

## Deployment ke Production

### Menggunakan Gunicorn (Linux Server):

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```

### Menggunakan Apache/Nginx:
- Setup reverse proxy ke Flask app
- Gunakan mod_wsgi atau gunicorn

### Database Production:
- Ganti SQLite dengan MySQL/PostgreSQL
- Update `DATABASE_URL` di .env

## Kontribusi & Pengembangan Lebih Lanjut

Fitur yang bisa ditambahkan:
- [ ] Approval workflow (Kepala Bagian Keuangan)
- [ ] Export laporan ke PDF
- [ ] Dashboard analytics dengan chart
- [ ] Notifikasi email
- [ ] Multi-language support
- [ ] API REST untuk integrasi sistem lain
- [ ] Mobile responsive improvement
- [ ] Batch upload (multiple travels)

## Lisensi

Project ini dibuat untuk keperluan edukasi dan implementasi di DPRD Kota Makassar.

## Kontak & Support

Untuk pertanyaan atau bantuan, silakan buat issue di repository ini.

---

**Dibuat dengan ❤️ untuk DPRD Kota Makassar**
