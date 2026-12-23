# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_nutria_koypu():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'nutria_koypu',
            'Nutria (Koypu)',
            'Coypu (Nutria)',
            'Myocastor coypus',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Rodentia | Famili: Echimyidae | Genus: Myocastor | Spesies: Myocastor coypus',

            # 6-9: 4 Data ringkasan
            'Lahan basah, rawa air tawar, tepi sungai berarus lambat, dan danau bervegetasi lebat asal Amerika Selatan.',
            'Herbivora pemakan akar tanaman air, batang rumput rawa, daun, umbi, dan sayuran.',
            'Least Concern (LC) — Risiko Rendah (IUCN Red List)',
            'Hewan pengerat air berukuran besar mirip berang-berang berekor bulat panjang, berbulu cokelat gelap tebal tahan air, kaki belakang berselaput, serta sepasang gigi seri besar berwarna oranye cerah.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Nutria atau Koypu (Myocastor coypus) adalah mamalia pengerat semi-akuatik berukuran besar yang sekilas tampak seperti perpaduan tikus raksasa dan biwara (beaver). '
                'Panjang tubuhnya berkisar 40–60 cm dengan ekor bulat panjang bersisik sekitar 30–45 cm (berbeda dari ekor pipih lebar milik biwara) dan berat badan umumnya 5–9 kg. '
                'Ciri yang paling langsung mencuri perhatian adalah empat gigi seri depannya yang besar dan berwarna kuning-oranye terang, kumis putih panjang di sekitar moncong, bulu dua lapis cokelat gelap tahan air, serta kaki belakang berselaput untuk berenang.'
            ),
            # 11. habitat_persebaran
            (
                'Nutria berasal dari wilayah selatan dan tengah Amerika Selatan (seperti Argentina, Uruguay, Paraguay, Brasil selatan, Bolivia, dan Chili). '
                'Karena pernah dibudidayakan secara luas untuk diambil bulunya lalu sebagian lepas ke alam, Nutria kini juga banyak ditemukan di lahan basah Amerika Utara, Eropa, dan sebagian Asia. '
                'Mereka selalu tinggal di tepi rawa, danau, kanal, dan sungai berarus tenang yang kaya tumbuhan air.'
            ),
            # 12. pola_hidup
            (
                'Nutria bersifat semi-akuatik dan hidup dalam kelompok sosial kecil berisi beberapa betina, anak-anaknya, dan satu pejantan dominan. '
                'Mereka paling aktif mencari makan sejak sore menjelang malam hingga pagi hari (krepuskular dan nokturnal), sementara siang hari dihabiskan beristirahat di dalam liang galian tepi sungai atau anjungan sarang dari tumpukan alang-alang.'
            ),
            # 13. perilaku_karakter
            (
                'Nutria adalah perenang dan penyelam yang cekatan, sering terlihat berenang tenang hanya dengan kepala menyembul di permukaan air, serta rajin menyisir bulunya di tepi daratan menggunakan kaki depan agar lapisan minyak anti-airnya tetap merata. '
                'Ketika merasa terancam di darat, mereka segera menceburkan diri ke air.'
            ),
            # 14. komunikasi_sosial
            (
                'Anggota kelompok Nutria berkomunikasi melalui suara lenguhan pelan, rengekan, serta dengkuran saat bersama pasangan atau anak-anaknya, dan menandai jalur di tepi air menggunakan kelenjar bau di dekat mulut dan pangkal ekor.'
            ),
            # 15. makanan_strategi
            (
                'Nutria adalah herbivora rakus yang mengonsumsi batang, akar, umbi, dan daun tumbuhan air serta rumput rawa—jumlah makan hariannya dapat mencapai seperempat dari bobot tubuhnya sendiri. '
                'Saat makan di atas air atau tepi kolam, mereka sering duduk dan memegang batang tanaman memakai kedua tangan depannya.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Warna oranye cerah pada gigi serinya berasal dari kandungan zat besi yang sangat tinggi pada lapisan enamel sehingga giginya ekstra keras untuk mengerat akar dan kayu keras. '
                'Kaki belakang berselaput berfungsi seperti dayung, lubang hidung dan mulutnya dapat menutup rapat saat menyelam, dan uniknya puting susu betina terletak tinggi di sisi punggung agar anak-anaknya tetap bisa menyusu bahkan saat induk sedang mengapung berenang di air.'
            ),
            # 17. reproduksi_siklus
            (
                'Nutria berkembang biak sangat produktif sepanjang tahun. '
                'Masa kehamilan berlangsung sekitar 4–4,5 bulan (sekitar 130 hari) dan induk melahirkan rata-rata 4–6 ekor anak. '
                'Anak Nutria lahir dalam keadaan sudah berbulu penuh, bermata terbuka, dan mampu berenang serta mencicipi tanaman lunak hanya dalam hitungan hari setelah lahir.'
            ),
            # 18. predator_ancaman
            (
                'Di habitat aslinya di Amerika Selatan, Nutria dimangsa oleh kaiman, jaguar, puma, anjing hutan, dan ular anakonda. '
                'Di luar wilayah asalnya, Nutria justru sering menjadi spesies invasif yang merusak tanggul dan vegetasi rawa sehingga kerap dikendalikan manusia.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List menetapkan Nutria (Myocastor coypus) dalam kategori Risiko Rendah atau Least Concern (LC) karena populasinya sangat stabil dan melimpah di habitat aslinya maupun wilayah introduksi.'
            ),
            # 20. peran_ekosistem
            (
                'Di lahan basah aslinya di Amerika Selatan, Nutria berperan menjaga keseimbangan pertumbuhan tumbuhan air rawa dan menjadi sumber mangsa alami bagi predator lahan basah seperti kaiman dan kucing besar.'
            ),
            # 21. fakta_unik
            (
                '• Gigi oranye kaya zat besi: Gigi depan Nutria berwarna oranye mencolok karena diperkuat mineral besi alami agar kuat mengerat batang dan akar keras.\n'
                '• Menyusui sambil berenang: Puting susu induk Nutria berada di sisi samping dekat punggung sehingga bayi bisa menyusu tanpa tenggelam saat induknya berenang.\n'
                '• Mampu menyelam hingga 5 menit: Saat menghindar dari ancaman, Nutria dapat menahan napas di bawah air selama beberapa menit.\n'
                '• Sering tertukar dengan kapibara atau biwara: Nutria jauh lebih kecil dari kapibara dan punya ekor bulat panjang (bukan pipih seperti biwara).'
            ),
            # 22. kesejahteraan_satwa
            (
                'Di kebun binatang, Nutria membutuhkan kolam air bersih yang cukup luas dan dalam untuk berenang setiap hari, tepi daratan kering dengan tempat berteduh atau liang buatan, bahan kayu lunak untuk mengasah gigi oranyenya, serta pasokan sayuran hijau, umbi, dan rumput segar.'
            )
        )

        cursor.execute('''
            INSERT OR REPLACE INTO satwa (
                label_ai, nama_indonesia, nama_inggris, nama_ilmiah,
                klasifikasi_taksonomi, ringkasan_habitat,
                ringkasan_makanan, ringkasan_status, ringkasan_ciri,
                ciri_fisik, habitat_persebaran, pola_hidup,
                perilaku_karakter, komunikasi_sosial,
                makanan_strategi, kemampuan_adaptasi,
                reproduksi_siklus, predator_ancaman,
                status_konservasi, peran_ekosistem,
                fakta_unik, kesejahteraan_satwa
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', data_satwa)

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('nutria_koypu',))

        riwayat_konservasi_list = [
            ('nutria_koypu', 1, '1996', 'Lower Risk / Least Concern', 'Risiko Rendah'),
            ('nutria_koypu', 2, '2008', 'Least Concern', 'Risiko Rendah'),
            ('nutria_koypu', 3, '2016', 'Least Concern', 'Risiko Rendah'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('nutria_koypu',))

        referensi_list = [
            (
                'nutria_koypu', 'Status Konservasi IUCN',
                'IUCN Red List of Threatened Species', None,
                'Myocastor coypus (Coypu)',
                'The IUCN Red List of Threatened Species',
                None, None, None,
                None,
                'https://www.iucnredlist.org/',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, habitat_persebaran, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'nutria_koypu', 'Taksonomi Mamalia',
                'Mammal Diversity Database (ASM)', 2025,
                'Myocastor coypus (Molina, 1782)',
                'American Society of Mammalogists',
                None, None, None,
                None,
                'https://www.mammaldiversity.org/',
                'Basis Data Taksonomi Ilmiah',
                'klasifikasi_taksonomi, nama_ilmiah',
                '2026-11-20'
            ),
            (
                'nutria_koypu', 'Observasi Lapangan Koleksi',
                'Taman Margasatwa Ragunan', 2026,
                'Observasi Koleksi Satwa Mamalia Non Primata (Nutria / Koypu)',
                'Dokumentasi Lapangan Taman Margasatwa Ragunan',
                None, None, None,
                None,
                None,
                'Institusi Konservasi Lokal (Observasi Lapangan)',
                'identitas, nama_ilmiah',
                '2026-11-20'
            ),
        ]

        cursor.executemany('''
            INSERT INTO referensi_satwa (
                label_ai, kategori_informasi, penulis, tahun, judul_artikel,
                nama_jurnal, volume, nomor, halaman, doi, url,
                jenis_sumber, bagian_yang_didukung, tanggal_akses
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', referensi_list)

        conn.commit()
        print("Data Nutria (Koypu) (nutria_koypu) dan 3 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Nutria (Koypu): {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_nutria_koypu()
