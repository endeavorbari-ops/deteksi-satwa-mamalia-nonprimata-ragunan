# -*- coding: utf-8 -*-
import os
import shutil
import sqlite3
from datetime import datetime


DB_DIR = 'database'
DB_PATH = os.path.join(DB_DIR, 'satwa.db')
BACKUP_DIR = os.path.join(DB_DIR, 'backup')


def backup_database():
    """Mencadangkan satwa.db secara otomatis sebelum modifikasi atau reset."""
    if not os.path.exists(DB_PATH):
        return None

    os.makedirs(BACKUP_DIR, exist_ok=True)
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_path = os.path.join(BACKUP_DIR, f'satwa_backup_{timestamp}.db')
    shutil.copy2(DB_PATH, backup_path)
    print(f"Backup database berhasil disimpan ke: {backup_path}")
    return backup_path


def buat_database(reset=False):
    """
    Membuat kerangka tabel satwa, riwayat_konservasi, dan referensi_satwa.
    - reset=False (default/aman): menambah tabel yang belum ada tanpa menghapus data lama.
    - reset=True: mencadangkan DB lama, lalu membuat ulang seluruh tabel dari kosong.
    """
    os.makedirs(DB_DIR, exist_ok=True)

    # Wajib backup sebelum menyentuh database yang sudah ada
    backup_database()

    conn = None
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        # Aktifkan integritas relasi antar tabel
        cursor.execute("PRAGMA foreign_keys = ON;")

        if reset:
            # Urutan DROP: tabel anak lebih dulu sebelum tabel induk (satwa)
            cursor.execute("DROP TABLE IF EXISTS riwayat_konservasi;")
            cursor.execute("DROP TABLE IF EXISTS referensi_satwa;")
            cursor.execute("DROP TABLE IF EXISTS spesies;")
            cursor.execute("DROP TABLE IF EXISTS satwa;")

        # 1. TABEL UTAMA: satwa (100% kompatibel dengan struktur eksisting aplikasi)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS satwa (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                label_ai TEXT UNIQUE NOT NULL,
                nama_indonesia TEXT NOT NULL,
                nama_inggris TEXT,
                nama_ilmiah TEXT,
                klasifikasi_taksonomi TEXT,
                ringkasan_habitat TEXT,
                ringkasan_makanan TEXT,
                ringkasan_status TEXT,
                ringkasan_ciri TEXT,

                ciri_fisik TEXT,
                habitat_persebaran TEXT,
                pola_hidup TEXT,
                perilaku_karakter TEXT,
                komunikasi_sosial TEXT,
                makanan_strategi TEXT,
                kemampuan_adaptasi TEXT,
                reproduksi_siklus TEXT,
                predator_ancaman TEXT,
                status_konservasi TEXT,
                peran_ekosistem TEXT,
                fakta_unik TEXT,
                kesejahteraan_satwa TEXT
            );
        ''')

        # 2. TABEL TAMBAHAN: riwayat_konservasi (riwayat status IUCN Red List untuk Bab 10)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS riwayat_konservasi (
                id_riwayat INTEGER PRIMARY KEY AUTOINCREMENT,
                label_ai TEXT NOT NULL,
                urutan INTEGER NOT NULL,
                tahun TEXT NOT NULL,
                status_iucn TEXT NOT NULL,
                keterangan TEXT NOT NULL,
                FOREIGN KEY (label_ai) REFERENCES satwa(label_ai)
                    ON DELETE CASCADE
                    ON UPDATE CASCADE
            );
        ''')

        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_riwayat_konservasi_label_ai
            ON riwayat_konservasi(label_ai, urutan);
        ''')

        # 3. TABEL TAMBAHAN: referensi_satwa (dokumentasi jurnal ilmiah & asesmen IUCN)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS referensi_satwa (
                id_referensi INTEGER PRIMARY KEY AUTOINCREMENT,
                label_ai TEXT NOT NULL,
                kategori_informasi TEXT NOT NULL,
                penulis TEXT NOT NULL,
                tahun INTEGER,
                judul_artikel TEXT NOT NULL,
                nama_jurnal TEXT,
                volume TEXT,
                nomor TEXT,
                halaman TEXT,
                doi TEXT,
                url TEXT,
                jenis_sumber TEXT NOT NULL,
                bagian_yang_didukung TEXT NOT NULL,
                tanggal_akses TEXT NOT NULL,
                FOREIGN KEY (label_ai) REFERENCES satwa(label_ai)
                    ON DELETE CASCADE
                    ON UPDATE CASCADE
            );
        ''')

        # Indeks agar pencarian referensi per satwa tetap cepat
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_referensi_label_ai
            ON referensi_satwa(label_ai);
        ''')

        conn.commit()
        status_mode = "Reset Bersih (Kosong)" if reset else "Sinkronisasi Aman (Data Lama Dipertahankan)"
        print(f"Kerangka database satwa.db berhasil disiapkan! Mode: {status_mode}")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Terjadi kesalahan saat menyiapkan database: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    # Default aman (reset=False): menambah tabel baru tanpa menghapus isi satwa.db
    # Ubah menjadi buat_database(reset=True) hanya jika ingin mengosongkan dan membangun ulang dari nol.
    buat_database(reset=False)
