#!/usr/bin/env python3
"""
Quick test script untuk memverifikasi instalasi aplikasi
"""

import sys
import subprocess

def check_python_version():
    """Check Python version"""
    print("🔍 Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} - OK")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor}.{version.micro} - Need Python 3.8+")
        return False

def check_dependencies():
    """Check if required packages are installed"""
    print("\n🔍 Checking dependencies...")
    required = [
        'flask',
        'flask_sqlalchemy',
        'flask_login',
        'pandas',
        'openpyxl',
        'requests',
        'werkzeug'
    ]
    
    missing = []
    for package in required:
        try:
            __import__(package)
            print(f"✅ {package} - Installed")
        except ImportError:
            print(f"❌ {package} - Not installed")
            missing.append(package)
    
    return len(missing) == 0, missing

def check_files():
    """Check if required files exist"""
    print("\n🔍 Checking required files...")
    import os
    
    required_files = [
        'run.py',
        'config.py',
        'requirements.txt',
        'app/__init__.py',
        'app/app_factory.py',
        'app/models/models.py',
        'app/routes/auth.py',
        'app/routes/main.py',
        'app/utils/file_handler.py',
        'app/utils/whatsapp_sender.py',
        'app/templates/base.html',
        'app/templates/login.html',
        'app/templates/dashboard.html'
    ]
    
    all_exist = True
    for filepath in required_files:
        if os.path.exists(filepath):
            print(f"✅ {filepath}")
        else:
            print(f"❌ {filepath} - Missing")
            all_exist = False
    
    return all_exist

def check_folders():
    """Check if required folders exist"""
    print("\n🔍 Checking required folders...")
    import os
    
    required_folders = [
        'app',
        'app/models',
        'app/routes',
        'app/utils',
        'app/templates',
        'app/static',
        'uploads',
        'examples'
    ]
    
    all_exist = True
    for folder in required_folders:
        if os.path.exists(folder) and os.path.isdir(folder):
            print(f"✅ {folder}/")
        else:
            print(f"❌ {folder}/ - Missing")
            all_exist = False
    
    return all_exist

def test_import_app():
    """Test if app can be imported"""
    print("\n🔍 Testing application import...")
    try:
        from app.app_factory import create_app
        app = create_app()
        print("✅ Application created successfully")
        return True
    except Exception as e:
        print(f"❌ Failed to create application: {str(e)}")
        return False

def main():
    print("=" * 60)
    print("🚀 APLIKASI DPRD MAKASSAR - SYSTEM CHECK")
    print("=" * 60)
    
    results = []
    
    # Check Python version
    results.append(check_python_version())
    
    # Check dependencies
    deps_ok, missing = check_dependencies()
    results.append(deps_ok)
    
    # Check files
    results.append(check_files())
    
    # Check folders
    results.append(check_folders())
    
    # Test import
    results.append(test_import_app())
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 SUMMARY")
    print("=" * 60)
    
    if all(results):
        print("✅ All checks passed! Application is ready to run.")
        print("\n🚀 To start the application, run:")
        print("   python run.py")
        print("\n🌐 Then open: http://localhost:5000")
        print("👤 Login: admin / admin123")
        return 0
    else:
        print("❌ Some checks failed. Please fix the issues above.")
        if not deps_ok:
            print("\n💡 To install missing dependencies, run:")
            print("   pip install -r requirements.txt")
        return 1

if __name__ == '__main__':
    sys.exit(main())
