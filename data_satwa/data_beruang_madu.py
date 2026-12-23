# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_beruang_madu():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'beruang_madu',
            'Beruang Madu',
            'Sun Bear',
            'Helarctos malayanus',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Carnivora | Famili: Ursidae | Genus: Helarctos | Spesies: Helarctos malayanus',

            # 6-9: 4 Data ringkasan
            'Hutan hujan tropis dataran rendah hingga pegunungan di Asia Tenggara, termasuk Pulau Sumatera dan Kalimantan.',
            'Omnivora pemakan buah-buahan hutan, madu, rayap, semut, kumbang, dan tunas tumbuhan.',
            'Vulnerable (VU) — Rentan (IUCN Red List)',
            'Beruang terkecil di dunia berbulu hitam pendek licin dengan corak khas berwarna krem kekuningan berbentuk huruf U di dada.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Beruang madu adalah spesies beruang terkecil di dunia. Panjang tubuhnya sekitar 1,2–1,5 meter dengan berat dewasa umumnya berkisar 25–65 kg, '
                'dan jantan biasanya sedikit lebih besar daripada betina. Bulunya pendek, rapat, dan berwarna hitam pekat dengan moncong lebih terang. '
                'Ciri paling mudah dikenali adalah bercak kuning keemasan atau krem menyerupai bulan sabit di dadanya—pola ini unik pada setiap individu layaknya sidik jari manusia. '
                'Beruang madu juga memiliki cakar melengkung sangat panjang serta lidah lentur yang dapat menjulur hingga sekitar 20–25 cm.'
            ),
            # 11. habitat_persebaran
            (
                'Satwa ini tersebar di kawasan hutan tropis Asia Tenggara, mulai dari daratan Asia Tenggara (Myanmar, Thailand, Laos, Kamboja, Vietnam, Semenanjung Malaysia) hingga Indonesia di Pulau Sumatera dan Kalimantan. '
                'Habitat utamanya adalah hutan hujan tropis primer dan sekunder yang lebat serta memiliki banyak pohon besar berbuah dan kayu lapuk.'
            ),
            # 12. pola_hidup
            (
                'Beruang madu hidup menyendiri (soliter), kecuali induk yang sedang mengasuh anaknya atau pasangan saat musim kawin. '
                'Karena hidup di daerah tropis yang hangat sepanjang tahun, beruang madu tidak melakukan hibernasi (tidur panjang musim dingin). '
                'Mereka aktif terutama pada siang hari atau menjelang senja, namun bisa menjadi lebih aktif di malam hari di wilayah yang dekat dengan aktivitas manusia.'
            ),
            # 13. perilaku_karakter
            (
                'Beruang madu merupakan pemanjat pohon yang sangat ulung dan kerap membuat sarang sederhana dari ranting di atas pohon untuk beristirahat atau berjemur. '
                'Di alam liar mereka cenderung pemalu dan menghindar dari manusia, tetapi dapat bersikap defensif menggunakan cakar dan giginya yang kuat jika merasa terpojok atau saat induk melindungi anaknya.'
            ),
            # 14. komunikasi_sosial
            (
                'Untuk menandai wilayah di hutan, beruang madu meninggalkan bekas cakaran pada batang pohon serta menggosokkan tubuhnya untuk meninggalkan aroma. '
                'Saat berinteraksi dengan sesamanya, mereka menggunakan berbagai suara seperti geraman, dengusan, hingga gonggongan pendek, serta ekspresi wajah untuk menunjukkan sikap bersahabat maupun waspada.'
            ),
            # 15. makanan_strategi
            (
                'Meski masuk keluarga karnivora, beruang madu adalah omnivora oportunis. Makanan utamanya berupa serangga sosial seperti rayap, semut, dan larva kumbang, aneka buah hutan (terutama buah ara/Ficus), serta madu lebah liar. '
                'Dengan cakar kuatnya, beruang madu merobek batang kayu lapuk dan sarang lebah, lalu menjulurkan lidahnya yang panjang dan lengket untuk mengambil madu dan serangga di celah sempit.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Bulu yang pendek dan tipis membantu beruang madu tidak kepanasan di iklim hutan tropis yang lembap. '
                'Telapak kaki yang lebar tanpa bulu dan jari kaki yang sedikit mengarah ke dalam memudahkan mereka mencengkeram batang pohon licin saat memanjat. '
                'Kulit di sekitar lehernya pun cukup longgar sehingga memberi ruang gerak untuk membela diri jika diserang predator.'
            ),
            # 17. reproduksi_siklus
            (
                'Beruang madu tidak memiliki musim kawin tertentu dan dapat berkembang biak sepanjang tahun. '
                'Masa kehamilan berlangsung sekitar 95 hari (meski kadang lebih lama karena jeda penanaman embrio), dengan induk melahirkan 1 hingga 2 ekor anak di dalam lubang pohon yang aman. '
                'Anak beruang lahir dalam keadaan buta dan tidak berbulu, lalu tetap bersama induknya selama sekitar 1,5–2 tahun hingga mandiri.'
            ),
            # 18. predator_ancaman
            (
                'Di alam liar, predator alaminya antara lain harimau, macan dahan, dan ular sanca berukuran besar. '
                'Namun ancaman terbesar berasal dari aktivitas manusia: pembukaan hutan untuk perkebunan dan pemukiman, kebakaran hutan, perburuan ilegal untuk diambil empedu dan cakarnya, serta penangkapan anak beruang untuk perdagangan satwa peliharaan ilegal.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List menetapkan Beruang Madu dalam kategori Rentan atau Vulnerable (VU) dengan tren populasi yang terus menurun akibat penyusutan hutan tropis dan perburuan. '
                'Di Indonesia, beruang madu merupakan satwa dilindungi undang-undang dan menjadi maskot kebanggaan Kota Balikpapan, Kalimantan Timur.'
            ),
            # 20. peran_ekosistem
            (
                'Beruang madu dijuluki "insinyur sekaligus petani hutan". Kebiasaannya memakan buah hutan membantu menyebarkan biji pohon ke berbagai penjuru hutan, '
                'sementara aktivitasnya membongkar sarang rayap membantu mengendalikan populasi serangga perusak kayu dan menciptakan lubang pohon yang kemudian dimanfaatkan satwa hutan lain sebagai sarang.'
            ),
            # 21. fakta_unik
            (
                '• Beruang paling mungil di dunia: Ukurannya hanya sekitar separuh tinggi beruang hitam Amerika.\n'
                '• Lidah super panjang: Lidahnya bisa menjulur hingga sekitar 20–25 cm untuk menyedot madu dan rayap dari dalam batang pohon.\n'
                '• Bercak dada seperti sidik jari: Pola warna kuning di dada setiap beruang madu berbeda-beda dan dapat digunakan peneliti untuk mengenali tiap individu.\n'
                '• Tidak pernah hibernasi: Karena tinggal di hutan tropis dengan pakan tersedia sepanjang tahun, beruang madu tetap aktif sepanjang musim.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Karena sangat cerdas dan aktif memanjat, beruang madu di penangkaran membutuhkan kandang luas dengan struktur panjatan kokoh, tempat tidur tinggi, kolam air, serta pengayaan lingkungan (enrichment) seperti kayu lapuk atau wadah pakan tersembunyi untuk menyalurkan naluri membongkar dan mencari makan agar tidak bosan atau stres.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('beruang_madu',))

        riwayat_konservasi_list = [
            ('beruang_madu', 1, '1994', 'Vulnerable', 'Rentan'),
            ('beruang_madu', 2, '1996', 'Data Deficient', 'Kekurangan Data'),
            ('beruang_madu', 3, '2008', 'Vulnerable', 'Rentan'),
            ('beruang_madu', 4, '2017', 'Vulnerable', 'Rentan'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('beruang_madu',))

        referensi_list = [
            (
                'beruang_madu', 'Status Konservasi IUCN',
                'IUCN Red List of Threatened Species', None,
                'Helarctos malayanus (Sun Bear)',
                'The IUCN Red List of Threatened Species',
                None, None, None,
                None,
                'https://www.iucnredlist.org/',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, predator_ancaman, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'beruang_madu', 'Daftar Koleksi & Taksonomi Lokal',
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
                'beruang_madu', 'Taksonomi Mamalia',
                'Mammal Diversity Database (ASM)', 2025,
                'Helarctos malayanus (Raffles, 1821)',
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
        print("Data Beruang Madu (beruang_madu) dan referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Beruang Madu: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_beruang_madu()