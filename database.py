import sqlite3
import pandas as pd
from datetime import datetime
import os

class DatabaseManager:
    """Manajer database untuk aplikasi absensi (Mac)"""
    
    def __init__(self):
        self.db_path = "data/absensi.db"
        self.init_database()
    
    def init_database(self):
        """Membuat database dan tabel jika belum ada"""
        # Pastikan folder data ada
        os.makedirs("data", exist_ok=True)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Tabel mahasiswa
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS mahasiswa (
                nim TEXT PRIMARY KEY,
                nama TEXT NOT NULL,
                kelas TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Tabel absensi
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS absensi (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nim TEXT NOT NULL,
                nama TEXT NOT NULL,
                kelas TEXT NOT NULL,
                mata_kuliah TEXT,
                semester INTEGER,
                status TEXT,
                tanggal DATE,
                waktu TIME,
                FOREIGN KEY (nim) REFERENCES mahasiswa (nim)
            )
        ''')
        
        # Tabel mata_kuliah
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS mata_kuliah (
                kode TEXT PRIMARY KEY,
                nama TEXT NOT NULL,
                sks INTEGER DEFAULT 3
            )
        ''')
        
        # Cek apakah tabel kosong
        cursor.execute("SELECT COUNT(*) FROM mahasiswa")
        if cursor.fetchone()[0] == 0:
            # Data contoh mahasiswa
            sample_data = [
                ('123456', 'Budi Santoso', 'TI-2021-A'),
                ('123457', 'Siti Rahayu', 'TI-2021-A'),
                ('123458', 'Agus Wijaya', 'SI-2021-B'),
                ('123459', 'Dewi Lestari', 'SI-2021-B'),
                ('123460', 'Joko Susilo', 'TI-2022-A'),
            ]
            cursor.executemany(
                "INSERT INTO mahasiswa (nim, nama, kelas) VALUES (?, ?, ?)",
                sample_data
            )
            
            # Data contoh mata kuliah
            sample_matkul = [
                ('PBO01', 'Pemrograman Berorientasi Objek', 3),
                ('WEB01', 'Pemrograman Web', 3),
                ('DBS01', 'Sistem Basis Data', 3),
                ('ML01', 'Machine Learning', 3),
                ('JAR01', 'Jaringan Komputer', 2),
            ]
            cursor.executemany(
                "INSERT INTO mata_kuliah (kode, nama, sks) VALUES (?, ?, ?)",
                sample_matkul
            )
            
            # Data contoh absensi
            today = datetime.now().strftime("%Y-%m-%d")
            sample_absen = [
                ('123456', 'Budi Santoso', 'TI-2021-A', 'Pemrograman Berorientasi Objek', 3, 'Hadir', today, '08:00:00'),
                ('123457', 'Siti Rahayu', 'TI-2021-A', 'Pemrograman Berorientasi Objek', 3, 'Hadir', today, '08:01:00'),
                ('123458', 'Agus Wijaya', 'SI-2021-B', 'Sistem Basis Data', 3, 'Izin', today, '08:05:00'),
                ('123459', 'Dewi Lestari', 'SI-2021-B', 'Sistem Basis Data', 3, 'Sakit', today, '08:10:00'),
            ]
            cursor.executemany(
                """INSERT INTO absensi 
                   (nim, nama, kelas, mata_kuliah, semester, status, tanggal, waktu)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                sample_absen
            )
        
        conn.commit()
        conn.close()
        print("✅ Database siap digunakan")
    
    def tambah_mahasiswa(self, nim, nama, kelas):
        """Menambah data mahasiswa"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT OR REPLACE INTO mahasiswa (nim, nama, kelas) VALUES (?, ?, ?)",
                (nim, nama, kelas)
            )
            conn.commit()
            return True
        except Exception as e:
            print(f"Error tambah mahasiswa: {e}")
            return False
        finally:
            conn.close()
    
    def get_mahasiswa_by_nim(self, nim):
        """Mengambil data mahasiswa berdasarkan NIM"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM mahasiswa WHERE nim = ?", (nim,))
        result = cursor.fetchone()
        conn.close()
        return result
    
    def get_all_mahasiswa(self):
        """Mengambil semua data mahasiswa"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT nim, nama, kelas FROM mahasiswa ORDER BY nim")
        result = cursor.fetchall()
        conn.close()
        return result
    
    def tambah_absen(self, nim, nama, kelas, mata_kuliah, semester, status, tanggal, waktu):
        """Menambah data absensi"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        try:
            cursor.execute('''
                INSERT INTO absensi 
                (nim, nama, kelas, mata_kuliah, semester, status, tanggal, waktu)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (nim, nama, kelas, mata_kuliah, semester, status, tanggal, waktu))
            conn.commit()
            return True
        except Exception as e:
            print(f"Error tambah absen: {e}")
            return False
        finally:
            conn.close()
    
    def get_absen_hari_ini(self):
        """Mengambil absensi hari ini"""
        today = datetime.now().strftime("%Y-%m-%d")
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT nim, nama, kelas, mata_kuliah, status, waktu
            FROM absensi 
            WHERE tanggal = ?
            ORDER BY waktu DESC
        ''', (today,))
        result = cursor.fetchall()
        conn.close()
        return result
    
    def get_rekap_periode(self, start_date, end_date, kelas=None):
        """Mengambil rekap untuk periode tertentu"""
        conn = sqlite3.connect(self.db_path)
        
        query = '''
            SELECT 
                nim,
                nama,
                kelas,
                COUNT(CASE WHEN status = 'Hadir' THEN 1 END) as hadir,
                COUNT(CASE WHEN status = 'Izin' THEN 1 END) as izin,
                COUNT(CASE WHEN status = 'Sakit' THEN 1 END) as sakit,
                COUNT(CASE WHEN status = 'Alpha' THEN 1 END) as alpha,
                COUNT(*) as total
            FROM absensi
            WHERE tanggal BETWEEN ? AND ?
        '''
        
        params = [start_date, end_date]
        
        if kelas:
            query += " AND kelas = ?"
            params.append(kelas)
        
        query += " GROUP BY nim, nama, kelas ORDER BY kelas, nim"
        
        df = pd.read_sql_query(query, conn, params=params)
        conn.close()
        
        if not df.empty and 'total' in df.columns and df['total'].sum() > 0:
            df['persentase'] = (df['hadir'] / df['total'] * 100).round(2)
        else:
            df['persentase'] = 0.0
        
        return df
    
    def get_total_mahasiswa(self):
        """Mendapatkan total mahasiswa"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM mahasiswa")
        result = cursor.fetchone()[0]
        conn.close()
        return result
    
    def get_statistik_hari_ini(self):
        """Mendapatkan statistik hari ini"""
        today = datetime.now().strftime("%Y-%m-%d")
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT 
                COUNT(*) as total,
                COUNT(CASE WHEN status = 'Hadir' THEN 1 END) as hadir
            FROM absensi 
            WHERE tanggal = ?
        ''', (today,))
        
        result = cursor.fetchone()
        conn.close()
        
        if result:
            total, hadir = result
            return {'total': total, 'hadir': hadir}
        return {'total': 0, 'hadir': 0}