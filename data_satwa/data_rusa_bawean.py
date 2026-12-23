# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_rusa_bawean():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'rusa_bawean',
            'Rusa Bawean',
            'Bawean Deer',
            'Axis kuhlii',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Artiodactyla | Famili: Cervidae | Genus: Axis | Spesies: Axis kuhlii',

            # 6-9: 4 Data ringkasan
            'Endemik Pulau Bawean (Laut Jawa, Indonesia); menghuni hutan sekunder lebat, semak belukar, dan tepi hutan perbukitan.',
            'Herbivora pemakan daun muda, pucuk ranting, rumput, semak, dan tumbuhan herba lantai hutan.',
            'Critically Endangered (CR) — Kritis (IUCN Red List, 2015)',
            'Rusa endemik bertubuh mungil berbulu cokelat polos dengan kaki belakang sedikit lebih tinggi dari kaki depan serta ranggah bercabang tiga pada jantan.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Rusa Bawean merupakan salah satu spesies rusa paling langka dan berukuran kecil. Tinggi bahunya hanya sekitar 60–70 cm dengan panjang tubuh 105–115 cm dan berat badan berkisar 35–50 kg. '
                'Bulunya berwarna cokelat muda hingga cokelat tua polos (hanya anak yang baru lahir memiliki bintik putih samar yang cepat menghilang), dengan warna lebih terang di bagian dagu, perut, dan bawah ekor. '
                'Hanya rusa jantan yang menumbuhkan ranggah (tanduk bercabang tiga) yang luruh dan tumbuh kembali secara berkala.'
            ),
            # 11. habitat_persebaran
            (
                'Rusa Bawean adalah satwa endemik yang seluruh populasi liarnya hanya hidup di satu pulau kecil, yakni Pulau Bawean di Laut Jawa, Kabupaten Gresik, Jawa Timur. '
                'Mereka sangat menyukai hutan sekunder dengan semak belukar lebat di lereng perbukitan yang menyediakan tempat persembunyian aman sekaligus banyak tumbuhan muda untuk dimakan.'
            ),
            # 12. pola_hidup
            (
                'Di alam liar Pulau Bawean, rusa ini bersifat pemalu dan sebagian besar aktif pada sore menjelang malam hingga dini hari (krepuskular dan nokturnal), sementara siang hari dihabiskan beristirahat di balik semak rapat. '
                'Mereka cenderung hidup menyendiri (soliter) atau dalam kelompok sangat kecil seperti induk bersama anaknya.'
            ),
            # 13. perilaku_karakter
            (
                'Rusa Bawean sangat waspada terhadap gangguan dan memiliki gaya lari khas dengan kepala ditundukkan rendah agar mudah menerobos semak belukar tebal. '
                'Karena kaki belakangnya sedikit lebih panjang daripada kaki depan, posturnya tampak agak menunduk ke depan saat berjalan di lereng hutan.'
            ),
            # 14. komunikasi_sosial
            (
                'Saat mendeteksi bahaya atau terkejut, Rusa Bawean mengeluarkan suara gonggongan pendek yang keras dan mengangkat ekornya yang bagian bawahnya berwarna putih sebagai tanda peringatan. '
                'Rusa jantan juga meninggalkan tanda aroma dari kelenjar wajah dan menggosokkan ranggahnya pada batang pohon kecil.'
            ),
            # 15. makanan_strategi
            (
                'Rusa Bawean adalah herbivora pemamah biak yang memakan dedaunan muda, pucuk semak, rumput, tumbuhan herba, dan kadang buah atau tanaman di tepi hutan. '
                'Mereka mencari makan di area hutan sekunder yang terbuka sebagian atau tepi hutan pada waktu senja hingga malam saat gangguan manusia minim.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Ukuran tubuh yang mungil dan kebiasaan berlari dengan kepala merunduk merupakan adaptasi sempurna untuk meloloskan diri di dalam semak rapat Pulau Bawean. '
                'Aktivitas yang berpusat pada malam hari membantunya menghindari kontak dengan manusia serta anjing kampung di sekitar hutan.'
            ),
            # 17. reproduksi_siklus
            (
                'Rusa Bawean dapat berkembang biak sepanjang tahun dengan puncak kelahiran tertentu. '
                'Masa kehamilan berlangsung sekitar 7,5–8 bulan (sekitar 225–230 hari) dan induk umumnya melahirkan satu ekor anak di semak yang tersembunyi. '
                'Anak rusa disembunyikan oleh induknya di balik vegetasi rapat pada hari-hari pertama hingga cukup kuat berjalan mengikuti induknya.'
            ),
            # 18. predator_ancaman
            (
                'Di Pulau Bawean tidak ada predator mamalia besar alami seperti harimau, namun anjing liar/kampung dan ular sanca besar dapat mengancam anak rusa. '
                'Ancaman terbesar berasal dari isolasi geografis pulau kecil, konversi hutan menjadi perkebunan (seperti jati monokultur yang minim pakan bawah), kebakaran hutan, serta perburuan di masa lalu.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List (2015) menetapkan Rusa Bawean berstatus Kritis atau Critically Endangered (CR) karena seluruh populasinya hanya terbatas di satu pulau kecil dengan jumlah individu dewasa yang sangat sedikit (penelitian lapangan mencatat hanya ratusan individu tersisa). '
                'Satwa ini dilindungi ketat oleh hukum Indonesia dengan pusat pelestarian di Suaka Margasatwa Pulau Bawean serta program penangkaran ex-situ.'
            ),
            # 20. peran_ekosistem
            (
                'Sebagai herbivora asli utama di ekosistem hutan Pulau Bawean, Rusa Bawean membantu mengendalikan pertumbuhan tumbuhan bawah dan semak serta menyebarkan biji berbagai jenis tumbuhan hutan.'
            ),
            # 21. fakta_unik
            (
                '• Rusa paling terisolasi di dunia: Seluruh populasi liarnya di bumi hanya ada di Pulau Bawean yang luasnya kurang dari 200 km².\n'
                '• Postur lari merunduk: Tidak melompat tinggi seperti banyak rusa lain, Rusa Bawean justru menunduk menerobos semak rapat saat menghindar.\n'
                '• Ranggah tumbuh tiap tahun: Ranggah jantan bercabang tiga akan tanggal secara alami dan tumbuh kembali setiap siklus tahunan.\n'
                '• Lebih suka hutan sekunder: Studi kamera jebak membuktikan mereka lebih sering memilih hutan sekunder yang kaya semak muda dibandingkan hutan jati yang gersang.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Karena sifatnya sangat pemalu dan mudah kaget, Rusa Bawean di kebun binatang membutuhkan kandang yang tenang dengan banyak semak atau naungan tempat bersembunyi, tanah alami untuk mengasah kuku, pakan dedaunan segar serta rumput, dan perlindungan dari kebisingan berlebih.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('rusa_bawean',))

        riwayat_konservasi_list = [
            ('rusa_bawean', 1, '1986', 'Rare', 'Langka'),
            ('rusa_bawean', 2, '1988', 'Rare', 'Langka'),
            ('rusa_bawean', 3, '1990', 'Rare', 'Langka'),
            ('rusa_bawean', 4, '1994', 'Endangered', 'Terancam Kepunahan'),
            ('rusa_bawean', 5, '1996', 'Endangered', 'Terancam Kepunahan'),
            ('rusa_bawean', 6, '2008', 'Critically Endangered', 'Sangat Terancam Kepunahan'),
            ('rusa_bawean', 7, '2013', 'Critically Endangered', 'Sangat Terancam Kepunahan'),
            ('rusa_bawean', 8, '2015', 'Critically Endangered', 'Sangat Terancam Kepunahan'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('rusa_bawean',))

        referensi_list = [
            (
                'rusa_bawean', 'Status Konservasi IUCN',
                'Semiadi, G., Duckworth, J. W., & Timmins, R.', 2015,
                'Axis kuhlii',
                'The IUCN Red List of Threatened Species',
                '2015', None, 'e.T2447A73071875',
                '10.2305/IUCN.UK.2015-2.RLTS.T2447A73071875.en',
                'https://doi.org/10.2305/IUCN.UK.2015-2.RLTS.T2447A73071875.en',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, habitat_persebaran, predator_ancaman, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'rusa_bawean', 'Populasi & Distribusi Pulau Bawean',
                'Rahman, D. A., Gonzalez, G., & Aulagnier, S.', 2017,
                'Population size, distribution and status of the remote and Critically Endangered Bawean deer Axis kuhlii',
                'Oryx',
                '51', '4', '665-672',
                '10.1017/S0030605316000429',
                'https://doi.org/10.1017/S0030605316000429',
                'Jurnal Ilmiah Peer-Reviewed',
                'habitat_persebaran, pola_hidup, status_konservasi, fakta_unik',
                '2026-11-20'
            ),
            (
                'rusa_bawean', 'Tren Populasi & Tantangan Konservasi',
                'Rahman, D. A., et al.', 2023,
                'Population trend and ecology of the most isolated deer in the world, Bawean deer (Axis kuhlii): conservation challenges',
                'Therya',
                '14', '2', '281-292',
                '10.12933/therya-23-2207',
                'https://doi.org/10.12933/therya-23-2207',
                'Jurnal Ilmiah Peer-Reviewed',
                'habitat_persebaran, predator_ancaman, status_konservasi, fakta_unik',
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
        print("Data Rusa Bawean (rusa_bawean) dan 3 referensi ilmiah berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Rusa Bawean: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_rusa_bawean()