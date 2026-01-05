#!/bin/bash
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
