# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_binturong_kalimantan():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi (sinkron dengan Tabel 3.1 & daftar resmi Ragunan)
            'binturong_kalimantan',
            'Binturong Kalimantan',
            'Binturong (Bornean population)',
            'Arctictis binturong binturong',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Carnivora | Famili: Viverridae | Genus: Arctictis | Spesies: Arctictis binturong (Subspesies: Arctictis binturong binturong)',

            # 6-9: 4 Data ringkasan
            'Tajuk pepohonan hutan hujan tropis primer dan sekunder di Pulau Kalimantan.',
            'Omnivora dominan pemakan buah-buahan hutan (terutama buah ara/Ficus), ditambah daun muda, serangga, dan hewan kecil.',
            'Vulnerable (VU) — Rentan pada tingkat spesies Arctictis binturong (IUCN Red List)',
            'Mamalia pemanjat berbulu hitam lebat kasar dengan jambul telinga, kumis putih panjang, dan ekor panjang kuat yang bisa melilit dahan seperti tangan kelima.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Binturong sering dijuluki "beruang kucing" (bearcat) karena wajahnya menyerupai kucing besar dengan tubuh kekar seperti beruang kecil, padahal sebenarnya masih satu keluarga dengan musang (Viverridae). '
                'Panjang kepala dan tubuhnya sekitar 60–95 cm dengan ekor panjang berotot hampir sepanjang tubuhnya, dan berat badan berkisar 9–20 kg. '
                'Bulunya panjang, tebal, dan kasar berwarna hitam legam (kadang berujung keabu-abuan), dilengkapi kumis putih panjang serta jambul bulu di ujung telinga. '
                'Betina umumnya berukuran sedikit lebih besar dibandingkan jantan.'
            ),
            # 11. habitat_persebaran
            (
                'Secara keseluruhan, spesies binturong tersebar di hutan tropis Asia Selatan dan Asia Tenggara, termasuk Sumatera, Jawa, dan Kalimantan. '
                'Populasi Binturong Kalimantan menghuni tajuk pepohonan tinggi di hutan hujan tropis dataran rendah hingga perbukitan di Pulau Kalimantan.'
            ),
            # 12. pola_hidup
            (
                'Binturong adalah satwa arboreal yang menghabiskan hampir seluruh hidupnya di atas tajuk pohon dan jarang turun ke tanah kecuali untuk berpindah antar-pohon yang berjauhan. '
                'Mereka cenderung hidup menyendiri (soliter) serta aktif terutama pada malam hari dan waktu remang-remang (nokturnal dan krepuskular).'
            ),
            # 13. perilaku_karakter
            (
                'Saat berpindah dari satu cabang ke cabang lain, binturong bergerak perlahan, tenang, dan sangat hati-hati. '
                'Ketika beristirahat di siang hari, mereka sering melingkarkan tubuh di dahan besar atau lubang pohon. '
                'Jika merasa terancam, binturong dapat menggeram, mendesis, dan menggunakan cakar serta giginya untuk membela diri.'
            ),
            # 14. komunikasi_sosial
            (
                'Binturong memiliki kelenjar aroma di dekat pangkal ekornya yang digunakan untuk menandai dahan pohon sebagai penanda wilayah dan komunikasi dengan sesamanya. '
                'Aroma khas dari kelenjar bau dan urinenya sangat mirip dengan wangi popcorn mentega hangat. '
                'Selain aroma, binturong berkomunikasi lewat suara seperti mendengkur saat tenang serta mendesis atau melolong saat waspada.'
            ),
            # 15. makanan_strategi
            (
                'Walaupun termasuk ordo Carnivora, sebagian besar menu makan binturong justru berupa buah-buahan hutan, terutama buah ara (Ficus). '
                'Di luar buah, mereka melengkapi nutrisinya dengan pucuk daun, telur, serangga, burung kecil, hingga mamalia kecil. '
                'Saat makan di ujung ranting tipis, ekornya melilit erat dahan di belakangnya agar kedua kaki depan bebas meraih buah.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Binturong adalah satu dari hanya dua mamalia karnivora di dunia yang memiliki ekor prehensil penuh—mampu mencengkeram dan menahan beban tubuh seperti tangan kelima saat memanjat. '
                'Pergelangan kaki belakangnya juga sangat lentur hingga dapat berputar jauh, sehingga binturong mampu menuruni batang pohon dengan posisi kepala di bawah secara stabil.'
            ),
            # 17. reproduksi_siklus
            (
                'Binturong dapat berkembang biak sepanjang tahun. Masa kehamilannya berlangsung sekitar 90–92 hari dan induk umumnya melahirkan 1 hingga 3 ekor anak (paling sering 2 ekor) di lubang pohon yang terlindung. '
                'Anak binturong lahir dalam kondisi mata tertutup dan diasuh induknya hingga mampu memanjat serta mencari makan sendiri.'
            ),
            # 18. predator_ancaman
            (
                'Karena hidup tinggi di kanopi pohon, predator alami binturong relatif terbatas, antara lain macan dahan dan ular sanca besar. '
                'Ancaman terbesarnya berasal dari aktivitas manusia, yakni deforestasi, penebangan hutan dan konversi menjadi perkebunan, serta perburuan liar untuk daging, obat tradisional, dan perdagangan satwa peliharaan ilegal.'
            ),
            # 19. status_konservasi
            (
                'Pada tingkat spesies (Arctictis binturong), IUCN Red List menetapkan status Rentan atau Vulnerable (VU) dengan tren populasi menurun; subspesies Kalimantan tidak dinilai secara terpisah oleh IUCN. '
                'Di Indonesia, binturong merupakan satwa dilindungi oleh hukum dan pelestariannya sangat bergantung pada keutuhan hutan berkanopi rapat.'
            ),
            # 20. peran_ekosistem
            (
                'Binturong berperan penting sebagai penyebar biji utama di hutan hujan tropis. '
                'Proses pencernaan di dalam saluran cernanya membantu melunakkan kulit keras biji buah ara pencekik (strangler fig), sehingga biji yang keluar bersama kotorannya lebih mudah berkecambah dan menumbuhkan kembali hutan.'
            ),
            # 21. fakta_unik
            (
                '• Berbau seperti popcorn mentega: Aroma khas tersebut berasal dari senyawa alami 2-acetyl-1-pyrroline (2-AP), senyawa yang sama yang menciptakan wangi popcorn saat dipanaskan.\n'
                '• Punya "tangan kelima": Bersama kinkajou dari Amerika, binturong adalah satu-satunya karnivora di dunia yang memiliki ekor prehensil penuh untuk mencengkeram dahan.\n'
                '• Bisa turun pohon kepala di bawah: Sendi pergelangan kakinya sangat fleksibel untuk mencengkeram kulit kayu saat menuruni batang pohon.\n'
                '• Bukan beruang dan bukan kucing: Meski dijuluki bearcat, binturong sebenarnya adalah anggota terbesar dari keluarga musang (Viverridae).'
            ),
            # 22. kesejahteraan_satwa
            (
                'Sebagai penghuni tajuk pohon, binturong di kebun binatang sangat membutuhkan kandang vertikal yang tinggi, lengkap dengan batang pohon melintang, tali tambang besar, dan kotak sarang di tempat tinggi agar tetap aktif memanjat dan merasa aman. '
                'Pakan buah-buahan segar yang bervariasi juga penting untuk menjaga kesehatan pencernaannya.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('binturong_kalimantan',))

        riwayat_konservasi_list = [
            ('binturong_kalimantan', 1, '1996', 'Lower Risk / Least Concern', 'Risiko Rendah (tingkat spesies)'),
            ('binturong_kalimantan', 2, '2008', 'Vulnerable', 'Rentan (tingkat spesies)'),
            ('binturong_kalimantan', 3, '2016', 'Vulnerable', 'Rentan (tingkat spesies)'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('binturong_kalimantan',))

        referensi_list = [
            (
                'binturong_kalimantan', 'Status Konservasi IUCN',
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
                'binturong_kalimantan', 'Daftar Koleksi & Taksonomi Lokal',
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
                'binturong_kalimantan', 'Taksonomi Mamalia',
                'Mammal Diversity Database (ASM)', 2025,
                'Arctictis binturong (Raffles, 1821)',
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
        print("Data Binturong Kalimantan (binturong_kalimantan) dan referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Binturong Kalimantan: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_binturong_kalimantan()