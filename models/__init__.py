import hashlib
import sqlite3
from database import Database

class UserModel:
    def __init__(self):
        self.db = Database()

    def register(self, email, password, nama_lengkap, nama_sekolah):
        """Mendaftarkan user baru"""
        password_hash = hashlib.sha256(password.encode()).hexdigest()
    
        try:
            self.db.cursor.execute('''
            INSERT INTO pengguna (email, password_hash, nama_lengkap, nama_sekolah)
            VALUES (?, ?, ?, ?)
            ''', (email, password_hash, nama_lengkap, nama_sekolah))
            self.db.connection.commit()
            return True, "Registrasi berhasil!"
        except sqlite3.IntegrityError:
            return False, "Email sudah terdaftar!"

    def login(self, email, password):
        """Login user"""
        password_hash = hashlib.sha256(password.encode()).hexdigest()

        self.db.cursor.execute('''
        SELECT * FROM pengguna WHERE email = ? AND password_hash = ?
        ''', (email, password_hash))

        user = self.db.cursor.fetchone()
        if user: 
            return True, user
        else:
            return False, "Email atau password salah!"

    def get_user_by_id(self, user_id):
        """Ambil data user berdasarkan ID"""
        self.db.cursor.execute('SELECT * FROM pengguna WHERE id_pengguna = ?', (user_id,))
        return self.db.cursor.fetchone()

class OlimpiadeModel:
    def __init__(self):
        self.db = Database()

    def get_all_olimpiade(self, id_pengguna=None):
        """ambil semua olimpiade yang akan datang dan belum selesai dikerjakan user"""
        if id_pengguna:
            self.db.cursor.execute('''
            SELECT * FROM olimpiade
            WHERE datetime(tanggal_mulai, '+' || durasi || ' minutes') > datetime('now', 'localtime')
            AND id_olimpiade NOT IN (
                SELECT id_olimpiade FROM hasil WHERE id_pengguna = ?
            )
            ORDER BY tanggal_mulai ASC
            ''', (id_pengguna,))
        else:
            self.db.cursor.execute('''
            SELECT * FROM olimpiade
            WHERE datetime(tanggal_mulai, '+' || durasi || ' minutes') > datetime('now', 'localtime')
            ORDER BY tanggal_mulai ASC
            ''')
        return self.db.cursor.fetchall()

    def get_olimpiade_by_id(self, id_olimpiade):
        """ambil detail olimpiade"""
        self.db.cursor.execute('SELECT * FROM olimpiade WHERE id_olimpiade = ?', (id_olimpiade,))
        return self.db.cursor.fetchone()

    def get_total_soal(self, id_olimpiade):
        """hitung jumlah soal"""
        self.db.cursor.execute('SELECT COUNT(*) FROM soal WHERE id_olimpiade = ?', (id_olimpiade,))
        return self.db.cursor.fetchone()[0]

class PendaftaranModel:
    def __init__(self):
        self.db = Database()

    def daftar(self, id_pengguna, id_olimpiade):
        """Daftarkan user ke olimpiade"""
        self.db.cursor.execute('''
        SELECT * FROM pendaftaran WHERE id_pengguna = ? AND id_olimpiade = ?
        ''', (id_pengguna, id_olimpiade))

        if self.db.cursor.fetchone():
            return False, "Anda sudah terdaftar di olimpiade ini!"

        self.db.cursor.execute('''
        INSERT INTO pendaftaran (id_pengguna, id_olimpiade)
        VALUES (?, ?)
        ''', (id_pengguna, id_olimpiade))
        self.db.connection.commit()
        return True, "Pendaftaran berhasil!"

    def cek_terdaftar(self, id_pengguna, id_olimpiade):
        """Cek apakah user sudah terdaftar di olimpiade tertentu"""
        self.db.cursor.execute('''
        SELECT * FROM pendaftaran WHERE id_pengguna = ? AND id_olimpiade = ?
        ''', (id_pengguna, id_olimpiade))
        return self.db.cursor.fetchone() is not None

    def get_pendaftaran_by_id(self, id_pendaftaran):
        """Ambil detail pendaftaran berdasarkan ID"""
        self.db.cursor.execute('SELECT * FROM pendaftaran WHERE id_pendaftaran = ?', (id_pendaftaran,))
        return self.db.cursor.fetchone()

    def get_jadwal_user(self, id_pengguna):
        """Ambil jadwal olimpiade user"""
        self.db.cursor.execute('''
        SELECT p.*, o.judul, o.kategori, o.tanggal_mulai, o.durasi
        FROM pendaftaran p
        JOIN olimpiade o ON o.id_olimpiade = p.id_olimpiade
        WHERE p.id_pengguna = ? AND p.status = 'terdaftar'
        AND datetime('now', 'localtime') < datetime(o.tanggal_mulai, '+' || o.durasi || ' minutes')
        AND o.id_olimpiade NOT IN (
            SELECT id_olimpiade FROM hasil WHERE id_pengguna = ?
        )
        ORDER BY o.tanggal_mulai ASC
        ''', (id_pengguna, id_pengguna))
        return self.db.cursor.fetchall()

class SoalModel:
    def __init__(self):
        self.db = Database()

    def get_soal_by_olimpiade(self, id_olimpiade):
        """Ambil semua soal untuk olimpiade tertentu"""
        self.db.cursor.execute('''
            SELECT id_soal, nomor_soal, pertanyaan, opsi_a, opsi_b, opsi_c, opsi_d, jawaban_benar
            FROM soal
            WHERE id_olimpiade = ?
            ORDER BY nomor_soal ASC
        ''', (id_olimpiade,))
        return self.db.cursor.fetchall()

