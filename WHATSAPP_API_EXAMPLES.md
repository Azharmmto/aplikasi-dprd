# CONTOH REQUEST WHATSAPP API

## 1. Menggunakan Fonnte (Recommended untuk Indonesia)

### A. Setup
1. Daftar di https://fonnte.com
2. Hubungkan nomor WhatsApp bisnis
3. Dapatkan API Key dari dashboard

### B. Endpoint
```
POST https://api.fonnte.com/send
```

### C. Headers
```
Authorization: YOUR_API_KEY
```

### D. Request Body (Form Data)
```json
{
  "target": "6281234567890",
  "message": "Yth. Bapak/Ibu *Ahmad Fauzi*,\n\nBerikut adalah rincian biaya perjalanan dinas Anda:\n\n1. Uang Harian: Rp 2.000.000\n2. Akomodasi Hotel: Rp 3.000.000\n3. Tiket Pesawat: Rp 2.500.000\n\n*Total yang Diterima: Rp 7.500.000*\n\nTerima kasih.\n\n_Bagian Keuangan DPRD Kota Makassar_"
}
```

### E. Contoh Kode Python
```python
import requests

url = "https://api.fonnte.com/send"

headers = {
    'Authorization': 'YOUR_API_KEY'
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
print(response.status_code)
print(response.text)
```

### F. Response Success
```json
{
  "status": true,
  "message": "Message sent successfully",
  "id": "msg_xxxxx"
}
```

### G. Response Failed
```json
{
  "status": false,
  "message": "Invalid phone number"
}
```

---

## 2. Menggunakan Twilio

### A. Setup
1. Daftar di https://www.twilio.com
2. Setup WhatsApp Sandbox atau WhatsApp Business API
3. Dapatkan Account SID dan Auth Token

### B. Install SDK
```bash
pip install twilio
```

### C. Contoh Kode Python
```python
from twilio.rest import Client

# Kredensial Twilio
account_sid = 'YOUR_ACCOUNT_SID'
auth_token = 'YOUR_AUTH_TOKEN'
client = Client(account_sid, auth_token)

# Format nomor WhatsApp
from_whatsapp_number = 'whatsapp:+14155238886'  # Twilio Sandbox Number
to_whatsapp_number = 'whatsapp:+6281234567890'  # Nomor tujuan

# Kirim pesan
message = client.messages.create(
    body='''Yth. Bapak/Ibu *Ahmad Fauzi*,

Berikut adalah rincian biaya perjalanan dinas Anda:

1. Uang Harian: Rp 2.000.000
2. Akomodasi Hotel: Rp 3.000.000
3. Tiket Pesawat: Rp 2.500.000

*Total yang Diterima: Rp 7.500.000*

Terima kasih.

_Bagian Keuangan DPRD Kota Makassar_''',
    from_=from_whatsapp_number,
    to=to_whatsapp_number
)

print(f"Message SID: {message.sid}")
print(f"Status: {message.status}")
```

### D. Response
```python
# Message object properties
message.sid         # Unique message ID
message.status      # 'queued', 'sent', 'delivered', 'failed'
message.error_code  # Error code jika gagal
message.error_message  # Error message jika gagal
```

---

## 3. Menggunakan WhatsApp Business API (Official)

### A. Requirement
- Akun WhatsApp Business verified
- Facebook Business Manager
- Approval dari Meta

### B. Endpoint
```
POST https://graph.facebook.com/v17.0/{phone-number-id}/messages
```

### C. Headers
```
Authorization: Bearer YOUR_ACCESS_TOKEN
Content-Type: application/json
```

### D. Request Body
```json
{
  "messaging_product": "whatsapp",
  "to": "6281234567890",
  "type": "text",
  "text": {
    "body": "Yth. Bapak/Ibu Ahmad Fauzi,\n\nBerikut adalah rincian biaya perjalanan dinas Anda:\n\n1. Uang Harian: Rp 2.000.000\n2. Akomodasi Hotel: Rp 3.000.000\n\nTotal: Rp 5.000.000\n\nTerima kasih.\n\nBagian Keuangan DPRD Kota Makassar"
  }
}
```

