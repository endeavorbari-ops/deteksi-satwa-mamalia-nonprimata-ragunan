# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_harimau_sumatera():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'harimau_sumatera',
            'Harimau Sumatera',
            'Sumatran Tiger',
            'Panthera tigris sumatrae',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Carnivora | Famili: Felidae | Genus: Panthera | Spesies: Panthera tigris (Subspesies: Panthera tigris sumatrae / kelompok P. t. sondaica)',

            # 6-9: 4 Data ringkasan
            'Hutan hujan tropis dataran rendah, hutan rawa gambut, hingga hutan pegunungan di Pulau Sumatera, Indonesia.',
            'Karnivora puncak pemangsa babi hutan, rusa sambar, kijang, kancil, hingga satwa sedang lain di hutan Sumatera.',
            'Critically Endangered (CR) — Kritis (IUCN Red List, tingkat subspesies)',
            'Subspesies harimau terkecil yang masih hidup; berwarna oranye lebih gelap dengan loreng hitam sangat rapat, janggut pipi lebat, dan selaput di sela jari kaki.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Harimau Sumatera adalah subspesies harimau bertubuh paling kecil sekaligus satu-satunya harimau asli Indonesia yang masih bertahan hidup (setelah Harimau Bali dan Harimau Jawa dinyatakan punah). '
                'Panjang total jantan dewasa sekitar 2,2–2,5 meter dengan berat 100–140 kg, sementara betina sekitar 75–110 kg. '
                'Dibandingkan Harimau Bengala, warna bulunya oranye lebih gelap kecokelatan dengan garis loreng hitam yang jauh lebih rapat, sempit, dan sering berpasangan. '
                'Harimau Sumatera jantan juga mudah dikenali dari rambut cambang (surai pipi) dan tengkuk yang lebih tebal.'
            ),
            # 11. habitat_persebaran
            (
                'Satwa ini endemik di Pulau Sumatera, Indonesia. Populasinya tersebar di kawasan hutan yang tersisa, mulai dari hutan hujan dataran rendah, hutan rawa gambut, hingga hutan pegunungan seperti di kawasan Leuser, Kerinci Seblat, Bukit Barisan Selatan, dan Way Kambas.'
            ),
            # 12. pola_hidup
            (
                'Harimau Sumatera bersifat soliter (menyendiri) dan sangat teritorial. Setiap individu memiliki wilayah jelajah luas di dalam hutan, di mana wilayah jantan dapat mencakup wilayah beberapa betina. '
                'Aktivitas utamanya berlangsung dari sore menjelang malam hingga pagi hari (krepuskular hingga nokturnal), menyesuaikan pergerakan mangsanya dan menghindari panas siang.'
            ),
            # 13. perilaku_karakter
            (
                'Harimau Sumatera adalah pemburu penyergap yang sabar, lincah, dan sangat waspada terhadap keberadaan manusia di alam liar. '
                'Mereka menyukai area dekat aliran sungai, pandai berenang, dan memanfaatkan semak belukar rapat untuk bersembunyi sebelum melancarkan serangan mendadak.'
            ),
            # 14. komunikasi_sosial
            (
                'Karena hidup menyendiri di hutan lebat, Harimau Sumatera mengandalkan penandaan wilayah melalui semprotan urine pada pepohonan, kotoran, serta goresan cakar untuk memberi sinyal kepada harimau lain. '
                'Komunikasi suara meliputi auman jarak jauh, geraman saat terancam, serta bunyi dengusan lembut saat berinteraksi akrab antara induk dan anak.'
            ),
            # 15. makanan_strategi
            (
                'Sebagai karnivora puncak di hutan Sumatera, mangsa utamanya meliputi babi hutan, rusa sambar, kijang, kancil, hingga satwa darat berukuran sedang lainnya seperti landak atau beruk. '
                'Harimau mengendap tenang mendekati mangsa hingga jarak sangat dekat lalu menyergapnya dengan cepat, kemudian membawa bangkai mangsa ke tempat terlindung.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Tubuhnya yang lebih ramping dan kecil merupakan bentuk adaptasi sempurna untuk bergerak cepat dan lincah menerobos hutan hujan Sumatera yang sangat lebat. '
                'Loreng hitam yang rapat memecah bentuk tubuh di kerimbunan hutan, sedangkan selaput tipis di antara jari-jari kakinya membantunya berenang lebih cekatan saat melintasi sungai atau rawa.'
            ),
            # 17. reproduksi_siklus
            (
                'Harimau Sumatera tidak memiliki musim kawin khusus. Setelah masa kehamilan sekitar 100–105 hari, induk melahirkan 2 hingga 3 ekor anak di tempat tersembunyi. '
                'Anak harimau lahir buta dan sepenuhnya bergantung pada induknya; mereka diasuh dan diajari berburu hingga usia sekitar 1,5–2 tahun sebelum mandiri.'
            ),
            # 18. predator_ancaman
            (
                'Harimau Sumatera dewasa tidak memiliki predator alami di habitatnya. '
                'Ancaman serius yang mendorongnya ke ambang kepunahan adalah perambahan dan konversi hutan menjadi perkebunan serta pemukiman, pemasangan jerat dan perburuan ilegal untuk perdagangan kulit, taring, serta tulang, dan konflik dengan manusia akibat menyempitnya habitat serta berkurangnya mangsa alami.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List menetapkan Harimau Sumatera (Panthera tigris sumatrae) berstatus Kritis atau Critically Endangered (CR) dengan tren populasi menurun dan perkiraan populasi liar hanya tersisa ratusan individu. '
                'Sebagai satu-satunya harimau Indonesia yang tersisa, satwa ini dilindungi secara ketat oleh hukum nasional dan menjadi fokus utama patroli anti-jerat, perlindungan taman nasional, serta program konservasi.'
            ),
            # 20. peran_ekosistem
            (
                'Sebagai predator puncak sekaligus spesies payung (umbrella species), menjaga kelestarian Harimau Sumatera berarti ikut melindungi seluruh hutan luas tempat tinggalnya beserta ribuan spesies tumbuhan dan satwa lain di dalamnya. '
                'Kehadirannya juga mengendalikan populasi babi hutan dan rusa agar regenerasi hutan tetap seimbang.'
            ),
            # 21. fakta_unik
            (
                '• Harimau terakhir Indonesia: Setelah Harimau Bali dan Harimau Jawa punah, Harimau Sumatera adalah satu-satunya harimau asli Nusantara yang masih hidup.\n'
                '• Jari kaki berselaput: Selaput tipis di sela jari kakinya membuat Harimau Sumatera sangat mahir berenang melintasi sungai dan rawa.\n'
                '• Punya cambang khas: Rambut di sekitar pipi dan tengkuknya lebih lebat dibandingkan harimau daratan Asia.\n'
                '• Paling gelap dan rapat lorengnya: Corak garis hitam yang sangat rapat membantunya menyamar di rimba Sumatera yang gelap dan teduh.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Di kebun binatang, Harimau Sumatera membutuhkan kandang yang cukup luas dengan banyak vegetasi peneduh agar terasa terlindung, kolam air untuk berenang, batang kayu garukan, tempat bertengger tinggi, pakan daging segar sesuai kebutuhan gizi, serta pengayaan perilaku berburu agar tetap aktif dan tidak stres.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('harimau_sumatera',))

        riwayat_konservasi_list = [
            ('harimau_sumatera', 1, '1996', 'Critically Endangered', 'Sangat Terancam Kepunahan (subspesies P. t. sumatrae)'),
            ('harimau_sumatera', 2, '2008', 'Critically Endangered', 'Sangat Terancam Kepunahan (subspesies P. t. sumatrae)'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('harimau_sumatera',))

        referensi_list = [
            (
                'harimau_sumatera', 'Status Konservasi IUCN',
                'IUCN Red List of Threatened Species', None,
                'Panthera tigris ssp. sumatrae (Sumatran Tiger)',
                'The IUCN Red List of Threatened Species',
                None, None, None,
                None,
                'https://www.iucnredlist.org/',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, predator_ancaman, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'harimau_sumatera', 'Daftar Koleksi & Taksonomi Lokal',
                'Taman Margasatwa Ragunan', 2025,
                'Data Satwa Mamalia Non Primata per Desember 2025',
                'Taman Margasatwa Ragunan',
                None, None, None,
                None,
                'https://ragunanzoo.jakarta.go.id/info-pengunjung/data-satwa/',
                'Institusi Konservasi Lokal',
                'identitas, nama_ilmiah',
                '2026-11-20'
            ),
            (
                'harimau_sumatera', 'Taksonomi Mamalia',
                'Mammal Diversity Database (ASM)', 2025,
                'Panthera tigris (Linnaeus, 1758)',
                'American Society of Mammalogists',
                None, None, None,
                None,
                'https://www.mammaldiversity.org/',
                'Basis Data Taksonomi Ilmiah',
                'klasifikasi_taksonomi, nama_ilmiah',
                '2026-12-23'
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
        print("Data Harimau Sumatera (harimau_sumatera) dan referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Harimau Sumatera: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_harimau_sumatera()