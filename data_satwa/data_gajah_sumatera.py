# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_gajah_sumatera():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'gajah_sumatera',
            'Gajah Sumatera',
            'Sumatran Elephant',
            'Elephas maximus sumatranus',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Proboscidea | Famili: Elephantidae | Genus: Elephas | Spesies: Elephas maximus (Subspesies: Elephas maximus sumatranus)',

            # 6-9: 4 Data ringkasan
            'Hutan hujan tropis dataran rendah, hutan rawa, dan lembah sungai di Pulau Sumatera, Indonesia.',
            'Herbivora raksasa pemakan rumput, daun, kulit kayu, ranting, bambu, serta aneka buah hutan.',
            'Critically Endangered (CR) — Kritis (IUCN Red List, tingkat subspesies)',
            'Mamalia darat terbesar di Indonesia dengan belalai panjang lentur, telinga lebih kecil dibanding gajah Afrika, dan puncak kepala yang tampak dua kubah.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Gajah Sumatera merupakan salah satu subspesies Gajah Asia sekaligus mamalia darat terbesar di Indonesia. '
                'Tinggi bahunya berkisar 2–3,2 meter dengan berat tubuh sekitar 2–4 ton (jantan dewasa lebih besar dibandingkan betina). '
                'Kulitnya berwarna abu-abu terang dengan sedikit bercak depigmentasi di telinga dan belalai. '
                'Dibandingkan gajah Afrika, daun telinga gajah Sumatera lebih kecil, punggungnya tampak melengkung ke atas, dan ujung belalainya hanya memiliki satu "jari" penjepit. '
                'Umumnya hanya gajah jantan yang menumbuhkan gading panjang, sedangkan betina tidak bergading atau hanya memiliki taring kecil.'
            ),
            # 11. habitat_persebaran
            (
                'Subspesies ini endemik di Pulau Sumatera, Indonesia, dengan kantong populasi tersisa yang tersebar terpisah-pisah seperti di Aceh, Riau, Jambi, Sumatera Selatan, Bengkulu, dan Lampung (termasuk Taman Nasional Way Kambas dan Bukit Barisan Selatan). '
                'Mereka sangat menyukai hutan dataran rendah di bawah ketinggian 300 meter yang dekat dengan sungai dan padang rumput.'
            ),
            # 12. pola_hidup
            (
                'Gajah Sumatera hidup dalam kelompok keluarga matriarkal yang dipimpin oleh betina tertua dan paling berpengalaman, beranggotakan para betina dewasa serta anak-anaknya. '
                'Sementara itu, gajah jantan yang sudah remaja akan meninggalkan kawanan untuk hidup menyendiri atau membentuk kelompok kecil bersama jantan lain. '
                'Mereka aktif mencari makan hampir sepanjang siang dan malam dengan menjelajahi rute jelajah yang luas.'
            ),
            # 13. perilaku_karakter
            (
                'Gajah dikenal sangat cerdas, memiliki daya ingat tajam terhadap lokasi sumber air dan jalur migrasi, serta menunjukkan ikatan sosial dan empati tinggi antaranggota kawanan. '
                'Mereka gemar mandi air, berkubang lumpur, dan menyemprotkan debu ke punggung untuk mendinginkan badan serta melindungi kulit dari sengatan matahari dan gigitan serangga.'
            ),
            # 14. komunikasi_sosial
            (
                'Gajah berkomunikasi melalui beragam suara mulai dari suara terompet keras hingga getaran infrasonik berfrekuensi sangat rendah yang dapat merambat jauh melintasi hutan dan tanah. '
                'Mereka juga berkomunikasi melalui sentuhan belalai (saling menyapa dan menenangkan anak), gerakan telinga, serta sinyal bau.'
            ),
            # 15. makanan_strategi
            (
                'Sebagai herbivora berukuran raksasa, gajah Sumatera menghabiskan sebagian besar harinya untuk makan rumput, dedaunan, tunas bambu, akar, kulit pohon, dan buah-buahan hutan—dengan konsumsi harian yang dapat mencapai lebih dari seratus kilogram tumbuhan dan puluhan hingga seratusan liter air. '
                'Belalainya yang kuat namun presisi dipakai untuk mencabut rumput, mematahkan ranting, dan mengupas kulit kayu.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Belalai yang merupakan gabungan hidung dan bibir atas berisi puluhan ribu serabut otot tanpa tulang, membuatnya sanggup mengangkat batang kayu berat sekaligus memungut buah kecil. '
                'Daun telinga yang kaya pembuluh darah dikibaskan seperti kipas untuk membuang panas tubuh, sementara bantalan lemak elastis di telapak kaki meredam beban tubuh hingga gajah dapat melangkah nyaris tanpa suara.'
            ),
            # 17. reproduksi_siklus
            (
                'Gajah memiliki masa kehamilan terpanjang di antara semua mamalia darat, yaitu sekitar 20–22 bulan. '
                'Induk biasanya hanya melahirkan satu ekor anak (pedet) setiap 3–5 tahun sekali. '
                'Anak gajah dirawat tidak hanya oleh induknya, tetapi juga dijaga bersama oleh para betina lain dalam kawanan.'
            ),
            # 18. predator_ancaman
            (
                'Gajah Sumatera dewasa hampir tidak memiliki predator alami, meski anak gajah yang terpisah dapat menjadi incaran harimau. '
                'Ancaman terbesarnya datang dari aktivitas manusia: penyusutan drastis hutan dataran rendah Sumatera akibat pembukaan lahan dan perkebunan, konflik manusia-gajah (termasuk peracunan dan jerat), serta perburuan liar untuk mengambil gading jantan.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List menetapkan Gajah Sumatera dalam status Kritis atau Critically Endangered (CR) dengan tren populasi terus menurun karena hilangnya sebagian besar habitat hutan alaminya dalam beberapa generasi terakhir. '
                'Satwa ini dilindungi penuh oleh hukum Indonesia dengan upaya konservasi mencakup patroli anti-perburuan, mitigasi konflik di sekitar taman nasional, serta perlindungan koridor jelajah.'
            ),
            # 20. peran_ekosistem
            (
                'Gajah Sumatera dijuluki "insinyur ekosistem" karena membuka celah cahaya dan jalur setapak di hutan lebat yang dimanfaatkan satwa lain, membantu mendaur ulang nutrisi lewat kotorannya, serta menyebarkan biji berbagai jenis pohon hutan hingga berkilo-kilometer jauhnya.'
            ),
            # 21. fakta_unik
            (
                '• Punya 20 pasang tulang rusuk: Gajah Sumatera memiliki 20 pasang tulang rusuk—satu pasang lebih banyak dibandingkan subspesies Gajah Asia lainnya.\n'
                '• Kehamilan hampir 2 tahun: Masa kehamilan sekitar 20–22 bulan menjadikannya yang terlama di dunia mamalia darat.\n'
                '• Berkomunikasi lewat getaran tanah: Suara infrasonik gajah tidak terdengar telinga manusia, tetapi dapat ditangkap oleh gajah lain dari jarak jauh.\n'
                '• Berjalan hampir tanpa suara: Meski beratnya mencapai beberapa ton, bantalan lunak di telapak kakinya membuat langkah gajah sangat senyap.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Gajah membutuhkan ruang gerak yang sangat luas, tanah alami yang empuk bagi kesehatan kaki dan kuku, kolam air serta area lumpur dan pasir untuk mandi debu, pakan hijauan serat berlimpah, serta interaksi sosial bersama kelompoknya agar kesehatan fisik dan mentalnya tetap terjaga.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('gajah_sumatera',))

        riwayat_konservasi_list = [
            ('gajah_sumatera', 1, '1986', 'Endangered', 'Terancam Kepunahan (tingkat spesies E. maximus)'),
            ('gajah_sumatera', 2, '1996', 'Endangered', 'Terancam Kepunahan (tingkat spesies E. maximus)'),
            ('gajah_sumatera', 3, '2008', 'Endangered', 'Terancam Kepunahan (tingkat spesies E. maximus)'),
            ('gajah_sumatera', 4, '2011', 'Critically Endangered', 'Sangat Terancam Kepunahan (subspesies E. m. sumatranus)'),
            ('gajah_sumatera', 5, '2019', 'Critically Endangered', 'Sangat Terancam Kepunahan (subspesies E. m. sumatranus)'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('gajah_sumatera',))

        referensi_list = [
            (
                'gajah_sumatera', 'Status Konservasi IUCN',
                'IUCN Red List of Threatened Species', None,
                'Elephas maximus ssp. sumatranus (Sumatran Elephant)',
                'The IUCN Red List of Threatened Species',
                None, None, None,
                None,
                'https://www.iucnredlist.org/',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, predator_ancaman, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'gajah_sumatera', 'Daftar Koleksi & Taksonomi Lokal',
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
                'gajah_sumatera', 'Taksonomi Mamalia',
                'Mammal Diversity Database (ASM)', 2025,
                'Elephas maximus Linnaeus, 1758',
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
        print("Data Gajah Sumatera (gajah_sumatera) dan referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Gajah Sumatera: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_gajah_sumatera()