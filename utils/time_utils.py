from datetime import datetime, timedelta

def hitung_sisa_waktu(tanggal_mulai, durasi_menit=0):
    """
    Menghitung sisa waktu dengan detail detik.
    - Belum mulai: Countdown menuju mulai (Hari/Jam/Menit/Detik)
    - Sedang berlangsung: Countdown menuju selesai (Selesai dalam HH:mm:ss)
    - Sudah lewat: Selesai
    """
    sekarang = datetime.now()
    
    # Coba beberapa format tanggal untuk lebih fleksibel
    formats = ['%Y-%m-%d %H:%M:%S', '%Y-%m-%d %H:%M']
    mulai = None
    
    for fmt in formats:
        try:
            mulai = datetime.strptime(str(tanggal_mulai), fmt)
            break
        except ValueError:
            continue
            
    if not mulai:
        return "Format waktu salah"
    
    # Hitung waktu akhir
    akhir = mulai + timedelta(minutes=float(durasi_menit))
    
    # 1. Kasus: Sudah Selesai
    if sekarang > akhir:
        return "Selesai"
    
    # 2. Kasus: Sedang Berlangsung (Countdown ke waktu akhir)
    if sekarang >= mulai:
        selisih_akhir = akhir - sekarang
        jam = selisih_akhir.seconds // 3600
        menit = (selisih_akhir.seconds % 3600) // 60
        detik = selisih_akhir.seconds % 60
        return f"Sedang berlangsung (Berakhir dalam {jam:02d}:{menit:02d}:{detik:02d})"
    
    # 3. Kasus: Belum Mulai (Countdown ke waktu mulai)
    selisih_mulai = mulai - sekarang
    hari = selisih_mulai.days
    jam = selisih_mulai.seconds // 3600
    menit = (selisih_mulai.seconds % 3600) // 60
    detik = selisih_mulai.seconds % 60
    
    if hari > 0:
        return f"Mulai dalam {hari} hari {jam} jam"
    elif jam > 0:
        return f"Mulai dalam {jam}:{menit:02d}:{detik:02d}"
    else:
        return f"Mulai dalam {menit}:{detik:02d}"