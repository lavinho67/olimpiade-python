import sqlite3
from database import Database

class AdminModel:
    def __init__(self):
        self.db = Database()

    def get_all_olimpiade(self):
        """ambil semua olimpiade"""
        self.db.cursor.execute('''
            SELECT id_olimpiade, judul, kategori, tanggal_mulai, durasi, kuota
            FROM olimpiade
            ORDER BY tanggal_mulai DESC
        ''')
        return self.db.cursor.fetchall()
    
    def tambah_olimpiade(self, judul, kategori, tanggal_mulai, durasi, kuota):
        """tambah olimpiade baru"""
        self.db.cursor.execute('''
            INSERT INTO olimpiade(judul, kategori, tanggal_mulai, durasi, kuota)
            VALUES (?, ?, ?, ?, ?)
        ''', (judul, kategori, tanggal_mulai, durasi, kuota))
        self.db.connection.commit()
        return self.db.cursor.lastrowid
    
    def hapus_olimpiade(self, id_olimpiade):
        """Hapus olimpiade dan data terkait"""
        try:
            # Pendaftaran dan soal akan terhapus otomatis karena ON DELETE CASCADE
            self.db.cursor.execute('DELETE FROM olimpiade WHERE id_olimpiade = ?', (id_olimpiade,))
            self.db.connection.commit()
            return True
        except Exception as e:
            print(f"Error hapus olimpiade: {e}")
            return False
    
    def get_soal_by_olimpiade(self, id_olimpiade):
        """Ambil semua soal untuk olimpiade tertentu"""
        self.db.cursor.execute('''
            SELECT id_soal, nomor_soal, pertanyaan, opsi_a, opsi_b, opsi_c, opsi_d, jawaban_benar
            FROM soal
            WHERE id_olimpiade = ?
            ORDER BY nomor_soal ASC
        ''', (id_olimpiade,))
        return self.db.cursor.fetchall()

    def tambah_soal(self, id_olimpiade, pertanyaan, opsi_a, opsi_b, opsi_c, opsi_d, jawaban_benar):
        """tambah soal baru"""
        self.db.cursor.execute('SELECT MAX(nomor_soal) FROM soal WHERE id_olimpiade = ?', (id_olimpiade,))
        last_no = self.db.cursor.fetchone()[0]
        nomor_soal = 1 if last_no is None else last_no + 1

        self.db.cursor.execute('''
            INSERT INTO soal (id_olimpiade, nomor_soal, pertanyaan, opsi_a, opsi_b, opsi_c, opsi_d, jawaban_benar)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (id_olimpiade, nomor_soal, pertanyaan, opsi_a, opsi_b, opsi_c, opsi_d, jawaban_benar))

        self.db.connection.commit()
        return nomor_soal
    
    def hapus_soal(self, id_soal):
        """hapus soal"""
        self.db.cursor.execute('DELETE FROM soal WHERE id_soal = ?', (id_soal,))
        self.db.connection.commit()

    def import_soal_dari_excel(self, id_olimpiade, data_soal):
        """Import banyak soal sekaligus dari list"""
        self.db.cursor.execute('SELECT MAX(nomor_soal) FROM soal WHERE id_olimpiade = ?', (id_olimpiade,))
        last_no = self.db.cursor.fetchone()[0]
        start_no = 1 if last_no is None else last_no + 1

        inserted = 0
        for i, soal in enumerate(data_soal):
            try:
                self.db.cursor.execute('''
                    INSERT INTO soal 
                    (id_olimpiade, nomor_soal, pertanyaan, opsi_a, opsi_b, opsi_c, opsi_d, jawaban_benar)
                    VALUES(?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    id_olimpiade,
                    start_no + i,
                    soal['soal'],
                    soal['a'],
                    soal['b'],
                    soal['c'],
                    soal['d'],
                    soal['jawaban']
                ))
                inserted += 1
            except Exception as e:
                print(f"Error insert soal ke-{i+1}: {e}")
                continue

        self.db.connection.commit()
        return inserted
    
    def get_total_soal(self, id_olimpiade):
        """hitung jumlah soal untuk olimpiade tertentu"""
        self.db.cursor.execute('SELECT COUNT(*) FROM soal WHERE id_olimpiade = ?', (id_olimpiade,))
        return self.db.cursor.fetchone()[0]
    
    def get_statistik_olimpiade(self):
        """dapatkan statistik untuk dashboard"""
        self.db.cursor.execute('SELECT COUNT(*) FROM olimpiade')
        total_olimpiade = self.db.cursor.fetchone()[0]

        self.db.cursor.execute('SELECT COUNT(*) FROM pengguna')
        total_pengguna = self.db.cursor.fetchone()[0]

        self.db.cursor.execute('SELECT COUNT(*) FROM pendaftaran')
        total_pendaftaran = self.db.cursor.fetchone()[0]

        self.db.cursor.execute('SELECT COUNT(*) FROM hasil')
        total_hasil = self.db.cursor.fetchone()[0]

        return {
            'olimpiade': total_olimpiade,
            'pengguna': total_pengguna,
            'pendaftaran': total_pendaftaran,
            'hasil': total_hasil
        }