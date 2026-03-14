import sqlite3
import hashlib
from datetime import datetime

class Database:
    def __init__(self, db_name="olimpiade.db"):
        self.db_name = db_name
        self.connection = None
        self.cursor = None
        self.connect()
        self.create_tables()
        self.insert_sample_data()

    def connect(self):
        "Memuat koneksi ke database"
        self.connection = sqlite3.connect(self.db_name)
        self.cursor = self.connection.cursor()
        print(f"Terkoneksi ke database: {self.db_name}")

    def create_tables(self):
        "Membuat tabel-tabel yang diperlukan"
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS pengguna (
                id_pengguna INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT NOT NULL,
                password_hash TEXT NOT NULL,
                nama_lengkap TEXT NOT NULL,
                nama_sekolah TEXT NOT NULL,
                tanggal_buat TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS olimpiade (
                id_olimpiade INTEGER PRIMARY KEY AUTOINCREMENT,
                judul TEXT NOT NULL,
                deskripsi TEXT,
                kategori TEXT NOT NULL,
                tanggal_mulai TIMESTAMP NOT NULL,
                durasi INTEGER DEFAULT 120,
                kuota INTEGER DEFAULT 0,
                poster TEXT DEFAULT 'default.jpg',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            ''')
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS pendaftaran (
                id_pendaftaran INTEGER PRIMARY KEY AUTOINCREMENT,
                id_olimpiade INTEGER NOT NULL,
                id_pengguna INTEGER NOT NULL,
                status TEXT DEFAULT 'terdaftar',
                tanggal_daftar TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (id_pengguna) REFERENCES pengguna(id_pengguna) ON DELETE CASCADE,
                FOREIGN KEY (id_olimpiade) REFERENCES olimpiade(id_olimpiade) ON DELETE CASCADE
            )
        ''')

        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS soal (
                id_soal INTEGER PRIMARY KEY AUTOINCREMENT,
                id_olimpiade INTEGER NOT NULL,
                nomor_soal INTEGER NOT NULL,
                pertanyaan TEXT NOT NULL,
                opsi_a TEXT NOT NULL,
                opsi_b TEXT NOT NULL,
                opsi_c TEXT NOT NULL,
                opsi_d TEXT NOT NULL,
                jawaban_benar TEXT NOT NULL,
                FOREIGN KEY (id_olimpiade) REFERENCES olimpiade(id_olimpiade) ON DELETE CASCADE
            )
        ''')

        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS jawaban (
                id_jawaban INTEGER PRIMARY KEY AUTOINCREMENT,
                id_pendaftaran INTEGER NOT NULL,
                id_soal INTEGER NOT NULL,
                jawaban TEXT NOT NULL,
                is_benar INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (id_pendaftaran) REFERENCES pendaftaran(id_pendaftaran) ON DELETE CASCADE,
                FOREIGN KEY (id_soal) REFERENCES soal(id_soal) ON DELETE CASCADE
            )
        ''')

        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS hasil (
                id_hasil INTEGER PRIMARY KEY AUTOINCREMENT,
                id_pendaftaran INTEGER NOT NULL,
                id_pengguna INTEGER NOT NULL,
                id_olimpiade INTEGER NOT NULL,
                skor INTEGER,
                medali TEXT,
                tgl_publikasi TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (id_pendaftaran) REFERENCES pendaftaran(id_pendaftaran) ON DELETE CASCADE,
                FOREIGN KEY (id_pengguna) REFERENCES pengguna(id_pengguna) ON DELETE CASCADE,
                FOREIGN KEY (id_olimpiade) REFERENCES olimpiade(id_olimpiade) ON DELETE CASCADE
            )
        ''')

        self.connection.commit()
        print("Tabel berhasil dibuat")

    def insert_sample_data(self):
        """Memasukkan data contoh jika tabel kosong"""

        # Cek apakah sudah ada data admin
        self.cursor.execute("SELECT COUNT(*) FROM pengguna WHERE email='admin@olimpiade.com'")
        count = self.cursor.fetchone()[0]
        if count == 0:
            password_hash = hashlib.sha256('admin123'.encode()).hexdigest()
            self.cursor.execute('''
                INSERT INTO pengguna (email, password_hash, nama_lengkap, nama_sekolah)
                VALUES (?, ?, ?, ?)
            ''', ('admin@olimpiade.com', password_hash, 'Admin', 'Sistem'))

        # Cek apakah sudah ada data olimpiade
        self.cursor.execute("SELECT COUNT(*) FROM olimpiade")
        olim_count = self.cursor.fetchone()[0]
        if olim_count == 0:
            olimpiade_data = [
                ('Olimpiade Sains Nasional', 'Olimpiade tingkat menengah', 'Sains', '2026-06-06 09:30:00', 120, 100),
                ('Olimpiade Matematika', 'Olimpiade Matematika SMA', 'MTK', '2026-05-06 09:30:00', 120, 80)
            ]

            for o in olimpiade_data:
                self.cursor.execute('''
                    INSERT INTO olimpiade (judul, deskripsi, kategori, tanggal_mulai, durasi, kuota)
                    VALUES (?, ?, ?, ?, ?, ?)
                ''', o)

        self.connection.commit()
        print("Data contoh berhasil ditambahkan")

    def insert_sample_results(self):
        self.cursor.execute("SELECT COUNT (*) FROM hasil")
        if self.cursor.fetchone()[0] == 0:
            sample_data = [
                (1, 1, 1, 95, 'Emas'),
                (2, 1, 2, 88, 'Perak'),
                (3, 2, 1, 73, 'Perunggu')
            ]
        
            for data in sample_data:
                self.cursor.execute('''
                INSERT INTO hasil (id_pendaftaran, id_pengguna, id_olimpiade, skor, medali)
                VALUES (?, ?, ?, ?, ?)
            ''', data)

        self.connection.commit()
        print("Data contoh berhasil ditambahkan")

    def close(self):
        """Menutup koneksi database"""
        if self.connection:
            self.connection.close()
            print("Koneksi database ditutup")