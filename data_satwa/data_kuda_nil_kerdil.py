# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_kuda_nil_kerdil():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'kuda_nil_kerdil',
            'Kuda Nil Kerdil',
            'Pygmy Hippopotamus',
            'Choeropsis liberiensis',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Artiodactyla | Famili: Hippopotamidae | Genus: Choeropsis | Spesies: Choeropsis liberiensis (sinonim: Hexaprotodon liberiensis)',

            # 6-9: 4 Data ringkasan
            'Hutan hujan tropis lebat dan rawa hutan di Afrika Barat (terutama Liberia, Sierra Leone, Guinea, dan Pantai Gading).',
            'Herbivora hutan pemakan pakis, dedaunan lebar, tumbuhan bawah, akar, dan buah jatuh.',
            'Endangered (EN) — Terancam Punah (IUCN Red List)',
            'Kerabat mini kuda nil dengan tinggi setengahnya dan berat kurang dari seperlima kuda nil biasa; berkulit hitam kehijauan licin, mata di sisi kepala, dan jari kaki lebih menyebar.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Kuda Nil Kerdil (Choeropsis liberiensis) adalah kerabat jauh yang jauh lebih mungil dan jauh lebih langka dibandingkan Kuda Nil biasa. '
                'Tinggi bahunya hanya sekitar 75–85 cm, panjang tubuh 1,5–1,75 meter, dan berat dewasa berkisar 180–275 kg—hanya sekitar sepersepuluh bobot Kuda Nil biasa. '
                'Kulitnya licin mengilap berwarna hitam kehijauan hingga cokelat gelap dengan perut lebih pucat, punggungnya melandai ke depan, kepalanya lebih membulat dengan mata terletak di sisi kepala (bukan menonjol di puncak), serta jari-jari kakinya lebih menyebar untuk berjalan di lantai hutan.'
            ),
            # 11. habitat_persebaran
            (
                'Satwa langka ini hanya hidup di kawasan hutan hujan tropis Afrika Barat yang rimbun dan berawa, terutama di Liberia serta kantong-kantong kecil di Sierra Leone, Guinea, dan Pantai Gading. '
                'Berbeda dari Kuda Nil biasa yang menyukai sungai terbuka dan savana, Kuda Nil Kerdil jauh lebih memilih berlindung di dalam hutan hujan lebat yang dekat dengan aliran sungai kecil dan rawa.'
            ),
            # 12. pola_hidup
            (
                'Kuda Nil Kerdil bersifat sangat pemalu, penyendiri (soliter), atau hanya terlihat berpasangan saat musim kawin serta induk bersama anaknya. '
                'Mereka aktif mencari makan pada sore hingga malam hari (nokturnal) menyusuri lorong-lorong semak di dalam hutan, lalu beristirahat di tepi rawa atau kubangan teduh pada siang hari.'
            ),
            # 13. perilaku_karakter
            (
                'Tidak seperti Kuda Nil biasa yang sangat teritorial dan agresif berkelompok di sungai, Kuda Nil Kerdil berwatak jauh lebih tenang dan cenderung langsung menghindar atau bersembunyi di balik semak rapat maupun air dangkal ketika mendeteksi gangguan.'
            ),
            # 14. komunikasi_sosial
            (
                'Karena hidup menyendiri di hutan lebat, Kuda Nil Kerdil jarang bersuara keras dan lebih banyak mengandalkan penandaan aroma di sepanjang jalur jelajahnya—termasuk mengibaskan ekor saat buang kotoran untuk menandai semak dan pohon.'
            ),
            # 15. makanan_strategi
            (
                'Sebagai herbivora penghuni lantai hutan, Kuda Nil Kerdil lebih banyak memakan pakis, dedaunan lebar, tunas semak, tumbuhan air, akar, dan buah-buahan hutan yang jatuh, dibandingkan rumput savana terbuka.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Bentuk tubuhnya yang ramping melandai ke depan memudahkan Kuda Nil Kerdil menerobos semak hutan rapat. '
                'Sama seperti kerabat besarnya, kulitnya yang tipis dan mudah kering mengeluarkan cairan pelindung bening kemerahan yang menjaga kelembapan kulit sekaligus melindunginya dari bakteri dan paparan matahari.'
            ),
            # 17. reproduksi_siklus
            (
                'Kuda Nil Kerdil dapat kawin dan melahirkan baik di darat maupun di air dangkal. Masa kehamilan berlangsung sekitar 6–7 bulan (190–210 hari) dan induk melahirkan satu ekor anak seberat sekitar 4,5–6 kg. '
                'Di alam liar, induk menyembunyikan bayinya di balik semak tepi sungai selama beberapa minggu pertama dan kembali secara berkala untuk menyusuinya.'
            ),
            # 18. predator_ancaman
            (
                'Predator alaminya di hutan Afrika Barat antara lain macan tutul Afrika, ular sanca, dan buaya. '
                'Ancaman paling kritis yang mendorongnya ke ambang kepunahan berasal dari manusia: penebangan hutan hujan Afrika Barat secara masif untuk kayu, pertanian, dan perkebunan, penambangan di sepanjang sungai, serta perburuan liar untuk daging.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List menetapkan Kuda Nil Kerdil (Choeropsis liberiensis) berstatus Terancam Punah atau Endangered (EN) dengan tren populasi terus menurun dan perkiraan populasi liar tersisa hanya sekitar 2.000–2.500 individu dewasa. '
                'Program penangkaran di kebun binatang internasional menjadi cadangan genetik yang sangat penting bagi kelestarian spesies ini.'
            ),
            # 20. peran_ekosistem
            (
                'Sebagai herbivora lantai hutan dan pemakan buah jatuh di hutan hujan Afrika Barat, Kuda Nil Kerdil membantu penyebaran biji pohon hutan serta mempertahankan jalur alami di ekosistem rawa.'
            ),
            # 21. fakta_unik
            (
                '• Jauh lebih langka daripada Kuda Nil biasa: Diperkirakan hanya tersisa sekitar dua ribuan individu dewasa di seluruh hutan Afrika Barat.\n'
                '• Lebih suka hutan daripada sungai lebar: Tubuhnya lebih beradaptasi untuk hidup di daratan hutan yang lembap dibanding berendam sepanjang waktu di sungai besar.\n'
                "• Kulit tetap lembap berkat 'keringat merah': Seperti Kuda Nil biasa, kulitnya mengeluarkan cairan alami pelindung agar tidak pecah-pecah.\n"
                '• Baru dikenal sains modern di abad ke-19: Karena sifatnya sangat pemalu dan tersembunyi di rimba Afrika Barat, keberadaannya baru terdokumentasi jelas bagi ilmu pengetahuan Barat pada tahun 1840-an.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Di kebun binatang, Kuda Nil Kerdil membutuhkan kandang tenang dengan banyak pepohonan teduh, kolam air bersih untuk menjaga kelembapan kulit setiap hari, area daratan bervegetasi untuk bersembunyi, serta pakan dedaunan, sayuran, rumput, dan buah yang bervariasi.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('kuda_nil_kerdil',))

        riwayat_konservasi_list = [
            ('kuda_nil_kerdil', 1, '1986', 'Vulnerable', 'Rentan'),
            ('kuda_nil_kerdil', 2, '1994', 'Vulnerable', 'Rentan'),
            ('kuda_nil_kerdil', 3, '1996', 'Vulnerable', 'Rentan'),
            ('kuda_nil_kerdil', 4, '2006', 'Endangered', 'Terancam Kepunahan'),
            ('kuda_nil_kerdil', 5, '2008', 'Endangered', 'Terancam Kepunahan'),
            ('kuda_nil_kerdil', 6, '2015', 'Endangered', 'Terancam Kepunahan'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('kuda_nil_kerdil',))

        referensi_list = [
            (
                'kuda_nil_kerdil', 'Status Konservasi IUCN',
                'IUCN Red List of Threatened Species', None,
                'Choeropsis liberiensis (Pygmy Hippopotamus)',
                'The IUCN Red List of Threatened Species',
                None, None, None,
                None,
                'https://www.iucnredlist.org/',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, habitat_persebaran, predator_ancaman, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'kuda_nil_kerdil', 'Taksonomi Mamalia',
                'Mammal Diversity Database (ASM)', 2025,
                'Choeropsis liberiensis (Morton, 1849)',
                'American Society of Mammalogists',
                None, None, None,
                None,
                'https://www.mammaldiversity.org/',
                'Basis Data Taksonomi Ilmiah',
                'klasifikasi_taksonomi, nama_ilmiah',
                '2026-11-20'
            ),
            (
                'kuda_nil_kerdil', 'Daftar Koleksi Lokal',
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
        print("Data Kuda Nil Kerdil (kuda_nil_kerdil) dan 3 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Kuda Nil Kerdil: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_kuda_nil_kerdil()