class JawabanPesertaModel:
    def __init__(self):
        self.db = Database()

    def simpan_jawaban(self, id_pendaftaran, id_soal, jawaban, is_benar):
        """Simpan atau update jawaban user"""
        self.db.cursor.execute('''
        SELECT id_jawaban FROM jawaban WHERE id_pendaftaran = ? AND id_soal = ?
        ''', (id_pendaftaran, id_soal))

        existing = self.db.cursor.fetchone()
        if existing:
            self.db.cursor.execute('''
            UPDATE jawaban SET jawaban = ?, is_benar = ? 
            WHERE id_pendaftaran = ? AND id_soal = ?
            ''', (jawaban, is_benar, id_pendaftaran, id_soal))
        else:
            self.db.cursor.execute('''
            INSERT INTO jawaban (id_pendaftaran, id_soal, jawaban, is_benar)
            VALUES (?, ?, ?, ?)
            ''', (id_pendaftaran, id_soal, jawaban, is_benar))
        
        self.db.connection.commit()

    def get_jawaban_peserta(self, id_pendaftaran):
        """Ambil semua jawaban user untuk satu pendaftaran"""
        self.db.cursor.execute('SELECT * FROM jawaban WHERE id_pendaftaran = ?', (id_pendaftaran,))
        return self.db.cursor.fetchall()

    def get_statistik_jawaban(self, id_pendaftaran):
        """Ambil statistik jawaban (benar/salah)"""
        self.db.cursor.execute('''
            SELECT 
                COUNT(*) as total,
                IFNULL(SUM(CASE WHEN is_benar = 1 THEN 1 ELSE 0 END), 0) as benar,
                IFNULL(SUM(CASE WHEN is_benar = 0 THEN 1 ELSE 0 END), 0) as salah
            FROM jawaban
            WHERE id_pendaftaran = ?
        ''', (id_pendaftaran,))
        return self.db.cursor.fetchone()

class HasilModel:
    def __init__(self):
        self.db = Database()

    def simpan_hasil(self, id_pendaftaran, id_pengguna, id_olimpiade, skor, medali):
        """Simpan hasil ujian"""
        self.db.cursor.execute('''
            INSERT INTO hasil (id_pendaftaran, id_pengguna, id_olimpiade, skor, medali)
            VALUES (?, ?, ?, ?, ?)
        ''', (id_pendaftaran, id_pengguna, id_olimpiade, skor, medali))
        
        # Update status pendaftaran menjadi 'Selesai'
        self.db.cursor.execute('''
            UPDATE pendaftaran SET status = 'Selesai'
            WHERE id_pendaftaran = ?
        ''', (id_pendaftaran,))
        
        self.db.connection.commit()

    def get_hasil_user(self, id_pengguna):
        """Ambil hasil olimpiade user"""
        self.db.cursor.execute('''
        SELECT h.*, o.judul, o.kategori, o.tanggal_mulai
        FROM hasil h
        JOIN olimpiade o ON o.id_olimpiade = h.id_olimpiade
        WHERE h.id_pengguna = ?
        ORDER BY h.tgl_publikasi DESC
        ''', (id_pengguna,))
        return self.db.cursor.fetchall()

    def get_medali_terbaru(self, id_pengguna):
        """3 hasil terbaru untuk ditampilkan di dashboard"""
        self.db.cursor.execute('''
        SELECT h.medali, o.judul
        FROM hasil h
        JOIN olimpiade o ON o.id_olimpiade = h.id_olimpiade
        WHERE h.id_pengguna = ?
        ORDER BY h.tgl_publikasi DESC
        LIMIT 3
        ''', (id_pengguna,))
        return self.db.cursor.fetchall()

    def get_statistik_medali(self, id_pengguna):
        """Hitung jumlah medali"""
        self.db.cursor.execute('''
        SELECT 
            COUNT(CASE WHEN medali = 'Emas' THEN 1 END) as emas,
            COUNT(CASE WHEN medali = 'Perak' THEN 1 END) as perak,
            COUNT(CASE WHEN medali = 'Perunggu' THEN 1 END) as perunggu,
            COUNT(CASE WHEN medali = 'Peserta' THEN 1 END) as peserta,
            COUNT(*) as total
        FROM hasil
        WHERE id_pengguna = ?
        ''', (id_pengguna,))
        return self.db.cursor.fetchone()

class HasilUjianModel(HasilModel):
    """Alias untuk HasilModel agar kompatibel dengan ujian_controller"""
    pass

class RiwayatModel:
    def __init__(self):
        self.db = Database()

    def get_riwayat_user(self, id_pengguna):
        """Ambil riwayat olimpiade user"""
        self.db.cursor.execute('''
            SELECT
                p.id_pendaftaran,
                p.status,
                p.tanggal_daftar,
                o.id_olimpiade,
                o.judul,
                o.kategori,
                o.tanggal_mulai,
                o.durasi,
                h.medali,
                h.skor,
                h.tgl_publikasi as tanggal_selesai
            FROM pendaftaran p
            JOIN olimpiade o ON o.id_olimpiade = p.id_olimpiade
            LEFT JOIN hasil h ON h.id_pendaftaran = p.id_pendaftaran
            WHERE p.id_pengguna = ?
            AND (p.status = 'Selesai' OR datetime('now') >= datetime(o.tanggal_mulai, '+' || o.durasi || ' minutes'))
            ORDER BY o.tanggal_mulai DESC
        ''', (id_pengguna,)) 
        return self.db.cursor.fetchall()
