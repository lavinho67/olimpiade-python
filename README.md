# 🏆 Aplikasi Olimpiade Online (Python + PyQt6)

Aplikasi desktop untuk ujian olimpiade online dengan 40 soal pilihan ganda, timer countdown, dan penilaian otomatis dengan konversi ke medali.

## ✨ Fitur-Fitur

### 🔐 Autentikasi
- ✅ Login & Register pengguna
- ✅ Admin panel terpisah
- ✅ Profil pengguna

### 🏠 Halaman Utama
- ✅ Beranda: Daftar olimpiade tersedia
- ✅ Pendaftaran olimpiade
- ✅ Status sudah/belum daftar

### 📅 Jadwal
- ✅ Jadwal olimpiade yang akan diikuti
- ✅ Countdown timer menuju ujian
- ✅ Tombol mulai ujian (aktif saat waktunya tiba)

### 📝 Ujian Online
- ✅ 40 soal pilihan ganda
- ⏱️ Timer countdown 2 jam
- 🎯 Palet soal untuk navigasi cepat
- 💾 Auto-save jawaban
- 📊 Penilaian otomatis setelah selesai

### 📢 Pengumuman & Riwayat
- ✅ Statistik medali (Emas/Perak/Perunggu/Peserta)
- ✅ Daftar hasil ujian
- ✅ Filter riwayat berdasarkan tahun

### 👑 Admin Panel
- ✅ Manajemen olimpiade (CRUD)
- ✅ Manajemen soal (tambah, hapus)
- ✅ Import soal dari Excel (40 soal sekali klik)
- ✅ Lihat statistik

## 🛠️ Teknologi yang Digunakan

- **Python 3.9+**
- **PyQt6** - GUI Framework
- **SQLite3** - Database lokal
- **Pandas** - Untuk import Excel
- **Qt Designer** - Desain UI

## 📦 Cara Installasi

### Prasyarat
```bash
# Pastikan Python sudah terinstall
python --version

# Install PyQt6
pip install PyQt6
pip install pyqt6-tools

# Install pandas untuk import Excel
pip install pandas openpyxl