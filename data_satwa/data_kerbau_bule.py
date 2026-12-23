# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_kerbau_bule():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'kerbau_bule',
            'Kerbau Bule',
            'Albino Water Buffalo (White Swamp Buffalo)',
            'Bubalus bubalis',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Artiodactyla | Famili: Bovidae | Genus: Bubalus | Spesies: Bubalus bubalis (ras domestik/varian albinoid)',

            # 6-9: 4 Data ringkasan
            'Lahan basah, rawa, padang rumput lembap, dan lingkungan pemeliharaan manusia di Asia Tenggara, khususnya bernilai budaya tinggi di Jawa dan Toraja, Indonesia.',
            'Herbivora pemamah biak pemakan rumput hijau, tanaman air, jerami, dan dedaunan.',
            'Not Evaluated (NE) — Satwa Domestik (Tidak dinilai dalam IUCN Red List)',
            'Kerbau air domestik bertubuh kekar besar dengan kulit berwarna merah muda pucat, rambut jarang putih kekuningan, serta sepasang tanduk lebar melengkung ke belakang.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Kerbau Bule merupakan varian genetik berpigmen terang (leusistik/albinoid) dari kerbau air domestik tipe rawa (Bubalus bubalis). '
                'Tinggi bahunya sekitar 1,3–1,5 meter dengan berat dewasa umumnya 400–800 kg. '
                'Berbeda dari kerbau biasa yang berkulit abu-abu gelap hingga hitam, kulit Kerbau Bule berwarna merah muda kemerahan dengan rambut tipis berwarna putih atau pirang pucat, kuku berwarna terang, serta sepasang tanduk tebal pipih yang melengkung lebar ke samping dan belakang.'
            ),
            # 11. habitat_persebaran
            (
                'Sebagai satwa domestik, kerbau air tersebar luas di Asia Selatan dan Asia Tenggara. '
                'Di Indonesia, Kerbau Bule sangat terkenal dan memiliki kedudukan budaya yang istimewa, terutama di Keraton Kasunanan Surakarta (Solo, Jawa Tengah) yang dikenal sebagai Kyai Slamet, serta di Tana Toraja (Sulawesi Selatan) dengan kerbau belang/putihnya (Tedong Bonga). '
                'Mereka menyukai area lembap berumput hijau yang memiliki kolam atau kubangan lumpur.'
            ),
            # 12. pola_hidup
            (
                'Kerbau Bule adalah hewan sosial yang tenang dan senang hidup berkelompok dalam kawanan. '
                'Mereka aktif merumput pada pagi dan sore hari saat cuaca masih sejuk, lalu menghabiskan siang hari yang terik dengan berendam lama di dalam air atau kubangan lumpur.'
            ),
            # 13. perilaku_karakter
            (
                'Secara umum Kerbau Bule memiliki sifat kalem, jinak terhadap perawat yang dikenalnya, dan sangat menikmati suasana berendam. '
                'Meski tampak lamban, kerbau memiliki insting melindungi kawanan dan anaknya dengan baik bila merasa terganggu.'
            ),
            # 14. komunikasi_sosial
            (
                'Kerbau berkomunikasi di dalam kelompok melalui suara dengusan berat, lenguhan pelan antara induk dan anak, serta bahasa tubuh seperti posisi kepala dan tanduk saat mengatur urutan dominasi.'
            ),
            # 15. makanan_strategi
            (
                'Sebagai ruminansia (hewan pemamah biak) berlambung empat ruang, Kerbau Bule sangat efisien mencerna rumput berserat kasar, tumbuhan rawa, jerami, dan dedaunan. '
                'Setelah merumput, mereka beristirahat di tempat teduh sambil mengunyah kembali makanannya agar nutrisi terserap maksimal.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Kerbau air memiliki kelenjar keringat jauh lebih sedikit dibandingkan sapi, sehingga kebiasaannya berkubang di lumpur dan air merupakan adaptasi vital untuk menurunkan suhu tubuh sekaligus melapisi kulit merah mudanya yang sensitif dari sengatan matahari dan gigitan serangga. '
                'Kuku kakinya yang lebar dan lentur mencegahnya terperosok saat berjalan di lumpur dalam.'
            ),
            # 17. reproduksi_siklus
            (
                'Kerbau betina mencapai dewasa kelamin sekitar usia 2–3 tahun. '
                'Masa kehamilan berlangsung sekitar 10–11 bulan (sekitar 300–330 hari) dan induk melahirkan satu ekor anak. '
                'Anak kerbau menyusu pada induknya selama beberapa bulan hingga mampu mengonsumsi rumput sepenuhnya.'
            ),
            # 18. predator_ancaman
            (
                'Karena merupakan satwa domestik yang dipelihara manusia, Kerbau Bule tidak menghadapi tekanan predator liar. '
                'Tantangan utamanya adalah menjaga kesehatan kulitnya yang minim pigmen agar tidak terbakar matahari, pencegahan penyakit ternak, serta pelestarian keragaman genetik kerbau lokal Indonesia.'
            ),
            # 19. status_konservasi
            (
                'Sebagai satwa domestik (Bubalus bubalis), Kerbau Bule berstatus Not Evaluated (NE) atau tidak dinilai dalam daftar ancaman kepunahan IUCN Red List (berbeda dengan kerabat liarnya, Kerbau Air Liar Bubalus arnee, yang berstatus Endangered). '
                'Meski demikian, Kerbau Bule memiliki nilai pelestarian plasma nutfah dan warisan budaya Nusantara yang sangat tinggi.'
            ),
            # 20. peran_ekosistem
            (
                'Di lingkungan lahan basah dan pertanian tradisional, kerbau membantu mengolah lahan berlumpur, menyuburkan tanah melalui kotoran organiknya, dan mengendalikan pertumbuhan gulma rumput liar.'
            ),
            # 21. fakta_unik
            (
                '• Ikon budaya Nusantara: Di Keraton Surakarta, kawanan Kerbau Bule keturunan Kyai Slamet dipercaya sebagai pusaka hidup dan selalu memimpin kirab malam 1 Suro.\n'
                '• Sensitif terhadap terik matahari: Karena kulitnya miskin pigmen gelap (melanin), Kerbau Bule lebih cepat kepanasan dan sangat menyukai tempat teduh serta kubangan lumpur.\n'
                "• Lumpur sebagai 'tabir surya' alami: Lapisan lumpur yang mengering di tubuhnya melindungi kulit merah mudanya dari sinar UV dan gigitan lalat.\n"
                '• Berbeda dari kerbau liar: Kerbau Bule adalah ras domestik Bubalus bubalis, bukan kerbau liar Bubalus arnee.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Karena kulitnya sangat peka terhadap sinar matahari langsung, Kerbau Bule di kebun binatang wajib memiliki banyak naungan teduh, kolam air atau kubangan lumpur bersih untuk mendinginkan badan, alas kandang yang nyaman, serta pakan rumput segar dan mineral yang cukup.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('kerbau_bule',))

        riwayat_konservasi_list = [
            ('kerbau_bule', 1, 'Saat ini', 'Not Evaluated (NE)', 'Satwa Domestik (Tidak Dinilai IUCN)'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('kerbau_bule',))

        referensi_list = [
            (
                'kerbau_bule', 'Status Taksonomi Domestik IUCN',
                'IUCN Red List of Threatened Species', None,
                'Status Domestik Bubalus bubalis (Not Evaluated — tidak disamakan dengan Bubalus arnee)',
                'The IUCN Red List of Threatened Species',
                None, None, None,
                None,
                'https://www.iucnredlist.org/',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, fakta_unik, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'kerbau_bule', 'Taksonomi Mamalia',
                'Mammal Diversity Database (ASM)', 2025,
                'Bubalus bubalis (Linnaeus, 1758)',
                'American Society of Mammalogists',
                None, None, None,
                None,
                'https://www.mammaldiversity.org/',
                'Basis Data Taksonomi Ilmiah',
                'klasifikasi_taksonomi, nama_ilmiah',
                '2026-11-20'
            ),
            (
                'kerbau_bule', 'Daftar Koleksi Lokal',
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
        print("Data Kerbau Bule (kerbau_bule) dan 3 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Kerbau Bule: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_kerbau_bule()
