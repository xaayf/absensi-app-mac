#!/usr/bin/env python3
"""
Setup untuk Mac
Jalankan: python3 setup_mac.py
"""

import subprocess
import sys
import os

def run_command(cmd):
    """Jalankan perintah terminal"""
    print(f"→ {cmd}")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"⚠  Error: {result.stderr}")
    return result

def main():
    print("🍎 Setup Aplikasi Absensi untuk Mac")
    print("=" * 50)
    
    # 1. Cek Python
    print("\n1. Checking Python...")
    result = run_command("python3 --version")
    if result.returncode == 0:
        print(f"✅ {result.stdout.strip()}")
    else:
        print("❌ Python 3 tidak ditemukan!")
        print("   Install dengan: brew install python")
        return
    
    # 2. Cek pip3
    print("\n2. Checking pip3...")
    result = run_command("pip3 --version")
    if result.returncode == 0:
        print(f"✅ {result.stdout.strip()}")
    else:
        print("❌ pip3 tidak ditemukan!")
        print("   Install dengan: curl https://bootstrap.pypa.io/get-pip.py | python3")
        return
    
    # 3. Buat folder
    print("\n3. Membuat folder...")
    folders = ['data', 'exports', 'backup', 'images']
    for folder in folders:
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"   ✅ Folder '{folder}' dibuat")
        else:
            print(f"   ✅ Folder '{folder}' sudah ada")
    
    # 4. Install requirements
    print("\n4. Menginstall package Python...")
    requirements = [
        "PyQt6==6.5.0",
        "pandas==2.0.3",
        "numpy==1.24.3",
        "matplotlib==3.7.2",
        "openpyxl==3.1.2"
    ]
    
    for package in requirements:
        print(f"   📦 Installing {package}...")
        result = run_command(f"pip3 install {package}")
        if result.returncode == 0:
            print(f"   ✅ {package} berhasil")
        else:
            print(f"   ❌ Gagal install {package}")
    
    # 5. Buat executable script
    print("\n5. Membuat executable script...")
    with open("install_mac.sh", "w") as f:
        f.write('''#!/bin/bash
echo "========================================"
echo "   INSTALASI APLIKASI ABSENSI (Mac)"
echo "========================================"
echo
echo "📦 Menginstall package..."
python3 -m pip install PyQt6 pandas numpy matplotlib openpyxl
echo
echo "📁 Membuat folder..."
mkdir -p data exports backup images
echo
echo "✅ Instalasi selesai!"
echo
echo "Untuk menjalankan aplikasi:"
echo "1. Buka Terminal di folder ini"
echo "2. Jalankan: python3 run.py"
echo
echo "Atau klik 2x file: run_mac.sh"
echo
''')
    
    with open("run_mac.sh", "w") as f:
        f.write('''#!/bin/bash
echo "========================================"
echo "   APLIKASI REKAP ABSENSI"
echo "========================================"
echo
echo "🚀 Menjalankan aplikasi..."
echo
python3 run.py
''')
    
    # Buat file executable
    run_command("chmod +x install_mac.sh")
    run_command("chmod +x run_mac.sh")
    
    print("\n" + "=" * 50)
    print("   🎉 SETUP SELESAI!")
    print("=" * 50)
    print("\nLangkah selanjutnya:")
    print("1. Untuk install: ./install_mac.sh")
    print("2. Untuk menjalankan: ./run_mac.sh")
    print("\nAtau langsung jalankan: python3 run.py")
    print("\n📝 Catatan untuk Mac:")
    print("• Gunakan python3 (bukan python)")
    print("• Gunakan pip3 (bukan pip)")
    print("• Jika ada masalah Tkinter: brew install python-tk")

if __name__ == "__main__":
    main()