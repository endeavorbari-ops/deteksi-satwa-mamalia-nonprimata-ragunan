# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_binturong_sumatera():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'binturong_sumatera',
            'Binturong Sumatera',
            'Sumatran Binturong',
            'Arctictis binturong penicillatus',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Carnivora | Famili: Viverridae | Genus: Arctictis | Spesies: Arctictis binturong (Subspesies: Arctictis binturong penicillatus)',

            # 6-9: 4 Data ringkasan
            'Kanopi pepohonan tinggi pada hutan hujan tropis primer dan sekunder di Pulau Sumatera, Indonesia.',
            'Omnivora dominan pemakan buah-buahan hutan (terutama buah ara/Ficus), ditambah daun muda, serangga, dan satwa kecil.',
            'Vulnerable (VU) — Rentan pada tingkat spesies Arctictis binturong (IUCN Red List)',
            'Mamalia pemanjat berbulu panjang gelap kasar dengan rumbai rambut di ujung telinga, kumis putih panjang, dan ekor kuat yang mampu melilit dahan seperti tangan kelima.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                "Binturong Sumatera memiliki perawakan kekar seperti beruang kecil dengan wajah mirip kucing sehingga sering dijuluki 'beruang kucing' (bearcat), meski sebenarnya adalah anggota terbesar keluarga musang (Viverridae). "
                'Panjang tubuhnya sekitar 60–95 cm dengan ekor berotot yang hampir sama panjangnya serta berat badan 9–20 kg. '
                'Bulunya lebat, panjang, dan agak kasar berwarna cokelat kehitaman hingga hitam dengan sedikit semburat keabu-abuan di ujung rambut, telinga berjambul, dan kumis putih panjang.'
            ),
            # 11. habitat_persebaran
            (
                'Populasi Binturong Sumatera hidup di hutan hujan tropis dataran rendah hingga pegunungan di Pulau Sumatera (secara spesies luas, Arctictis binturong tersebar dari Asia Selatan hingga Asia Tenggara termasuk Sumatera, Jawa, dan Kalimantan). '
                'Mereka sangat bergantung pada hutan dengan tajuk pohon yang saling terhubung agar dapat berpindah tanpa harus turun ke tanah.'
            ),
            # 12. pola_hidup
            (
                'Binturong Sumatera bersifat arboreal (hidup di atas pohon), cenderung menyendiri (soliter), dan paling aktif mencari makan pada malam hari serta waktu senja dan fajar (nokturnal dan krepuskular). '
                'Pada siang hari, mereka memilih beristirahat sambil melingkarkan tubuh di cabang pohon besar atau lubang batang pohon.'
            ),
            # 13. perilaku_karakter
            (
                'Gerakannya di atas dahan terlihat tenang, lambat, dan penuh perhitungan. '
                'Ekornya terus menjaga keseimbangan dan siap mencengkeram ranting kapan saja. '
                'Bila merasa terdesak atau terancam, binturong akan menggeram, mendesis keras, dan menggunakan cakar serta taringnya untuk mempertahankan diri.'
            ),
            # 14. komunikasi_sosial
            (
                'Seperti kerabat binturong lainnya, Binturong Sumatera memiliki kelenjar aroma di dekat pangkal ekornya yang meninggalkan bau harum mirip popcorn mentega hangat di sepanjang dahan yang dilaluinya. '
                "Aroma ini menjadi 'papan pengumuman' untuk menandai wilayah dan menyampaikan kesiapan kawin, didukung suara dengkuran pelan maupun desisan."
            ),
            # 15. makanan_strategi
            (
                'Meskipun tergolong ordo Carnivora, sebagian besar menu Binturong Sumatera berupa buah-buahan hutan matang—khususnya buah ara (Ficus). '
                'Mereka juga memakan tunas daun, bunga, telur burung, serangga, dan hewan kecil. '
                'Saat memetik buah di ujung cabang tipis, ekornya melilit erat dahan kokoh sehingga kedua kaki depannya bebas memegang buah.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Binturong memiliki ekor prehensil penuh yang mampu menahan seluruh berat tubuhnya saat bergelantungan di dahan. '
                'Selain itu, sendi pergelangan kaki belakangnya dapat berputar sangat lentur sehingga memungkinkannya menuruni batang pohon dengan posisi kepala menghadap ke bawah secara aman.'
            ),
            # 17. reproduksi_siklus
            (
                'Binturong Sumatera dapat berkembang biak sepanjang tahun tanpa terikat musim tertentu. '
                'Setelah masa kehamilan sekitar 90–92 hari, induk melahirkan 1 hingga 3 ekor anak di lubang pohon yang terlindung. '
                'Anak binturong lahir dengan mata tertutup dan tetap bersama induknya selama beberapa bulan hingga mahir memanjat sendiri.'
            ),
            # 18. predator_ancaman
            (
                'Di tajuk hutan Sumatera, predator alaminya sangat sedikit—terutama macan dahan Sumatera dan ular sanca besar. '
                'Ancaman utama yang menekan populasinya berasal dari manusia: deforestasi cepat di Pulau Sumatera untuk perkebunan dan pemukiman, fragmentasi kanopi hutan, serta perburuan liar untuk daging dan perdagangan satwa peliharaan.'
            ),
            # 19. status_konservasi
            (
                'Pada tingkat spesies (Arctictis binturong), IUCN Red List menetapkan status Rentan atau Vulnerable (VU) dengan tren populasi terus menurun akibat penyusutan hutan Asia Tenggara. '
                'Di Indonesia, binturong dilindungi oleh undang-undang dan keberadaannya di Sumatera sangat bergantung pada kelestarian hutan primer.'
            ),
            # 20. peran_ekosistem
            (
                'Binturong Sumatera adalah penyebar biji vital bagi hutan Sumatera. '
                'Enzim pencernaannya melunakkan kulit luar biji buah ara pencekik (strangler fig) sehingga biji tersebut jauh lebih mudah berkecambah setelah dikeluarkan kembali di lantai hutan.'
            ),
            # 21. fakta_unik
            (
                '• Wangi seperti popcorn mentega: Senyawa kimia alami 2-AP pada urine dan kelenjar aromanya menghasilkan wangi persis seperti popcorn yang baru dimasak.\n'
                "• Pemilik 'tangan kelima': Ekornya yang sangat berotot sanggup menopang seluruh bobot tubuhnya saat bergantung di ranting.\n"
                '• Jago turun pohon kepala di bawah: Pergelangan kakinya lentur sehingga tak perlu turun mundur seperti kucing rumah.\n'
                '• Penumbuh hutan ara: Biji buah ara yang melewati perut binturong memiliki tingkat pertumbuhan jauh lebih tinggi.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Di kebun binatang, Binturong Sumatera memerlukan kandang tinggi bertingkat yang kaya batang pohon, tali tambang tebal, serta rumah tidur di ketinggian agar merasa aman seperti di tajuk hutan Sumatera, disertai variasi buah segar dan protein hewani seimbang.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('binturong_sumatera',))

        riwayat_konservasi_list = [
            ('binturong_sumatera', 1, '1996', 'Lower Risk / Least Concern', 'Risiko Rendah (tingkat spesies)'),
            ('binturong_sumatera', 2, '2008', 'Vulnerable', 'Rentan (tingkat spesies)'),
            ('binturong_sumatera', 3, '2016', 'Vulnerable', 'Rentan (tingkat spesies)'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('binturong_sumatera',))

        referensi_list = [
            (
                'binturong_sumatera', 'Status Konservasi IUCN',
                'IUCN Red List of Threatened Species', None,
                'Arctictis binturong (Binturong)',
                'The IUCN Red List of Threatened Species',
                None, None, None,
                None,
                'https://www.iucnredlist.org/',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, predator_ancaman, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'binturong_sumatera', 'Taksonomi Mamalia',
                'Mammal Diversity Database (ASM)', 2025,
                'Arctictis binturong (Raffles, 1821)',
                'American Society of Mammalogists',
                None, None, None,
                None,
                'https://www.mammaldiversity.org/',
                'Basis Data Taksonomi Ilmiah',
                'klasifikasi_taksonomi, nama_ilmiah',
                '2026-11-20'
            ),
            (
                'binturong_sumatera', 'Daftar Koleksi Lokal',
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
        ]

        cursor.executemany('''
            INSERT INTO referensi_satwa (
                label_ai, kategori_informasi, penulis, tahun, judul_artikel,
                nama_jurnal, volume, nomor, halaman, doi, url,
                jenis_sumber, bagian_yang_didukung, tanggal_akses
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', referensi_list)

        conn.commit()
        print("Data Binturong Sumatera (binturong_sumatera) dan 3 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Binturong Sumatera: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_binturong_sumatera()
