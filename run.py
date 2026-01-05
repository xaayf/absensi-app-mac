#!/usr/bin/env python3
"""
Script untuk menjalankan aplikasi absensi di Mac
Jalankan: python3 run.py
"""

import os
import sys
import subprocess
import platform

def print_header():
    print("=" * 50)
    print("   🍎 APLIKASI REKAP ABSENSI untuk Mac")
    print("=" * 50)
    print()

def check_python():
    """Cek Python 3"""
    print("1. Checking Python 3...")
    try:
        result = subprocess.run(["python3", "--version"], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"   ✅ {result.stdout.strip()}")
            return True
        else:
            print("   ❌ Python 3 tidak ditemukan!")
            return False
    except:
        print("   ❌ Python 3 tidak ditemukan!")
        return False

def check_pip():
    """Cek pip3"""
    print("\n2. Checking pip3...")
    try:
        result = subprocess.run(["pip3", "--version"], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"   ✅ {result.stdout.strip()}")
            return True
        else:
            print("   ❌ pip3 tidak ditemukan!")
            return False
    except:
        print("   ❌ pip3 tidak ditemukan!")
        return False

def check_requirements():
    """Cek requirements"""
    print("\n3. Checking requirements...")
    required = ['PyQt6', 'pandas', 'numpy', 'matplotlib', 'openpyxl']
    
    missing = []
    for package in required:
        try:
            if package == 'PyQt6':
                __import__('PyQt6')
            else:
                __import__(package)
            print(f"   ✅ {package} sudah terinstall")
        except ImportError:
            missing.append(package)
            print(f"   ❌ {package} belum terinstall")
    
    return missing

def install_requirements(missing):
    """Install requirements yang belum ada"""
    if not missing:
        return True
    
    print(f"\n⚠  {len(missing)} package belum terinstall: {', '.join(missing)}")
    choice = input("   Install sekarang? (y/n): ")
    
    if choice.lower() != 'y':
        return False
    
    print("\n📦 Installing packages...")
    for package in missing:
        print(f"   Installing {package}...")
        try:
            subprocess.run(["pip3", "install", package], check=True)
            print(f"   ✅ {package} berhasil diinstall")
        except subprocess.CalledProcessError:
            print(f"   ❌ Gagal install {package}")
            return False
    
    return True

def setup_folders():
    """Setup folder yang diperlukan"""
    print("\n4. Setting up folders...")
    folders = ['data', 'exports', 'backup', 'images']
    
    for folder in folders:
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"   ✅ Folder '{folder}' dibuat")
        else:
            print(f"   ✅ Folder '{folder}' sudah ada")
    
    return True

def main():
    """Fungsi utama"""
    print_header()
    
    # Cek sistem operasi
    system = platform.system()
    if system != "Darwin":
        print("⚠  Warning: Sistem operasi bukan macOS")
        print("   Aplikasi ini dioptimalkan untuk macOS")
        proceed = input("   Lanjutkan? (y/n): ")
        if proceed.lower() != 'y':
            return
    
    # Cek Python
    if not check_python():
        print("\n❌ Silakan install Python 3 terlebih dahulu:")
        print("   brew install python")
        print("   atau download dari python.org")
        return
    
    # Cek pip
    if not check_pip():
        print("\n❌ pip3 tidak ditemukan.")
        print("   Install dengan: curl https://bootstrap.pypa.io/get-pip.py | python3")
        return
    
    # Cek requirements
    missing = check_requirements()
    
    # Install requirements jika ada yang missing
    if missing and not install_requirements(missing):
        print("\n❌ Tidak dapat melanjutkan tanpa requirements.")
        return
    
    # Setup folders
    setup_folders()
    
    print("\n" + "=" * 50)
    print("   ✅ SEMUA PERSYARATAN TERPENUHI!")
    print("=" * 50)
    print("\n🚀 Menjalankan aplikasi...")
    print("   (Tunggu beberapa saat, aplikasi sedang dimulai)")
    print()
    
    # Jalankan aplikasi
    try:
        from main import main as run_app
        run_app()
    except KeyboardInterrupt:
        print("\n👋 Aplikasi dihentikan oleh user")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\n💡 Tips troubleshooting:")
        print("1. Pastikan semua requirements terinstall: pip3 install PyQt6 pandas numpy matplotlib openpyxl")
        print("2. Hapus folder __pycache__ jika ada")
        print("3. Hapus file data/absensi.db jika ada masalah database")
        print("4. Coba jalankan ulang: python3 run.py")

if __name__ == "__main__":
    main()