### E. Contoh Python
```python
import requests
import json

url = "https://graph.facebook.com/v17.0/YOUR_PHONE_NUMBER_ID/messages"

headers = {
    "Authorization": "Bearer YOUR_ACCESS_TOKEN",
    "Content-Type": "application/json"
}

data = {
    "messaging_product": "whatsapp",
    "to": "6281234567890",
    "type": "text",
    "text": {
        "body": "Pesan Anda di sini"
    }
}

response = requests.post(url, headers=headers, data=json.dumps(data))
print(response.json())
```

---

## 4. Custom Gateway / Self-Hosted

### Menggunakan WA Web API (Baileys/Whatsapp-Web.js)

**Catatan**: Unofficial dan melanggar ToS WhatsApp

```python
# Endpoint custom gateway
url = "http://your-gateway-server.com/send"

# Request
data = {
    "phone": "6281234567890",
    "message": "Your message here"
}

response = requests.post(url, json=data)
```

---

## 5. Testing dengan cURL

### Fonnte
```bash
curl -X POST https://api.fonnte.com/send \
  -H "Authorization: YOUR_API_KEY" \
  -d "target=6281234567890" \
  -d "message=Test message from DPRD"
```

### Twilio (menggunakan Auth)
```bash
curl -X POST https://api.twilio.com/2010-04-01/Accounts/YOUR_ACCOUNT_SID/Messages.json \
  --data-urlencode "Body=Test message" \
  --data-urlencode "From=whatsapp:+14155238886" \
  --data-urlencode "To=whatsapp:+6281234567890" \
  -u YOUR_ACCOUNT_SID:YOUR_AUTH_TOKEN
```

---

## 6. Format Pesan untuk Aplikasi DPRD

### Template Standar
```
Yth. Bapak/Ibu *[NAMA_ANGGOTA_DEWAN]*,

Berikut adalah rincian biaya perjalanan dinas Anda:

1. [JENIS_BIAYA_1]: Rp [JUMLAH_1]
2. [JENIS_BIAYA_2]: Rp [JUMLAH_2]
3. [JENIS_BIAYA_3]: Rp [JUMLAH_3]
...

*Total yang Diterima: Rp [TOTAL_AMOUNT]*

Terima kasih.

_Bagian Keuangan DPRD Kota Makassar_
```

### Dengan Format WhatsApp
- `*bold text*` untuk teks tebal
- `_italic text_` untuk teks miring
- `~strikethrough~` untuk coret
- ``` untuk code/monospace

---

## 7. Error Handling

### Common Errors

1. **Invalid Phone Number**
   - Pastikan format: 628xxx (Indonesia)
   - Nomor harus terdaftar di WhatsApp

2. **Unauthorized**
   - Cek API Key / Access Token
   - Pastikan tidak expired

3. **Rate Limit Exceeded**
   - Batasi jumlah pesan per menit
   - Implement retry dengan backoff

4. **Network Error**
   - Implement timeout
   - Retry mechanism

### Contoh Error Handling
```python
import time

def send_with_retry(phone, message, max_retries=3):
    for attempt in range(max_retries):
        try:
            response = send_whatsapp(phone, message)
            if response.status_code == 200:
                return {'success': True, 'response': response.json()}
        except Exception as e:
            if attempt < max_retries - 1:
                time.sleep(2 ** attempt)  # Exponential backoff
                continue
            return {'success': False, 'error': str(e)}
    
    return {'success': False, 'error': 'Max retries exceeded'}
```

---

## 8. Best Practices

1. **Validasi Nomor**
   - Cek format sebelum kirim
   - Simpan nomor dalam format internasional

2. **Rate Limiting**
   - Batasi jumlah pesan per detik/menit
   - Queue pesan jika batch sending

3. **Logging**
   - Log setiap request/response
   - Simpan status pengiriman

4. **Privacy**
   - Jangan log isi pesan sensitif
   - Encrypt API keys

5. **Testing**
   - Test di sandbox/staging dulu
   - Gunakan nomor test

---

**Rekomendasi untuk DPRD Makassar:**
- **Development/Testing**: Gunakan mode simulasi (WHATSAPP_ENABLED=False)
- **Production**: Gunakan Fonnte (mudah, support Bahasa Indonesia, legal)
- **Alternative**: Twilio (lebih mahal tapi reliable)
