import requests
from datetime import datetime
from config import Config
from app.models.models import WhatsAppMessage
from app import db

def format_whatsapp_message(council_member_name, expenses, total_amount):
    """Format WhatsApp message content"""
    
    # Determine salutation
    salutation = "Bapak/Ibu"
    
    message = f"Yth. {salutation} *{council_member_name}*,\n\n"
    message += "Berikut adalah rincian biaya perjalanan dinas Anda:\n\n"
    
    for idx, expense in enumerate(expenses, 1):
        amount_formatted = format_currency(expense['amount'])
        message += f"{idx}. {expense['expense_type']}: {amount_formatted}\n"
    
    message += f"\n*Total yang Diterima: {format_currency(total_amount)}*\n\n"
    message += "Terima kasih.\n\n"
    message += "_Bagian Keuangan DPRD Kota Makassar_"
    
    return message

def format_currency(amount):
    """Format amount to Indonesian Rupiah"""
    return f"Rp {amount:,.0f}".replace(',', '.')

def send_whatsapp_message(phone_number, message_content, travel_id):
    """Send WhatsApp message via API and log to database"""
    
    # Clean phone number (remove spaces, dashes, etc.)
    phone_clean = phone_number.replace(' ', '').replace('-', '').replace('+', '')
    
    # Ensure phone starts with 62 (Indonesia country code)
    if phone_clean.startswith('0'):
        phone_clean = '62' + phone_clean[1:]
    elif not phone_clean.startswith('62'):
        phone_clean = '62' + phone_clean
    
    # Create message log
    wa_message = WhatsAppMessage(
        travel_id=travel_id,
        phone_number=phone_clean,
        message_content=message_content,
        status='pending'
    )
    
    if not Config.WHATSAPP_ENABLED:
        # Simulate sending (for development/testing)
        wa_message.status = 'simulated'
        wa_message.response = 'WhatsApp API is disabled. Message simulation mode.'
        db.session.add(wa_message)
        db.session.commit()
        return {
            'success': True,
            'message': 'Message simulated (WhatsApp API disabled)',
            'phone': phone_clean
        }
    
    try:
        # Example using Fonnte API (you can change to Twilio or other provider)
        payload = {
            'target': phone_clean,
            'message': message_content,
        }
        
        headers = {
            'Authorization': Config.WHATSAPP_API_KEY
        }
        
        response = requests.post(
            Config.WHATSAPP_API_URL,
            data=payload,
            headers=headers,
            timeout=30
        )
        
        wa_message.response = response.text
        
        if response.status_code == 200:
            wa_message.status = 'sent'
            db.session.add(wa_message)
            db.session.commit()
            return {
                'success': True,
                'message': 'WhatsApp message sent successfully',
                'phone': phone_clean
            }
        else:
            wa_message.status = 'failed'
            db.session.add(wa_message)
            db.session.commit()
            return {
                'success': False,
                'message': f'Failed to send WhatsApp message: {response.text}',
                'phone': phone_clean
            }
    
    except Exception as e:
        wa_message.status = 'error'
        wa_message.response = str(e)
        db.session.add(wa_message)
        db.session.commit()
        return {
            'success': False,
            'message': f'Error sending WhatsApp message: {str(e)}',
            'phone': phone_clean
        }
