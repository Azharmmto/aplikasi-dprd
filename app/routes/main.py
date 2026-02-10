from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user
from datetime import datetime
from app.models.models import OfficialTravel, CouncilMember, Expense, WhatsAppMessage
from app.utils.file_handler import allowed_file, save_upload_file, parse_excel_file, format_currency
from app.utils.whatsapp_sender import send_whatsapp_message, format_whatsapp_message
from app import db

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
@login_required
def dashboard():
    travels = OfficialTravel.query.order_by(OfficialTravel.created_at.desc()).all()
    total_travels = OfficialTravel.query.count()
    total_members = CouncilMember.query.count()
    total_amount = db.session.query(db.func.sum(OfficialTravel.total_amount)).scalar() or 0
    
    return render_template('dashboard.html',
                         travels=travels,
                         total_travels=total_travels,
                         total_members=total_members,
                         total_amount=total_amount,
                         format_currency=format_currency)

@main_bp.route('/travels/new', methods=['GET', 'POST'])
@login_required
def new_travel():
    if request.method == 'POST':
        try:
            # Get or create council member
            member_name = request.form.get('member_name')
            phone_number = request.form.get('phone_number')
            
            member = CouncilMember.query.filter_by(phone_number=phone_number).first()
            if not member:
                member = CouncilMember(name=member_name, phone_number=phone_number)
                db.session.add(member)
                db.session.flush()
            else:
                # Update name if changed
                member.name = member_name
            
            # Create travel record
            travel = OfficialTravel(
                member_id=member.id,
                destination=request.form.get('destination'),
                departure_date=datetime.strptime(request.form.get('departure_date'), '%Y-%m-%d'),
                return_date=datetime.strptime(request.form.get('return_date'), '%Y-%m-%d'),
                total_amount=float(request.form.get('total_amount')),
                created_by=current_user.id,
                status='pending'
            )
            
            # Handle file upload
            if 'excel_file' in request.files:
                file = request.files['excel_file']
                if file and allowed_file(file.filename):
                    filename = save_upload_file(file)
                    travel.excel_file = filename
                    
                    # Parse Excel and create expenses
                    expenses_data = parse_excel_file(filename)
                    
                    db.session.add(travel)
                    db.session.flush()
                    
                    for exp_data in expenses_data:
                        expense = Expense(
                            travel_id=travel.id,
                            expense_type=exp_data['expense_type'],
                            amount=exp_data['amount']
                        )
                        db.session.add(expense)
                    
                    # Generate and send WhatsApp message
                    message_content = format_whatsapp_message(
                        member.name,
                        expenses_data,
                        travel.total_amount
                    )
                    
                    result = send_whatsapp_message(
                        member.phone_number,
                        message_content,
                        travel.id
                    )
                    
                    travel.status = 'sent' if result['success'] else 'failed'
                    
                    db.session.commit()
                    
                    if result['success']:
                        flash(f'Data berhasil disimpan dan pesan WhatsApp terkirim ke {result["phone"]}!', 'success')
                    else:
                        flash(f'Data tersimpan, tetapi gagal mengirim WhatsApp: {result["message"]}', 'warning')
                    
                    return redirect(url_for('main.travel_detail', travel_id=travel.id))
                else:
                    flash('File Excel tidak valid!', 'danger')
            else:
                flash('File Excel wajib diupload!', 'danger')
        
        except Exception as e:
            db.session.rollback()
            flash(f'Terjadi kesalahan: {str(e)}', 'danger')
    
    members = CouncilMember.query.order_by(CouncilMember.name).all()
    return render_template('travel_form.html', members=members)

@main_bp.route('/travels/<int:travel_id>')
@login_required
def travel_detail(travel_id):
    travel = OfficialTravel.query.get_or_404(travel_id)
    return render_template('travel_detail.html', travel=travel, format_currency=format_currency)

@main_bp.route('/travels/<int:travel_id>/resend')
@login_required
def resend_whatsapp(travel_id):
    travel = OfficialTravel.query.get_or_404(travel_id)
    
    expenses_data = [{'expense_type': e.expense_type, 'amount': e.amount} for e in travel.expenses]
    
    message_content = format_whatsapp_message(
        travel.member.name,
        expenses_data,
        travel.total_amount
    )
    
    result = send_whatsapp_message(
        travel.member.phone_number,
        message_content,
        travel.id
    )
    
    if result['success']:
        travel.status = 'sent'
        db.session.commit()
        flash(f'Pesan WhatsApp berhasil dikirim ulang ke {result["phone"]}!', 'success')
    else:
        flash(f'Gagal mengirim WhatsApp: {result["message"]}', 'danger')
    
    return redirect(url_for('main.travel_detail', travel_id=travel_id))

@main_bp.route('/members')
@login_required
def members():
    members_list = CouncilMember.query.order_by(CouncilMember.name).all()
    return render_template('members.html', members=members_list)

@main_bp.route('/messages')
@login_required
def messages():
    messages_list = WhatsAppMessage.query.order_by(WhatsAppMessage.sent_at.desc()).all()
    return render_template('messages.html', messages=messages_list)
