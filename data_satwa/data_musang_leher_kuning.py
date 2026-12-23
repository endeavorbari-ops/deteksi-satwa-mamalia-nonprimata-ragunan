# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_musang_leher_kuning():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'musang_leher_kuning',
            'Musang Leher Kuning',
            'Yellow-throated Marten',
            'Martes flavigula',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Carnivora | Famili: Mustelidae | Genus: Martes | Spesies: Martes flavigula',

            # 6-9: 4 Data ringkasan
            'Hutan tropis, subtropis, hingga hutan pegunungan di Asia Timur, Asia Selatan, dan Asia Tenggara termasuk Sumatera, Jawa, dan Kalimantan.',
            'Omnivora lincah pemakan buah hutan, madu, tawon/serangga, burung, tikus, hingga anak rusa kecil.',
            'Least Concern (LC) — Risiko Rendah (IUCN Red List, 2016)',
            'Anggota keluarga cerpelai bertubuh ramping panjang dengan ekor lebat, kepala dan kaki gelap, serta warna kuning keemasan mencolok di leher hingga dada.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Musang leher kuning (juga dikenal sebagai marten tenggorokan kuning) adalah anggota terbesar dari keluarga cerpelai (Mustelidae) di kawasan Asia tropis. '
                'Panjang kepala dan tubuhnya sekitar 45–65 cm dengan ekor panjang berbulu lebat sekitar 37–45 cm, dan berat badan berkisar 2–5 kg. '
                'Kombinasi warnanya sangat mencolok: bagian kepala, tungkai, dan ekor berwarna cokelat tua hingga hitam, punggung kuning kecokelatan, serta bagian tenggorokan hingga dada berwarna kuning cerah keemasan.'
            ),
            # 11. habitat_persebaran
            (
                'Spesies ini merupakan satu-satunya anggota genus Martes yang menghuni hutan tropis dan subtropis, tersebar sangat luas mulai dari Rusia Timur Jauh, Korea, Tiongkok, Himalaya, hingga Asia Tenggara termasuk Pulau Sumatera, Jawa, dan Kalimantan di Indonesia. '
                'Mereka hidup di berbagai tipe hutan primer, sekunder, hingga hutan pegunungan bervegetasi rapat.'
            ),
            # 12. pola_hidup
            (
                'Berbeda dari kebanyakan musang lain yang aktif di malam hari, musang leher kuning sebagian besar aktif pada siang hari (diurnal) dan sangat lincah baik di lantai hutan maupun di atas dahan pohon. '
                'Mereka kerap terlihat bergerak berpasangan atau dalam kelompok keluarga kecil berisi 2–3 ekor untuk berburu dan menjelajahi wilayah jelajah yang luas.'
            ),
            # 13. perilaku_karakter
            (
                'Satwa ini terkenal sangat enerjik, pemberani, dan lincah. Mereka mampu melompat jauh dari satu dahan pohon ke dahan lain menggunakan ekor panjangnya sebagai penyeimbang. '
                'Saat berburu mangsa yang lebih besar, dua atau tiga individu dapat bekerja sama mengejar dan melumpuhkan mangsanya.'
            ),
            # 14. komunikasi_sosial
            (
                'Musang leher kuning menandai jalur jelajah dan wilayahnya dengan meletakkan kotoran di batang pohon tumbang serta menggosokkan kelenjar bau. '
                'Saat berinteraksi dalam kelompok kecil, mereka berkomunikasi lewat suara dengkuran pendek, kicauan pelan, dan geraman saat merasa terganggu.'
            ),
            # 15. makanan_strategi
            (
                'Musang leher kuning adalah omnivora yang sangat fleksibel menyesuaikan ketersediaan pakan musiman. '
                'Makanannya mencakup aneka buah hutan, nektar, serangga (termasuk sarang tawon, lebah, dan lilin lebah), burung, kadal, bajing, tikus, hingga sesekali memburu satwa berkuku kecil seperti kancil atau anak kijang.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Tubuhnya yang panjang dan sangat lentur, cakar semi-retraktil yang tajam, serta ekor panjang yang bekerja seperti kemudi membuatnya tangkas memanjat pohon sekaligus berlari cepat di tanah. '
                'Kemampuan memakan berbagai sumber makanan—dari buah dan madu hingga daging—membantunya bertahan di iklim tropis maupun hutan dingin pegunungan.'
            ),
            # 17. reproduksi_siklus
            (
                'Musang leher kuning umumnya berkembang biak satu hingga dua kali setahun dengan masa kehamilan total panjang akibat jeda penanaman embrio (sekitar 220–290 hari). '
                'Induk biasanya melahirkan 2–3 ekor anak di dalam lubang pohon atau celah batu yang aman, lalu mengasuhnya hingga cukup lincah ikut berburu.'
            ),
            # 18. predator_ancaman
            (
                'Karena sifatnya yang lincah dan pemberani, satwa dewasa memiliki sedikit predator alami (terutama burung pemangsa besar atau kucing besar hutan). '
                'Ancaman utamanya adalah penyusutan serta fragmentasi hutan akibat alih fungsi lahan dan penebangan, serta perburuan liar di sebagian wilayah sebarannya.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List (2016) menetapkan Musang Leher Kuning berstatus Risiko Rendah atau Least Concern (LC) karena wilayah sebarannya yang sangat luas di Asia dan keberadaannya di banyak kawasan lindung, meski kualitas habitat hutannya tetap mengalami penurunan di sejumlah daerah.'
            ),
            # 20. peran_ekosistem
            (
                'Sebagai predator tingkat menengah hingga puncak di hutan tempat karnivora besar tidak ada, musang leher kuning mengendalikan populasi hewan pengerat dan serangga. '
                'Kebiasaannya memakan buah-buahan hutan juga menjadikannya penyebar biji yang membantu regenerasi pepohonan hutan.'
            ),
            # 21. fakta_unik
            (
                '• Pemburu sarang tawon: Penelitian pola makan di alam liar menemukan musang leher kuning rutin memangsa tawon (Vespa spp.), lebah, dan lilin lebah tanpa gentar.\n'
                '• Berburu secara tim: Tidak seperti banyak karnivora kecil yang menyendiri, mereka sering berburu bersama dalam kelompok kecil 2–3 ekor.\n'
                '• Aktif di siang hari: Saat banyak jenis musang tidur di siang bolong, musang leher kuning justru paling sibuk menjelajah hutan.\n'
                '• Kerabat cerpelai, bukan musang sejati: Meski di Indonesia disebut musang, secara ilmiah ia masuk famili Mustelidae (kerabat berang-berang dan cerpelai).'
            ),
            # 22. kesejahteraan_satwa
            (
                'Karena sangat aktif, cerdas, dan gemar memanjat di siang hari, musang leher kuning membutuhkan kandang luas bertingkat dengan banyak cabang pohon, tali panjatan, kotak persembunyian di ketinggian, serta pengayaan pakan tersembunyi (buah dan protein hewani seimbang) agar tetap terstimulasi.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('musang_leher_kuning',))

        riwayat_konservasi_list = [
            ('musang_leher_kuning', 1, '1996', 'Lower Risk / Least Concern', 'Risiko Rendah'),
            ('musang_leher_kuning', 2, '2008', 'Least Concern', 'Risiko Rendah'),
            ('musang_leher_kuning', 3, '2016', 'Least Concern', 'Risiko Rendah'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('musang_leher_kuning',))

        referensi_list = [
            (
                'musang_leher_kuning', 'Status Konservasi IUCN',
                'Chutipong, W., et al.', 2016,
                'Martes flavigula',
                'The IUCN Red List of Threatened Species',
                '2016', None, 'e.T41649A45212973',
                '10.2305/IUCN.UK.2016-1.RLTS.T41649A45212973.en',
                'https://doi.org/10.2305/IUCN.UK.2016-1.RLTS.T41649A45212973.en',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, habitat_persebaran, predator_ancaman, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'musang_leher_kuning', 'Pola Makan & Ekologi',
                'Choi, M. B., et al.', 2015,
                'Composition of the insect diet in feces of yellow-throated marten (Martes flavigula) in Jirisan National Park, South Korea',
                'Journal of Ecology and Environment',
                '38', '3', '389-395',
                '10.5141/ecoenv.2015.041',
                'https://doi.org/10.5141/ecoenv.2015.041',
                'Jurnal Ilmiah Peer-Reviewed',
                'makanan_strategi, komunikasi_sosial, peran_ekosistem, fakta_unik',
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
        print("Data Musang Leher Kuning (musang_leher_kuning) dan 2 referensi ilmiah berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Musang Leher Kuning: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_musang_leher_kuning()