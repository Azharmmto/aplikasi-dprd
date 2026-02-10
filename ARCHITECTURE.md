# ARSITEKTUR SISTEM APLIKASI PERJALANAN DINAS DPRD

## 1. ARSITEKTUR APLIKASI

```
┌─────────────────────────────────────────────────────────────┐
│                      USER INTERFACE                         │
│  (Browser - Admin Bagian Keuangan DPRD)                    │
└────────────────────┬────────────────────────────────────────┘
                     │
                     │ HTTP Request/Response
                     │
┌────────────────────▼────────────────────────────────────────┐
│                   FLASK APPLICATION                         │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Routes/Controllers                                   │  │
│  │  - Authentication (Login/Logout)                     │  │
│  │  - Dashboard (View all travels)                      │  │
│  │  - Travel Management (CRUD)                          │  │
│  │  - Member Management                                 │  │
│  │  - Message History                                   │  │
│  └────────────┬─────────────────────────────────────────┘  │
│               │                                             │
│  ┌────────────▼─────────────────────────────────────────┐  │
│  │  Business Logic / Utils                              │  │
│  │  - File Handler (Excel parsing)                      │  │
│  │  - WhatsApp Sender (API integration)                 │  │
│  │  - Data Validation                                   │  │
│  └────────────┬─────────────────────────────────────────┘  │
│               │                                             │
│  ┌────────────▼─────────────────────────────────────────┐  │
│  │  Models (ORM)                                        │  │
│  │  - User                                              │  │
│  │  - CouncilMember                                     │  │
│  │  - OfficialTravel                                    │  │
│  │  - Expense                                           │  │
│  │  - WhatsAppMessage                                   │  │
│  └────────────┬─────────────────────────────────────────┘  │
└───────────────┼─────────────────────────────────────────────┘
                │
                │ SQLAlchemy ORM
                │
┌───────────────▼─────────────────────────────────────────────┐
│              DATABASE (SQLite/MySQL)                        │
│  Tables: users, council_members, official_travels,         │
│          expenses, whatsapp_messages                        │
└────────────────────────────────────────────────────────────┬┘
                                                              │
┌─────────────────────────────────────────────────────────────▼┐
│               EXTERNAL SERVICES                              │
│  - WhatsApp API (Fonnte/Twilio)                             │
│  - File System (Excel storage)                              │
└──────────────────────────────────────────────────────────────┘
```

## 2. FLOW DIAGRAM - PROSES UTAMA

### A. Login Flow
```
User → Login Page → Submit Credentials → Validate User
                                           │
                                           ├─ Valid → Create Session → Dashboard
                                           │
                                           └─ Invalid → Error Message → Login Page
```

### B. Input Perjalanan Dinas Flow
```
Admin → Form Input → Fill Data → Upload Excel
                                      │
                                      ▼
                    Validate Form & File
                            │
                ┌───────────┴───────────┐
                │                       │
            Invalid                  Valid
                │                       │
                ▼                       ▼
         Error Message        Save to Database
                │                       │
                └──────────┐            ├─ Create/Update CouncilMember
                           │            ├─ Create OfficialTravel
                           │            ├─ Parse Excel → Create Expenses
                           │            ├─ Generate WhatsApp Message
                           │            ├─ Send via API
                           │            └─ Log Message Status
                           │                    │
                           └────────────────────┼─ Success → Detail Page
                                                │
                                                └─ Failed → Error + Detail Page
```

### C. WhatsApp Sending Flow
```
Trigger Send → Format Message → Clean Phone Number
                                        │
                                        ▼
                                 Check API Enabled?
                                        │
                            ┌───────────┴───────────┐
                            │                       │
                        Disabled                 Enabled
                            │                       │
                            ▼                       ▼
                    Simulate Send            Call WhatsApp API
                            │                       │
                            │              ┌────────┴────────┐
                            │              │                 │
                            │          Success            Failed
                            │              │                 │
                            └──────────────┴─────────────────┘
                                            │
                                            ▼
                                  Log to Database
                                            │
                                            ▼
                                    Return Result
```

## 3. DATABASE SCHEMA (ERD)

```
┌──────────────────┐
│     users        │
├──────────────────┤
│ id (PK)          │
│ username         │
│ password_hash    │
│ full_name        │
│ role             │
│ created_at       │
└────────┬─────────┘
         │
         │ created_by (FK)
         │
         ▼
┌──────────────────────────────┐       ┌──────────────────────┐
│    official_travels          │       │   council_members    │
├──────────────────────────────┤       ├──────────────────────┤
│ id (PK)                      │       │ id (PK)              │
│ member_id (FK) ──────────────┼──────>│ name                 │
│ destination                  │       │ phone_number         │
│ departure_date               │       │ position             │
│ return_date                  │       │ created_at           │
│ total_amount                 │       └──────────────────────┘
│ excel_file                   │
│ status                       │
│ created_by (FK)              │
│ created_at                   │
└────┬─────────────────────┬───┘
     │                     │
     │                     │
     │ travel_id (FK)      │ travel_id (FK)
     │                     │
     ▼                     ▼
┌────────────────────┐   ┌──────────────────────┐
│    expenses        │   │  whatsapp_messages   │
├────────────────────┤   ├──────────────────────┤
│ id (PK)            │   │ id (PK)              │
│ travel_id (FK)     │   │ travel_id (FK)       │
│ expense_type       │   │ phone_number         │
│ amount             │   │ message_content      │
│ created_at         │   │ status               │
└────────────────────┘   │ response             │
                         │ sent_at              │
                         └──────────────────────┘
```

