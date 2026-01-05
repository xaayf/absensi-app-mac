#!/usr/bin/env python3
"""
Aplikasi Rekap Absensi untuk Mac
"""

import sys
import os
from datetime import datetime, timedelta
import pandas as pd

# Cek jika library PyQt6 belum terinstall
try:
    from PyQt6.QtWidgets import *
    from PyQt6.QtCore import *
    from PyQt6.QtGui import *
    print("✅ PyQt6 sudah terinstall")
except ImportError:
    print("❌ PyQt6 belum terinstall!")
    print("Jalankan: pip3 install PyQt6")
    sys.exit(1)

from database import DatabaseManager

class AplikasiAbsensi(QMainWindow):
    """Aplikasi utama untuk rekap absensi"""
    
    def __init__(self):
        super().__init__()
        self.db = DatabaseManager()
        self.setup_ui()
        
    def setup_ui(self):
        """Setup antarmuka pengguna"""
        self.setWindowTitle("Aplikasi Rekap Absensi v1.0 - Mac")
        self.setGeometry(100, 100, 1000, 700)
        
        # Buat tab utama
        self.tabs = QTabWidget()
        
        # Tab 1: Dashboard
        self.tab1 = self.create_dashboard_tab()
        self.tabs.addTab(self.tab1, "🏠 Dashboard")
        
        # Tab 2: Input Absensi
        self.tab2 = self.create_input_tab()
        self.tabs.addTab(self.tab2, "📝 Input Absensi")
        
        # Tab 3: Rekap
        self.tab3 = self.create_rekap_tab()
        self.tabs.addTab(self.tab3, "📋 Rekap")
        
        # Tab 4: Kelola Data
        self.tab4 = self.create_kelola_tab()
        self.tabs.addTab(self.tab4, "⚙️ Kelola Data")
        
        self.setCentralWidget(self.tabs)
        
        # Status bar
        self.statusBar().showMessage("Aplikasi siap digunakan")
        
    def create_dashboard_tab(self):
        """Membuat tab dashboard"""
        tab = QWidget()
        layout = QVBoxLayout()
        
        # Judul
        title = QLabel("📊 Dashboard Statistik")
        title.setStyleSheet("font-size: 20px; font-weight: bold; margin: 20px;")
        layout.addWidget(title)
        
        # Grid untuk statistik
        grid = QGridLayout()
        
        # Card 1: Total Mahasiswa
        card1 = QGroupBox("Total Mahasiswa")
        card1_layout = QVBoxLayout()
        self.label_total = QLabel("Loading...")
        self.label_total.setStyleSheet("font-size: 24px; color: #3498db;")
        card1_layout.addWidget(self.label_total)
        card1.setLayout(card1_layout)
        grid.addWidget(card1, 0, 0)
        
        # Card 2: Hadir Hari Ini
        card2 = QGroupBox("Hadir Hari Ini")
        card2_layout = QVBoxLayout()
        self.label_hadir = QLabel("Loading...")
        self.label_hadir.setStyleSheet("font-size: 24px; color: #2ecc71;")
        card2_layout.addWidget(self.label_hadir)
        card2.setLayout(card2_layout)
        grid.addWidget(card2, 0, 1)
        
        # Card 3: Persentase
        card3 = QGroupBox("Persentase Kehadiran")
        card3_layout = QVBoxLayout()
        self.label_persentase = QLabel("Loading...")
        self.label_persentase.setStyleSheet("font-size: 24px; color: #e74c3c;")
        card3_layout.addWidget(self.label_persentase)
        card3.setLayout(card3_layout)
        grid.addWidget(card3, 0, 2)
        
        layout.addLayout(grid)
        
        # Tombol refresh
        btn_refresh = QPushButton("🔄 Refresh Data")
        btn_refresh.clicked.connect(self.update_dashboard)
        btn_refresh.setStyleSheet("padding: 10px; margin: 10px;")
        layout.addWidget(btn_refresh)
        
        # Info terakhir update
        self.label_update = QLabel("")
        self.label_update.setStyleSheet("color: #7f8c8d; font-style: italic;")
        layout.addWidget(self.label_update)
        
        tab.setLayout(layout)
        
        # Update data pertama kali
        self.update_dashboard()
        
        return tab
    
    def create_input_tab(self):
        """Membuat tab input absensi"""
        tab = QWidget()
        layout = QVBoxLayout()
        
        # Form input
        form_group = QGroupBox("Form Input Absensi")
        form_layout = QFormLayout()
        
        # NIM
        self.input_nim = QLineEdit()
        self.input_nim.setPlaceholderText("Masukkan NIM (contoh: 123456)")
        form_layout.addRow("NIM:", self.input_nim)
        
        # Nama (auto-fill)
        self.input_nama = QLineEdit()
        self.input_nama.setReadOnly(True)
        form_layout.addRow("Nama:", self.input_nama)
        
        # Kelas
        self.input_kelas = QComboBox()
        self.input_kelas.addItems(["TI-2021-A", "TI-2021-B", "SI-2021-A", "SI-2021-B", "TI-2022-A", "TI-2022-B"])
        form_layout.addRow("Kelas:", self.input_kelas)
        
        # Mata Kuliah
        self.input_matkul = QComboBox()
        self.input_matkul.addItems([
            "Pemrograman Berorientasi Objek",
            "Pemrograman Web", 
            "Sistem Basis Data",
            "Machine Learning",
            "Jaringan Komputer"
        ])
        form_layout.addRow("Mata Kuliah:", self.input_matkul)
        
        # Semester
        self.input_semester = QComboBox()
        self.input_semester.addItems(["1", "2", "3", "4", "5", "6", "7", "8"])
        form_layout.addRow("Semester:", self.input_semester)
        
        # Status
        self.input_status = QComboBox()
        self.input_status.addItems(["Hadir", "Izin", "Sakit", "Alpha"])
        form_layout.addRow("Status:", self.input_status)
        
        # Tanggal
        self.input_tanggal = QDateEdit()
        self.input_tanggal.setDate(QDate.currentDate())
        self.input_tanggal.setCalendarPopup(True)
        form_layout.addRow("Tanggal:", self.input_tanggal)
        
        form_group.setLayout(form_layout)
        layout.addWidget(form_group)
        
        # Tombol
        btn_layout = QHBoxLayout()
        
        btn_simpan = QPushButton("💾 Simpan Absensi")
        btn_simpan.clicked.connect(self.simpan_absen)
        btn_simpan.setStyleSheet("background-color: #27ae60; color: white; padding: 12px; font-weight: bold;")
        
        btn_clear = QPushButton("🗑️ Clear Form")
        btn_clear.clicked.connect(self.clear_form)
        btn_clear.setStyleSheet("background-color: #e67e22; color: white; padding: 12px;")
        
        btn_layout.addWidget(btn_simpan)
        btn_layout.addWidget(btn_clear)
        layout.addLayout(btn_layout)
        
        # Tabel absensi hari ini
        layout.addWidget(QLabel("📅 Absensi Hari Ini:"))
        self.table_absen = QTableWidget()
        self.table_absen.setColumnCount(7)
        self.table_absen.setHorizontalHeaderLabels(["NIM", "Nama", "Kelas", "Mata Kuliah", "Status", "Tanggal", "Waktu"])
        
        # Atur lebar kolom
        header = self.table_absen.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)  # NIM
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)  # Nama
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)  # Kelas
        
        layout.addWidget(self.table_absen)
        
        tab.setLayout(layout)
        
        # Auto-fill nama ketika NIM diisi
        self.input_nim.textChanged.connect(self.auto_fill_nama)
        
        # Load data absensi hari ini
        self.load_absen_hari_ini()
        
        return tab
    
    def create_rekap_tab(self):
        """Membuat tab rekap"""
        tab = QWidget()
        layout = QVBoxLayout()
        
        # Pilihan periode
        period_group = QGroupBox("Pilih Periode")
        period_layout = QHBoxLayout()
        
        # Jenis rekap
        self.rekap_type = QComboBox()
        self.rekap_type.addItems(["Mingguan", "Bulanan", "Semester", "Custom"])
        self.rekap_type.currentTextChanged.connect(self.update_period_fields)
        period_layout.addWidget(QLabel("Jenis Rekap:"))
        period_layout.addWidget(self.rekap_type)
        
        # Tahun
        self.input_tahun = QSpinBox()
        self.input_tahun.setRange(2020, 2030)
        self.input_tahun.setValue(datetime.now().year)
        period_layout.addWidget(QLabel("Tahun:"))
        period_layout.addWidget(self.input_tahun)
        
        # Minggu/Bulan
        self.input_periode = QSpinBox()
        period_layout.addWidget(QLabel("Minggu:"))
        period_layout.addWidget(self.input_periode)
        
        # Semester combo
        self.input_semester_rekap = QComboBox()
        self.input_semester_rekap.addItems(["1 (Ganjil)", "2 (Genap)"])
        period_layout.addWidget(QLabel("Semester:"))
        period_layout.addWidget(self.input_semester_rekap)
        self.input_semester_rekap.hide()
        
        # Custom dates
        self.start_date = QDateEdit()
        self.start_date.setDate(QDate.currentDate().addMonths(-1))
        period_layout.addWidget(QLabel("Dari:"))
        period_layout.addWidget(self.start_date)
        self.start_date.hide()
        
        self.end_date = QDateEdit()
        self.end_date.setDate(QDate.currentDate())
        period_layout.addWidget(QLabel("Sampai:"))
        period_layout.addWidget(self.end_date)
        self.end_date.hide()
        
        period_group.setLayout(period_layout)
        layout.addWidget(period_group)
        
        # Filter tambahan
        filter_group = QGroupBox("Filter Tambahan")
        filter_layout = QHBoxLayout()
        
        self.filter_kelas = QComboBox()
        self.filter_kelas.addItem("Semua Kelas")
        self.filter_kelas.addItems(["TI-2021-A", "TI-2021-B", "SI-2021-A", "SI-2021-B", "TI-2022-A", "TI-2022-B"])
        filter_layout.addWidget(QLabel("Kelas:"))
        filter_layout.addWidget(self.filter_kelas)
        
        self.filter_matkul = QComboBox()
        self.filter_matkul.addItem("Semua Mata Kuliah")
        self.filter_matkul.addItems([
            "Pemrograman Berorientasi Objek",
            "Pemrograman Web", 
            "Sistem Basis Data",
            "Machine Learning",
            "Jaringan Komputer"
        ])
        filter_layout.addWidget(QLabel("Mata Kuliah:"))
        filter_layout.addWidget(self.filter_matkul)
        
        filter_group.setLayout(filter_layout)
        layout.addWidget(filter_group)
        
        # Tombol generate
        btn_generate = QPushButton("🔍 Generate Rekap")
        btn_generate.clicked.connect(self.generate_rekap)
        btn_generate.setStyleSheet("background-color: #2980b9; color: white; padding: 12px; font-weight: bold;")
        layout.addWidget(btn_generate)
        
        # Tabel rekap
        self.table_rekap = QTableWidget()
        self.table_rekap.setColumnCount(9)
        self.table_rekap.setHorizontalHeaderLabels([
            "NIM", "Nama", "Kelas", "Hadir", "Izin", "Sakit", "Alpha", "Total", "Persentase"
        ])
        
        # Atur lebar kolom
        header = self.table_rekap.horizontalHeader()
        for i in range(9):
            if i in [0, 2]:  # NIM dan Kelas
                header.setSectionResizeMode(i, QHeaderView.ResizeMode.ResizeToContents)
            elif i == 1:  # Nama
                header.setSectionResizeMode(i, QHeaderView.ResizeMode.Stretch)
            else:  # Kolom lainnya
                header.setSectionResizeMode(i, QHeaderView.ResizeMode.ResizeToContents)
        
        layout.addWidget(self.table_rekap)
        
        # Tombol export
        btn_export = QPushButton("📤 Export ke Excel")
        btn_export.clicked.connect(self.export_excel)
        btn_export.setStyleSheet("background-color: #8e44ad; color: white; padding: 12px;")
        layout.addWidget(btn_export)
        
        tab.setLayout(layout)
        
        # Set default untuk mingguan
        self.update_period_fields("Mingguan")
        
        return tab
    
    def create_kelola_tab(self):
        """Membuat tab kelola data"""
        tab = QWidget()
        layout = QVBoxLayout()
        
        # Form tambah mahasiswa
        form_group = QGroupBox("Tambah Mahasiswa Baru")
        form_layout = QFormLayout()
        
        self.mhs_nim = QLineEdit()
        self.mhs_nama = QLineEdit()
        self.mhs_kelas = QComboBox()
        self.mhs_kelas.addItems(["TI-2021-A", "TI-2021-B", "SI-2021-A", "SI-2021-B", "TI-2022-A", "TI-2022-B"])
        
        form_layout.addRow("NIM:", self.mhs_nim)
        form_layout.addRow("Nama:", self.mhs_nama)
        form_layout.addRow("Kelas:", self.mhs_kelas)
        
        btn_tambah = QPushButton("➕ Tambah Mahasiswa")
        btn_tambah.clicked.connect(self.tambah_mahasiswa)
        btn_tambah.setStyleSheet("background-color: #16a085; color: white; padding: 10px;")
        form_layout.addRow(btn_tambah)
        
        form_group.setLayout(form_layout)
        layout.addWidget(form_group)
        
        # Tabel mahasiswa
        layout.addWidget(QLabel("📋 Daftar Mahasiswa:"))
        self.table_mahasiswa = QTableWidget()
        self.table_mahasiswa.setColumnCount(3)
        self.table_mahasiswa.setHorizontalHeaderLabels(["NIM", "Nama", "Kelas"])
        
        # Atur lebar kolom
        header = self.table_mahasiswa.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)  # NIM
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)  # Nama
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)  # Kelas
        
        layout.addWidget(self.table_mahasiswa)
        
        tab.setLayout(layout)
        
        # Load data mahasiswa
        self.load_data_mahasiswa()
        
        return tab
    
    # ===== FUNGSI UTAMA =====
    
    def update_dashboard(self):
        """Update data dashboard"""
        try:
            # Total mahasiswa
            total_mhs = self.db.get_total_mahasiswa()
            self.label_total.setText(str(total_mhs))
            
            # Hadir hari ini
            stat_hari_ini = self.db.get_statistik_hari_ini()
            self.label_hadir.setText(f"{stat_hari_ini['hadir']}/{stat_hari_ini['total']}")
            
            # Persentase
            if stat_hari_ini['total'] > 0:
                persentase = (stat_hari_ini['hadir'] / stat_hari_ini['total'] * 100)
                self.label_persentase.setText(f"{persentase:.1f}%")
            else:
                self.label_persentase.setText("0%")
            
            # Update timestamp
            now = datetime.now().strftime("%H:%M:%S")
            self.label_update.setText(f"Terakhir update: {now}")
            
            self.statusBar().showMessage("Dashboard diperbarui")
            
        except Exception as e:
            print(f"Error update dashboard: {e}")
    
    def auto_fill_nama(self):
        """Auto-fill nama berdasarkan NIM"""
        nim = self.input_nim.text()
        if nim:
            mahasiswa = self.db.get_mahasiswa_by_nim(nim)
            if mahasiswa:
                self.input_nama.setText(mahasiswa[1])  # Index 1 adalah nama
                self.input_kelas.setCurrentText(mahasiswa[2])  # Index 2 adalah kelas
            else:
                self.input_nama.setText("")
    
    def load_absen_hari_ini(self):
        """Load absensi hari ini ke tabel"""
        try:
            absen_data = self.db.get_absen_hari_ini()
            
            self.table_absen.setRowCount(len(absen_data))
            
            for row, data in enumerate(absen_data):
                for col, value in enumerate(data[:6]):  # Ambil 6 kolom pertama
                    item = QTableWidgetItem(str(value))
                    
                    # Warna berdasarkan status
                    if col == 4:  # Kolom status
                        if value == "Hadir":
                            item.setBackground(QColor("#2ecc71"))
                        elif value == "Izin":
                            item.setBackground(QColor("#f1c40f"))
                        elif value == "Sakit":
                            item.setBackground(QColor("#3498db"))
                        elif value == "Alpha":
                            item.setBackground(QColor("#e74c3c"))
                        
                        item.setForeground(QColor("white"))
                    
                    self.table_absen.setItem(row, col, item)
                
                # Tambah kolom tanggal
                today = datetime.now().strftime("%Y-%m-%d")
                item_tanggal = QTableWidgetItem(today)
                self.table_absen.setItem(row, 5, item_tanggal)
                    
        except Exception as e:
            print(f"Error load absen: {e}")
    
    def simpan_absen(self):
        """Menyimpan data absensi"""
        try:
            nim = self.input_nim.text()
            nama = self.input_nama.text()
            kelas = self.input_kelas.currentText()
            matkul = self.input_matkul.currentText()
            semester = int(self.input_semester.currentText())
            status = self.input_status.currentText()
            tanggal = self.input_tanggal.date().toString("yyyy-MM-dd")
            waktu = datetime.now().strftime("%H:%M:%S")
            
            if not nim or not nama:
                QMessageBox.warning(self, "Peringatan", "NIM harus diisi!")
                return
            
            # Simpan ke database
            success = self.db.tambah_absen(nim, nama, kelas, matkul, semester, status, tanggal, waktu)
            
            if success:
                QMessageBox.information(self, "Sukses", "Absensi berhasil disimpan!")
                
                # Refresh data
                self.clear_form()
                self.load_absen_hari_ini()
                self.update_dashboard()
            else:
                QMessageBox.critical(self, "Error", "Gagal menyimpan absensi!")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menyimpan: {str(e)}")
    
    def clear_form(self):
        """Mengosongkan form"""
        self.input_nim.clear()
        self.input_nama.clear()
        self.input_status.setCurrentIndex(0)
        self.input_tanggal.setDate(QDate.currentDate())
    
    def update_period_fields(self, period):
        """Update field input berdasarkan periode yang dipilih"""
        self.input_periode.show()
        self.input_semester_rekap.hide()
        self.start_date.hide()
        self.end_date.hide()
        
        if period == "Mingguan":
            self.input_periode.setRange(1, 52)
            self.input_periode.setValue(datetime.now().isocalendar()[1])
            self.input_periode.setSuffix(" (Minggu)")
        elif period == "Bulanan":
            self.input_periode.setRange(1, 12)
            self.input_periode.setValue(datetime.now().month)
            self.input_periode.setSuffix(" (Bulan)")
        elif period == "Semester":
            self.input_periode.hide()
            self.input_semester_rekap.show()
        elif period == "Custom":
            self.input_periode.hide()
            self.start_date.show()
            self.end_date.show()
    
    def generate_rekap(self):
        """Generate rekap berdasarkan periode"""
        try:
            jenis = self.rekap_type.currentText()
            tahun = self.input_tahun.value()
            kelas = None if self.filter_kelas.currentText() == "Semua Kelas" else self.filter_kelas.currentText()
            
            if jenis == "Mingguan":
                minggu = self.input_periode.value()
                # Hitung tanggal awal dan akhir minggu
                date_str = f"{tahun}-W{minggu:02d}-1"
                start_date = datetime.strptime(date_str, "%Y-W%W-%w")
                end_date = start_date + timedelta(days=6)
                
                df = self.db.get_rekap_periode(
                    start_date.strftime("%Y-%m-%d"),
                    end_date.strftime("%Y-%m-%d"),
                    kelas
                )
                
                title = f"Rekap Mingguan {tahun} Minggu {minggu}"
                
            elif jenis == "Bulanan":
                bulan = self.input_periode.value()
                start_date = datetime(tahun, bulan, 1)
                if bulan == 12:
                    end_date = datetime(tahun + 1, 1, 1) - timedelta(days=1)
                else:
                    end_date = datetime(tahun, bulan + 1, 1) - timedelta(days=1)
                
                df = self.db.get_rekap_periode(
                    start_date.strftime("%Y-%m-%d"),
                    end_date.strftime("%Y-%m-%d"),
                    kelas
                )
                
                month_name = start_date.strftime("%B")
                title = f"Rekap Bulanan {month_name} {tahun}"
                
            elif jenis == "Semester":
                semester = 1 if "1" in self.input_semester_rekap.currentText() else 2
                if semester == 1:
                    start_date = datetime(tahun, 1, 1)
                    end_date = datetime(tahun, 6, 30)
                else:
                    start_date = datetime(tahun, 7, 1)
                    end_date = datetime(tahun, 12, 31)
                
                df = self.db.get_rekap_periode(
                    start_date.strftime("%Y-%m-%d"),
                    end_date.strftime("%Y-%m-%d"),
                    kelas
                )
                
                title = f"Rekap Semester {semester} Tahun {tahun}"
                
            elif jenis == "Custom":
                start_date = self.start_date.date().toString("yyyy-MM-dd")
                end_date = self.end_date.date().toString("yyyy-MM-dd")
                
                df = self.db.get_rekap_periode(
                    start_date,
                    end_date,
                    kelas
                )
                
                title = f"Rekap Periode {start_date} sampai {end_date}"
            
            # Tampilkan di tabel
            self.display_dataframe(df, title)
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal generate: {str(e)}")
            print(f"Error detail: {e}")
    
    def display_dataframe(self, df, title):
        """Menampilkan dataframe di tabel"""
        if df.empty:
            self.table_rekap.setRowCount(0)
            QMessageBox.information(self, "Info", "Tidak ada data untuk periode yang dipilih")
            return
        
        self.table_rekap.setRowCount(len(df))
        
        for i, row in df.iterrows():
            for j, (col_name, value) in enumerate(row.items()):
                item = QTableWidgetItem(str(value))
                
                # Format persentase
                if col_name == 'persentase':
                    item.setText(f"{value:.1f}%")
                    
                    # Warna berdasarkan persentase
                    try:
                        percent = float(value)
                        if percent >= 80:
                            item.setBackground(QColor("#2ecc71"))
                        elif percent >= 60:
                            item.setBackground(QColor("#f1c40f"))
                        else:
                            item.setBackground(QColor("#e74c3c"))
                        item.setForeground(QColor("white"))
                    except:
                        pass
                
                self.table_rekap.setItem(i, j, item)
        
        # Set judul window
        self.setWindowTitle(f"Aplikasi Rekap Absensi - {title}")
        
        QMessageBox.information(self, "Sukses", f"Rekap berhasil digenerate!\n{title}")
    
    def export_excel(self):
        """Export data ke Excel"""
        try:
            # Cek jika ada data di tabel
            if self.table_rekap.rowCount() == 0:
                QMessageBox.warning(self, "Peringatan", "Tidak ada data untuk di-export. Generate rekap terlebih dahulu.")
                return
            
            # Buat dataframe dari tabel
            data = []
            for row in range(self.table_rekap.rowCount()):
                row_data = []
                for col in range(self.table_rekap.columnCount()):
                    item = self.table_rekap.item(row, col)
                    row_data.append(item.text() if item else "")
                data.append(row_data)
            
            # Konversi ke DataFrame
            df = pd.DataFrame(data, columns=[
                "NIM", "Nama", "Kelas", "Hadir", "Izin", "Sakit", "Alpha", "Total", "Persentase"
            ])
            
            # Simpan ke Excel
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"exports/rekap_{timestamp}.xlsx"
            
            # Pastikan folder exports ada
            os.makedirs("exports", exist_ok=True)
            
            df.to_excel(filename, index=False)
            
            QMessageBox.information(self, "Sukses", f"Data berhasil disimpan ke:\n{filename}")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal export: {str(e)}")
    
    def load_data_mahasiswa(self):
        """Load data mahasiswa ke tabel"""
        try:
            mahasiswa = self.db.get_all_mahasiswa()
            
            self.table_mahasiswa.setRowCount(len(mahasiswa))
            
            for row, data in enumerate(mahasiswa):
                for col, value in enumerate(data):
                    item = QTableWidgetItem(str(value))
                    self.table_mahasiswa.setItem(row, col, item)
                    
        except Exception as e:
            print(f"Error load mahasiswa: {e}")
    
    def tambah_mahasiswa(self):
        """Menambah mahasiswa baru"""
        try:
            nim = self.mhs_nim.text()
            nama = self.mhs_nama.text()
            kelas = self.mhs_kelas.currentText()
            
            if not nim or not nama:
                QMessageBox.warning(self, "Peringatan", "NIM dan Nama harus diisi!")
                return
            
            success = self.db.tambah_mahasiswa(nim, nama, kelas)
            
            if success:
                QMessageBox.information(self, "Sukses", "Mahasiswa berhasil ditambahkan!")
                
                # Refresh
                self.mhs_nim.clear()
                self.mhs_nama.clear()
                self.load_data_mahasiswa()
                self.update_dashboard()
            else:
                QMessageBox.critical(self, "Error", "Gagal menambah mahasiswa!")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menambah: {str(e)}")

