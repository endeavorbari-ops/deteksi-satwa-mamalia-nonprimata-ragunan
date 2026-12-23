# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_anoa():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'anoa_dataran',
            'Anoa Dataran',
            'Lowland Anoa',
            'Bubalus depressicornis',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Artiodactyla | Famili: Bovidae | Genus: Bubalus | Spesies: Bubalus depressicornis',

            # 6-9: 4 Data ringkasan (tampil di halaman awal)
            'Hutan hujan tropis dataran rendah, hutan sekunder, dan area rawa di Pulau Sulawesi serta Buton, Indonesia.',
            'Herbivora pemakan daun, batang muda, pakis, rumput, dan buah-buahan hutan.',
            'Endangered (EN) — Terancam Punah (IUCN Red List, 2016)',
            'Kerbau kerdil berwarna gelap dengan rambut pendek jarang, tanduk lurus ke belakang, dan corak putih khas di bagian kaki bawah.',

            # 10-22: 13 Data ensiklopedia (ramah pengunjung)
            # 10. ciri_fisik
            (
                'Anoa dataran sering dijuluki "kerbau kerdil" karena bentuk tubuhnya mirip kerbau tetapi berukuran jauh lebih kecil. '
                'Tinggi bahunya berkisar 75–100 cm dengan berat badan sekitar 80–100 kg di alam liar dan dapat mencapai 150–300 kg. '
                'Tubuhnya berwarna cokelat tua hingga hitam dengan rambut pendek yang semakin jarang saat dewasa. '
                'Ciri paling mudah dikenali adalah sepasang tanduk lurus yang mengarah ke belakang serta warna putih di bawah lutut kakinya.'
            ),
            # 11. habitat_persebaran
            (
                'Satwa ini merupakan hewan endemik Indonesia yang hanya ditemukan secara alami di Pulau Sulawesi dan Pulau Buton. '
                'Anoa dataran menyukai hutan hujan tropis dataran rendah, hutan sekunder yang rimbun, tepi sungai, dan area rawa yang menyediakan banyak tumbuhan pakan serta sumber air.'
            ),
            # 12. pola_hidup
            (
                'Di alam liar, anoa dataran lebih sering hidup menyendiri (soliter) di dalam hutan yang rapat. '
                'Terkadang satwa ini terlihat berpasangan, terutama saat musim kawin atau ketika induk sedang mengasuh anaknya.'
            ),
            # 13. perilaku_karakter
            (
                'Anoa dataran dikenal pemalu, waspada, dan cenderung menjauh saat mendeteksi kehadiran manusia. '
                'Sehari-hari, waktunya banyak dihabiskan untuk menjelajahi lantai hutan guna mencari pucuk daun muda, pakis, dan buah yang jatuh dari pohon.'
            ),
            # 14. komunikasi_sosial
            (
                'Karena sifatnya yang penyendiri, interaksi sosial anoa dataran umumnya terpusat pada hubungan induk dengan anak serta saat musim kawin. '
                'Sinyal tubuh dan kehadiran di wilayah hutan membantu mereka menjaga jarak agar tidak saling bertabrakan wilayah.'
            ),
            # 15. makanan_strategi
            (
                'Sebagai herbivora pemamah biak, anoa dataran memiliki menu makan yang sangat beragam. '
                'Di habitat aslinya di Sulawesi, anoa tercatat memakan sedikitnya 55 jenis tumbuhan hutan—terutama daun dan batang muda (sekitar 78%) seperti tumbuhan dikotil dan pakis, serta buah-buahan hutan (sekitar 22%) seperti buah ara (Ficus) dan kedawung hutan.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Tubuhnya yang ringkas dan tanduknya yang mengarah lurus ke belakang memudahkan anoa menerobos semak belukar dan pepohonan rapat di hutan tropis Sulawesi. '
                'Kemampuannya memakan puluhan jenis daun, pakis, dan buah juga membantunya bertahan di lingkungan hutan yang beragam.'
            ),
            # 17. reproduksi_siklus
            (
                'Anoa dataran mulai siap berkembang biak pada usia sekitar 2–3 tahun. '
                'Masa kehamilannya berlangsung sekitar 276–315 hari dan induk umumnya hanya melahirkan satu ekor anak dalam satu kali kelahiran.'
            ),
            # 18. predator_ancaman
            (
                'Di Sulawesi, anoa dataran dewasa tidak memiliki predator mamalia buas alami. '
                'Ancaman terbesarnya justru datang dari manusia, seperti perburuan liar untuk diambil dagingnya, pemasangan jerat di hutan, serta menyusut dan terpecahnya habitat akibat pembukaan lahan dan penebangan pohon.'
            ),
            # 19. status_konservasi
            (
                'Menurut IUCN Red List (2016), Anoa Dataran berstatus Terancam Punah atau Endangered (EN) dengan tren populasi yang terus menurun. '
                'Jumlah individu dewasanya di alam liar diperkirakan kurang dari 2.500 ekor. '
                'Di Indonesia, anoa dilindungi penuh oleh hukum dan dilestarikan melalui kawasan konservasi di Sulawesi serta program penangkaran.'
            ),
            # 20. peran_ekosistem
            (
                'Anoa dataran berperan penting menjaga keseimbangan lantai hutan dengan memangkas pertumbuhan semak dan tumbuhan bawah. '
                'Selain itu, buah-buahan hutan yang dimakannya membantu menyebarkan biji pohon seperti beringin/ara (Ficus) sehingga mendukung pertumbuhan kembali hutan tropis Sulawesi.'
            ),
            # 21. fakta_unik
            (
                '• Hanya ada di Indonesia: Anoa dataran tidak hidup secara alami di negara lain mana pun selain Pulau Sulawesi dan Buton.\n'
                '• Kerabat dekat kerbau versi mini: Meski ukurannya jauh lebih mungil, anoa masih satu marga dengan kerbau air.\n'
                '• Berbeda dari anoa pegunungan: Penelitian genetika membuktikan anoa dataran dan anoa pegunungan adalah dua spesies yang benar-benar terpisah.\n'
                '• Penjelajah kuliner hutan: Dalam satu kawasan suaka margasatwa saja, anoa tercatat memakan 55 jenis tumbuhan berbeda.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Agar tetap sehat dan nyaman, anoa membutuhkan lingkungan yang teduh dengan pepohonan atau tempat berteduh dari terik matahari, akses air bersih untuk minum dan mendinginkan tubuh, serta pakan hijauan dan buah yang bervariasi. '
                'Karena sifat alaminya yang suka menyendiri, ruang yang tenang dan pengaturan jumlah individu dalam satu kandang sangat penting untuk mencegah stres maupun perkelahian.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('anoa_dataran',))

        riwayat_konservasi_list = [
            ('anoa_dataran', 1, '1986', 'Endangered', 'Terancam Kepunahan'),
            ('anoa_dataran', 2, '1988', 'Endangered', 'Terancam Kepunahan'),
            ('anoa_dataran', 3, '1990', 'Endangered', 'Terancam Kepunahan'),
            ('anoa_dataran', 4, '1994', 'Endangered', 'Terancam Kepunahan'),
            ('anoa_dataran', 5, '1996', 'Endangered', 'Terancam Kepunahan'),
            ('anoa_dataran', 6, '2000', 'Endangered', 'Terancam Kepunahan'),
            ('anoa_dataran', 7, '2008', 'Endangered', 'Terancam Kepunahan'),
            ('anoa_dataran', 8, '2016', 'Endangered', 'Terancam Kepunahan'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('anoa_dataran',))

        referensi_list = [
            (
                'anoa_dataran', 'Status Konservasi IUCN',
                'Burton, J., Wheeler, P., & Mustari, A.', 2016,
                'Bubalus depressicornis',
                'The IUCN Red List of Threatened Species',
                '2016', None, 'e.T3126A46364222',
                '10.2305/IUCN.UK.2016-2.RLTS.T3126A46364222.en',
                'https://doi.org/10.2305/IUCN.UK.2016-2.RLTS.T3126A46364222.en',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, predator_ancaman, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'anoa_dataran', 'Taksonomi, Persebaran & Konservasi',
                'Burton, J. A., Hedges, S., & Mustari, A. H.', 2005,
                'The taxonomic status, distribution and conservation of the lowland anoa Bubalus depressicornis and mountain anoa Bubalus quarlesi',
                'Mammal Review',
                '35', '1', '25-50',
                '10.1111/j.1365-2907.2005.00048.x',
                'https://doi.org/10.1111/j.1365-2907.2005.00048.x',
                'Jurnal Ilmiah Peer-Reviewed',
                'habitat_persebaran, pola_hidup, perilaku_karakter, predator_ancaman, status_konservasi, fakta_unik',
                '2026-11-20'
            ),
            (
                'anoa_dataran', 'Pakan, Perilaku Makan & Peran Ekosistem',
                'Mustari, A. H.', 2025,
                'Food Plants and Feeding Behaviour of Lowland Anoa (Bubalus depressicornis Smith, 1827) in Tanjung Peropa Wildlife Reserve, Southeast Sulawesi',
                'Journal of Tropical Biodiversity and Biotechnology',
                '10', '4', 'jtbb19682',
                '10.22146/jtbb.19682',
                'https://doi.org/10.22146/jtbb.19682',
                'Jurnal Ilmiah Peer-Reviewed',
                'ciri_fisik, habitat_persebaran, makanan_strategi, peran_ekosistem, fakta_unik, kesejahteraan_satwa',
                '2026-11-20'
            ),
            (
                'anoa_dataran', 'Genetika & Pemisahan Spesies',
                'Priyono, D. S., Solihin, D. D., Farajallah, A., & Purwantara, B.', 2022,
                'Genetic diversity of the endangered endemic Anoa (Bubalus spp): Implication for conservation',
                'HAYATI Journal of Biosciences',
                '29', '5', '586-596',
                None,
                None,
                'Jurnal Ilmiah Peer-Reviewed',
                'status_konservasi, fakta_unik',
                '2026-11-20'
            ),
            (
                'anoa_dataran', 'Observasi Papan Informasi Lapangan',
                'Taman Margasatwa Ragunan', 2026,
                'Papan Informasi Kandang Anoa Dataran (Lowland Anoa)',
                'Dokumentasi Lapangan Taman Margasatwa Ragunan',
                None, None, None,
                None, None,
                'Institusi Konservasi Lokal (Observasi Lapangan)',
                'ciri_fisik, reproduksi_siklus',
                '2026-10-22'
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
        print("Data Anoa Dataran (anoa_dataran) dan 5 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Anoa Dataran: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_anoa()