## 4. KOMPONEN UTAMA APLIKASI

### A. Backend Components

#### 1. Models (app/models/models.py)
- **User**: Autentikasi admin
- **CouncilMember**: Data anggota dewan
- **OfficialTravel**: Data perjalanan dinas
- **Expense**: Rincian biaya per perjalanan
- **WhatsAppMessage**: Log pesan yang dikirim

#### 2. Routes (app/routes/)
- **auth.py**: Login, logout
- **main.py**: 
  - Dashboard
  - CRUD perjalanan dinas
  - View members
  - View messages history

#### 3. Utils (app/utils/)
- **file_handler.py**: 
  - Upload file Excel
  - Parse Excel dengan Pandas
  - Validasi format
- **whatsapp_sender.py**:
  - Format pesan
  - Integrasi dengan WhatsApp API
  - Log pengiriman

### B. Frontend Components

#### Templates (Jinja2)
- **base.html**: Template dasar (navbar, sidebar, footer)
- **login.html**: Form login
- **dashboard.html**: Ringkasan data
- **travel_form.html**: Form input perjalanan
- **travel_detail.html**: Detail perjalanan + rincian
- **members.html**: Daftar anggota dewan
- **messages.html**: Riwayat pesan WhatsApp

#### Styling
- Bootstrap 5 untuk responsive design
- Bootstrap Icons untuk iconography
- Custom CSS untuk branding

## 5. TEKNOLOGI STACK

```
┌─────────────────────────────────────┐
│         Frontend Layer              │
│  - HTML5                            │
│  - Bootstrap 5                      │
│  - JavaScript (vanilla)             │
│  - Jinja2 Templates                 │
└─────────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│      Application Layer              │
│  - Flask 3.0 (Web Framework)        │
│  - Flask-Login (Authentication)     │
│  - Flask-SQLAlchemy (ORM)           │
│  - Werkzeug (Security & Utils)      │
└─────────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│        Business Logic               │
│  - Pandas (Excel processing)        │
│  - Requests (HTTP API calls)        │
│  - Python standard library          │
└─────────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│         Data Layer                  │
│  - SQLite (Development)             │
│  - MySQL (Production ready)         │
│  - SQLAlchemy ORM                   │
└─────────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│      External Services              │
│  - WhatsApp API (Fonnte/Twilio)     │
│  - File System (uploads/)           │
└─────────────────────────────────────┘
```

## 6. SECURITY MEASURES

1. **Authentication**
   - Flask-Login session management
   - Password hashing dengan Werkzeug
   - Login required decorators

2. **Input Validation**
   - Form validation
   - File type validation
   - SQL injection prevention (SQLAlchemy)

3. **File Upload**
   - Extension whitelist (.xlsx, .xls)
   - Size limit (16MB)
   - Secure filename

4. **Configuration**
   - Environment variables untuk sensitive data
   - Secret key untuk session encryption

## 7. DEPLOYMENT ARCHITECTURE (Production)

```
┌──────────────────────────────────────────────────────────┐
│                    Load Balancer                         │
│                   (Nginx/Apache)                         │
└────────────────────────┬─────────────────────────────────┘
                         │
         ┌───────────────┴───────────────┐
         │                               │
         ▼                               ▼
┌────────────────────┐          ┌────────────────────┐
│  Flask App         │          │  Flask App         │
│  (Gunicorn Worker) │          │  (Gunicorn Worker) │
└────────────────────┘          └────────────────────┘
         │                               │
         └───────────────┬───────────────┘
                         │
                         ▼
              ┌──────────────────────┐
              │  MySQL Database      │
              └──────────────────────┘
```

## 8. SCALABILITY CONSIDERATIONS

### Horizontal Scaling
- Multiple Gunicorn workers
- Load balancer untuk distribute traffic
- Stateless application design

### Database Optimization
- Indexing pada kolom yang sering di-query
- Connection pooling
- Read replicas untuk heavy read operations

### Caching (Future Enhancement)
- Redis untuk session storage
- Cache frequently accessed data
- CDN untuk static assets

## 9. MONITORING & LOGGING

### Application Logs
- Error logging
- Access logging
- WhatsApp API response logging

### Database Logs
- Query logging
- Slow query detection
- Backup logs

### Metrics to Monitor
- Response time
- Error rate
- WhatsApp delivery success rate
- Database connection pool
- Disk usage (uploads folder)

---

**Catatan**: Arsitektur ini dirancang untuk scalable dan maintainable, cocok untuk lingkungan pemerintahan dengan kebutuhan reliability tinggi.
