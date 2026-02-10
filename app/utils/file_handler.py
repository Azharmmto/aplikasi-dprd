import pandas as pd
import os
from werkzeug.utils import secure_filename
from config import Config

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in Config.ALLOWED_EXTENSIONS

def save_upload_file(file):
    """Save uploaded file and return filename"""
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        # Add timestamp to avoid conflicts
        from datetime import datetime
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        name, ext = os.path.splitext(filename)
        filename = f"{name}_{timestamp}{ext}"
        
        filepath = os.path.join(Config.UPLOAD_FOLDER, filename)
        file.save(filepath)
        return filename
    return None

def parse_excel_file(filename):
    """Parse Excel file and return list of expenses"""
    filepath = os.path.join(Config.UPLOAD_FOLDER, filename)
    
    try:
        df = pd.read_excel(filepath)
        
        # Expected columns: 'Jenis Biaya' or 'Expense Type', 'Jumlah' or 'Amount'
        # Normalize column names
        df.columns = df.columns.str.strip()
        
        # Try to find the right columns
        expense_type_col = None
        amount_col = None
        
        for col in df.columns:
            col_lower = col.lower()
            if 'jenis' in col_lower or 'type' in col_lower or 'biaya' in col_lower:
                expense_type_col = col
            elif 'jumlah' in col_lower or 'amount' in col_lower or 'nominal' in col_lower:
                amount_col = col
        
        if not expense_type_col or not amount_col:
            raise ValueError("Excel file must contain 'Jenis Biaya/Type' and 'Jumlah/Amount' columns")
        
        expenses = []
        for _, row in df.iterrows():
            expense_type = str(row[expense_type_col]).strip()
            amount = row[amount_col]
            
            # Skip empty rows
            if pd.isna(expense_type) or expense_type == '' or expense_type == 'nan':
                continue
            
            # Convert amount to float
            if isinstance(amount, str):
                amount = amount.replace('Rp', '').replace('.', '').replace(',', '').strip()
            
            try:
                amount = float(amount)
            except (ValueError, TypeError):
                continue
            
            expenses.append({
                'expense_type': expense_type,
                'amount': amount
            })
        
        return expenses
    
    except Exception as e:
        raise Exception(f"Error parsing Excel file: {str(e)}")

def format_currency(amount):
    """Format amount to Indonesian Rupiah"""
    return f"Rp {amount:,.0f}".replace(',', '.')
