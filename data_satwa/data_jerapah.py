# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_jerapah():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'jerapah',
            'Jerapah',
            'Reticulated Giraffe',
            'Giraffa camelopardalis reticulata',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Artiodactyla | Famili: Giraffidae | Genus: Giraffa | Spesies: Giraffa camelopardalis (Subspesies: Giraffa camelopardalis reticulata)',

            # 6-9: 4 Data ringkasan
            'Padang savana kering, semak berduri, dan hutan terbuka di Afrika Timur (Kenya bagian utara, Ethiopia selatan, dan Somalia).',
            'Herbivora pemakan pucuk daun pohon tinggi, terutama daun akasia, ranting muda, dan bunga.',
            'Endangered (EN) — Terancam Punah pada tingkat subspesies (IUCN Red List, 2018)',
            'Mamalia darat tertinggi di dunia dengan leher sangat panjang, tanduk berlapis kulit (ossicone), dan corak cokelat kemerahan tegas yang dibatasi garis putih seperti jaring.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Jerapah adalah mamalia darat tertinggi di dunia. Tinggi pejantan dewasa dapat mencapai 4,8–5,5 meter dengan berat sekitar 1.100–1.900 kg, sedangkan betina sedikit lebih pendek dan ringan. '
                'Subspesies Jerapah Retikulata sangat mudah dikenali dari pola bulunya: bercak cokelat kemerahan berbentuk poligon besar yang dipisahkan garis putih tipis tegas menyerupai jaring. '
                'Di puncak kepalanya terdapat sepasang tonjolan tulang berlapis kulit dan bulu yang disebut ossicone, serta lidah gelap kebiruan sepanjang sekitar 45–50 cm.'
            ),
            # 11. habitat_persebaran
            (
                'Jerapah Retikulata berasal dari Afrika Timur, terutama di Kenya bagian utara, sebagian Ethiopia selatan, dan Somalia. '
                'Habitat alaminya berupa padang savana kering, lahan semak belukar, dan hutan terbuka yang ditumbuhi pepohonan akasia sebagai sumber pakan utamanya.'
            ),
            # 12. pola_hidup
            (
                'Jerapah hidup dalam kelompok sosial yang longgar dan dinamis (fission-fusion), sehingga anggotanya sering berpindah-pindah dan bergabung kembali tanpa ikatan wilayah yang kaku. '
                'Mereka aktif terutama pada pagi dan sore hari (diurnal) untuk makan di tajuk pohon, dan menghabiskan waktu tidur yang sangat singkat setiap harinya—sering kali hanya berdiri atau berbaring sebentar.'
            ),
            # 13. perilaku_karakter
            (
                'Sehari-hari, sebagian besar waktu jerapah dihabiskan untuk merenggut dedaunan tinggi dan memamah biak (ruminasi). '
                'Meski tampak tenang, jerapah jantan kadang terlibat duel leher ("necking") untuk menentukan dominasi. '
                'Saat merasa terancam predator, jerapah mampu melancarkan tendangan kaki belakang yang sangat mematikan.'
            ),
            # 14. komunikasi_sosial
            (
                'Jerapah sering dianggap pendiam, padahal mereka dapat mengeluarkan dengusan, desisan, hingga senandung berfrekuensi rendah terutama pada malam hari. '
                'Selain suara, jerapah banyak berkomunikasi melalui bahasa tubuh, posisi leher, kontak visual dari jarak jauh, serta penciuman.'
            ),
            # 15. makanan_strategi
            (
                'Jerapah adalah herbivora pemakan daun (browser) yang memanfaatkan tinggi tubuhnya untuk meraih tajuk pohon yang tidak terjangkau herbivora lain. '
                'Menu favoritnya adalah daun dan tunas pohon akasia. Lidahnya yang panjang, lentur, dan kuat bersama bibir tebalnya memungkinkan jerapah memetik daun di antara duri tajam tanpa terluka.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Untuk memompa darah hingga ke otak yang berada lebih dari dua meter di atas jantung, jerapah memiliki jantung berotot sangat kuat dan sistem katup khusus di pembuluh darah leher agar tekanan darah tetap aman saat menunduk minum. '
                'Leher panjangnya ternyata tetap hanya memiliki tujuh ruas tulang leher seperti manusia, hanya saja masing-masing ruasnya berukuran jauh lebih panjang.'
            ),
            # 17. reproduksi_siklus
            (
                'Jerapah tidak memiliki musim kawin khusus dan dapat berkembang biak sepanjang tahun. '
                'Masa kehamilan berlangsung sekitar 14–15 bulan dan induk melahirkan satu ekor anak dalam posisi berdiri. '
                'Bayi jerapah lahir dengan tinggi hampir 1,8–2 meter dan sudah mampu berdiri serta berjalan dalam hitungan jam setelah lahir.'
            ),
            # 18. predator_ancaman
            (
                'Di alam liar Afrika, jerapah dewasa jarang diserang kecuali oleh kawanan singa, sementara anak jerapah lebih rentan terhadap singa, hiena, macan tutul, dan anjing liar Afrika. '
                'Ancaman terbesarnya berasal dari aktivitas manusia: penyempitan serta kerusakan habitat savana, persaingan lahan dengan ternak, dan perburuan liar untuk daging serta bagian tubuhnya.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List (2018) menetapkan subspesies Jerapah Retikulata berstatus Terancam Punah atau Endangered (EN). '
                'Populasinya di alam liar diperkirakan menyusut sekitar 56% dalam tiga generasi terakhir (30 tahun), dengan estimasi sekitar 15.784 individu (sekitar 11.048 dewasa). '
                'Upaya pelestarian difokuskan pada kawasan konservasi berbasis masyarakat dan penghentian perburuan di Afrika Timur.'
            ),
            # 20. peran_ekosistem
            (
                'Dengan memangkas pucuk pepohonan tinggi di savana, jerapah berperan membentuk struktur tajuk pohon, merangsang pertumbuhan tunas baru, sekaligus membantu penyerbukan bunga akasia dan penyebaran biji.'
            ),
            # 21. fakta_unik
            (
                '• Jumlah tulang leher sama dengan manusia: Meski lehernya bisa sepanjang 2 meter, jerapah tetap hanya memiliki 7 ruas tulang leher seperti manusia.\n'
                '• Lidah tahan duri dan sinar matahari: Lidah jerapah berwarna gelap kebiruan untuk melindungi dari paparan sinar UV saat menjulur makan di bawah terik savana.\n'
                '• Pola jaring unik tiap individu: Susunan corak cokelat-putih pada setiap Jerapah Retikulata berbeda layaknya sidik jari.\n'
                '• Tidur paling singkat: Jerapah hanya membutuhkan waktu tidur pulas yang sangat sebentar per hari demi tetap waspada dari predator.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Di kebun binatang, jerapah membutuhkan area terbuka yang lapang dengan tanah datar yang aman bagi kakinya, tempat berteduh tinggi, serta penyajian pakan dedaunan di ketinggian (elevated feeders) agar mereka dapat mengekspresikan kebiasaan merenggut daun secara alami dan terhindar dari perilaku stres berulang.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('jerapah',))

        riwayat_konservasi_list = [
            ('jerapah', 1, '1996', 'Lower Risk / Conservation Dependent', 'Risiko Rendah (tingkat spesies G. camelopardalis)'),
            ('jerapah', 2, '2008', 'Least Concern', 'Risiko Rendah (tingkat spesies G. camelopardalis)'),
            ('jerapah', 3, '2010', 'Least Concern', 'Risiko Rendah (tingkat spesies G. camelopardalis)'),
            ('jerapah', 4, '2016', 'Vulnerable', 'Rentan (tingkat spesies G. camelopardalis)'),
            ('jerapah', 5, '2018', 'Endangered', 'Terancam Kepunahan (subspesies G. c. reticulata)'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('jerapah',))

        referensi_list = [
            (
                'jerapah', 'Status Konservasi IUCN',
                "Muneza, A., Doherty, J. B., Hussein Ali, A., Fennessy, J., Marais, A., O'Connor, D., & Wube, T.", 2018,
                'Giraffa camelopardalis ssp. reticulata',
                'The IUCN Red List of Threatened Species',
                '2018', None, 'e.T88420717A88420720',
                '10.2305/IUCN.UK.2018-2.RLTS.T88420717A88420720.en',
                'https://doi.org/10.2305/IUCN.UK.2018-2.RLTS.T88420717A88420720.en',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, habitat_persebaran, predator_ancaman, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'jerapah', 'Perilaku Harian & Kesejahteraan di Penangkaran',
                'Wark, J., & Cronin, K.', 2024,
                'The behavior patterns of giraffes (Giraffa camelopardalis) housed across 18 US zoos',
                'PeerJ',
                '12', None, 'e18164',
                '10.7717/peerj.18164',
                'https://doi.org/10.7717/peerj.18164',
                'Jurnal Ilmiah Peer-Reviewed',
                'perilaku_karakter, makanan_strategi, kesejahteraan_satwa',
                '2026-11-20'
            ),
            (
                'jerapah', 'Perilaku Tidur Jerapah Retikulata',
                'Takagi, N., Saito, M., Ito, H., Tanaka, M., & Yamanashi, Y.', 2019,
                'Sleep-related behaviors in zoo-housed giraffes (Giraffa camelopardalis reticulata): Basic characteristics and effects of season and parturition',
                'Zoo Biology',
                '38', '6', '490-497',
                '10.1002/zoo.21511',
                'https://doi.org/10.1002/zoo.21511',
                'Jurnal Ilmiah Peer-Reviewed',
                'pola_hidup, fakta_unik, kesejahteraan_satwa',
                '2026-11-20'
            ),
            (
                'jerapah', 'Evaluasi Kesejahteraan Satwa',
                'Razal, C. B., Bryant, J., & Miller, L. J.', 2017,
                'Monitoring the behavioral and adrenal activity of giraffe (Giraffa camelopardalis) to assess welfare during seasonal housing changes',
                'Animal Behavior and Cognition',
                '4', '2', '154-164',
                '10.12966/abc.03.05.2017',
                'https://doi.org/10.12966/abc.03.05.2017',
                'Jurnal Ilmiah Peer-Reviewed',
                'kesejahteraan_satwa',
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
        print("Data Jerapah (jerapah) dan 4 referensi ilmiah berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Jerapah: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_jerapah()