def main():
    """Fungsi utama untuk menjalankan aplikasi"""
    app = QApplication(sys.argv)
    
    # Set style untuk Mac
    app.setStyle("Fusion")
    
    # Style sheet untuk aplikasi
    app.setStyleSheet("""
        QMainWindow {
            background-color: #f5f5f5;
        }
        QLabel {
            color: #333333;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        }
        QPushButton {
            padding: 8px 16px;
            border-radius: 6px;
            font-weight: 500;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        }
        QPushButton:hover {
            opacity: 0.9;
        }
        QTableWidget {
            background-color: white;
            alternate-background-color: #f9f9f9;
            selection-background-color: #3498db;
            border: 1px solid #e0e0e0;
            border-radius: 6px;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        }
        QHeaderView::section {
            background-color: #2c3e50;
            color: white;
            padding: 8px;
            font-weight: bold;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        }
        QTabWidget::pane {
            border: 1px solid #cccccc;
            background-color: white;
            border-radius: 6px;
        }
        QTabBar::tab {
            background-color: #ecf0f1;
            padding: 10px 20px;
            margin-right: 2px;
            border-top-left-radius: 6px;
            border-top-right-radius: 6px;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        }
        QTabBar::tab:selected {
            background-color: #3498db;
            color: white;
        }
        QGroupBox {
            font-weight: bold;
            border: 2px solid #bdc3c7;
            border-radius: 10px;
            margin-top: 10px;
            padding-top: 10px;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        }
        QGroupBox::title {
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 5px 0 5px;
        }
        QLineEdit, QComboBox, QDateEdit, QSpinBox {
            padding: 6px;
            border: 1px solid #cccccc;
            border-radius: 4px;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        }
    """)
    
    window = AplikasiAbsensi()
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
    if sys.platform == "darwin":
        menubar = self.menuBar()
        app_menu = menubar.addMenu("Aplikasi")
    
    about_action = QAction("Tentang", self)
    about_action.triggered.connect(self.show_about)
    app_menu.addAction(about_action)
    
    app_menu.addSeparator()
    
    quit_action = QAction("Keluar", self)
    quit_action.setShortcut("Cmd+Q")
    quit_action.triggered.connect(self.close)
    app_menu.addAction(quit_action)