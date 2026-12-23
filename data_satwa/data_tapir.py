# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_tapir():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'tapir',
            'Tapir Sumatera',
            'Malayan Tapir',
            'Tapirus indicus',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Perissodactyla | Famili: Tapiridae | Genus: Tapirus | Spesies: Tapirus indicus',

            # 6-9: 4 Data ringkasan
            'Hutan hujan tropis dan lahan basah di Pulau Sumatera, Semenanjung Malaysia, Thailand, dan Myanmar.',
            'Herbivora pemilih yang memakan ratusan jenis daun muda, anakan pohon, semak, dan buah-buahan hutan.',
            'Endangered (EN) — Terancam Punah (IUCN Red List, 2016)',
            'Satu-satunya tapir dengan warna tubuh hitam-putih kontras seperti memakai pelana putih, ujung telinga putih, dan belalai pendek yang lentur.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Tapir Sumatera adalah jenis tapir terbesar di dunia dan satu-satunya yang memiliki warna hitam-putih kontras: kepala, bahu, dan keempat kakinya hitam, sementara bagian punggung hingga bokong berwarna putih terang seperti pelana. '
                'Panjang tubuhnya berkisar 1,8–2,4 meter, tinggi 90–107 cm, dan berat badan 250–320 kg. '
                'Ujung telinganya berwarna putih, dan bibir atasnya menyatu dengan hidung membentuk belalai pendek yang lentur. '
                'Uniknya, bayi tapir lahir berwarna cokelat gelap dengan garis serta bintik putih untuk menyamarkan diri di lantai hutan sebelum berubah menjadi hitam-putih saat besar.'
            ),
            # 11. habitat_persebaran
            (
                'Tapir Sumatera adalah satu-satunya spesies tapir yang hidup di benua Asia. '
                'Persebarannya meliputi Pulau Sumatera (Indonesia), Semenanjung Malaysia, Thailand selatan, dan Myanmar selatan. '
                'Habitat utamanya berupa hutan hujan tropis primer dan sekunder, semak rimbun, serta lahan basah dekat sumber air.'
            ),
            # 12. pola_hidup
            (
                'Tapir lebih suka hidup menyendiri (soliter), kecuali induk bersama anaknya atau pasangan saat musim kawin. '
                'Satwa ini aktif terutama pada malam hari (nokturnal); pengamatan kamera jebak di Taman Nasional Way Kambas mencatat tapir mulai aktif sejak pukul 17.00 hingga 06.00 pagi, dengan puncak aktivitas sekitar pukul 19.00–20.00 WIB.'
            ),
            # 13. perilaku_karakter
            (
                'Tapir bersifat pemalu dan tenang. '
                'Di siang hari yang panas, mereka biasanya beristirahat di tempat teduh atau berendam di air, lalu baru giat menjelajah dan mencari makan setelah senja. '
                'Induk tapir dikenal sangat telaten menjaga, menyusui, dan mendampingi anaknya—perilaku pengasuhan ini juga telah diamati langsung pada tapir di Taman Margasatwa Ragunan.'
            ),
            # 14. komunikasi_sosial
            (
                'Karena hidup menyendiri, kedekatan sosial paling erat terlihat antara induk dan anaknya. '
                'Kehangatan interaksi induk-anak serta kenyamanan tapir dalam merespons lingkungan sangat dipengaruhi oleh pengalaman induk dan ketenangan suasana di sekitarnya.'
            ),
            # 15. makanan_strategi
            (
                'Tapir adalah herbivora yang sangat pemilih terhadap pucuk segar. '
                'Sebuah penelitian mencatat tapir memakan hingga 217 jenis tumbuhan berbeda, dan lebih dari 90% di antaranya berupa anakan pohon dan semak. '
                'Untuk meraih daun muda yang tinggi, tapir punya trik khusus: membengkokkan atau merobohkan anakan pohon setinggi lebih dari 1,6 meter memakai tubuhnya, lalu memetik daunnya menggunakan belalai pendek yang lentur.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Belalai pendek yang peka bau dan sangat lentur memudahkan tapir memilih pucuk daun terbaik di kegelapan hutan. '
                'Kebiasaan aktif di malam hari juga menjadi cara alami tapir menghindari suhu siang yang panas di hutan tropis.'
            ),
            # 17. reproduksi_siklus
            (
                'Tapir berkembang biak dengan laju yang cukup lambat. '
                'Masa kehamilannya sangat panjang, berkisar 11–13 bulan (sekitar 390–395 hari), dan induk biasanya hanya melahirkan satu ekor anak setiap dua tahun sekali.'
            ),
            # 18. predator_ancaman
            (
                'Ancaman terbesar bagi Tapir Sumatera berasal dari ulah manusia. '
                'Alih fungsi hutan hujan tropis menjadi perkebunan kelapa sawit dan lahan pertanian terus mempersempit ruang hidupnya. '
                'Selain itu, tapir sering menjadi korban jerat pemburu liar maupun tertabrak kendaraan saat menyeberangi jalan raya yang membelah kawasan hutan.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List (2016) menetapkan Tapir Sumatera berstatus Terancam Punah atau Endangered (EN) dengan tren populasi yang terus menurun. '
                'Dalam tiga generasi terakhir (36 tahun), populasinya diperkirakan menyusut lebih dari 50% akibat kerusakan hutan. '
                'Upaya penyelamatannya meliputi perlindungan hukum, penjagaan koridor hutan, pencegahan tabrakan di jalan raya, serta perawatan konservasi di kebun binatang.'
            ),
            # 20. peran_ekosistem
            (
                "Tapir Sumatera sering disebut sebagai 'tukang kebun hutan'. "
                'Dengan memakan ratusan jenis anakan pohon, semak, dan buah sambil menjelajahi hutan, tapir membantu mengendalikan pertumbuhan semak dan menyebarkan biji-biji pohon baru di sepanjang jalurnya.'
            ),
            # 21. fakta_unik
            (
                '• Pemakan lebih dari 200 jenis tumbuhan: Penelitian mencatat tapir mengonsumsi 217 jenis tumbuhan hutan, terutama anakan pohon dan semak.\n'
                '• Jago merobohkan pohon muda: Tapir bisa membengkokkan anakan pohon setinggi lebih dari 1,6 meter demi memakan pucuk daunnya.\n'
                '• Paling aktif selepas magrib: Rekaman kamera jebak di Way Kambas menunjukkan jam paling sibuk tapir adalah pukul 19.00–20.00 WIB.\n'
                '• Jadi objek riset langsung di Ragunan: Perilaku pengasuhan induk dan kesejahteraan tapir telah diteliti secara ilmiah langsung di Taman Margasatwa Ragunan.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Agar tetap sehat dan tidak stres di kebun binatang, tapir membutuhkan kandang yang cukup luas, tempat teduh, kolam air untuk mendinginkan tubuh, pakan dedaunan serta buah bernutrisi, dan suasana yang tidak terlalu bising oleh keramaian pengunjung—terutama saat induk sedang mengasuh anaknya.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('tapir',))

        riwayat_konservasi_list = [
            ('tapir', 1, '1986', 'Endangered', 'Terancam Kepunahan'),
            ('tapir', 2, '1994', 'Endangered', 'Terancam Kepunahan'),
            ('tapir', 3, '1996', 'Vulnerable', 'Rentan'),
            ('tapir', 4, '2002', 'Vulnerable', 'Rentan'),
            ('tapir', 5, '2008', 'Endangered', 'Terancam Kepunahan'),
            ('tapir', 6, '2016', 'Endangered', 'Terancam Kepunahan'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('tapir',))

        referensi_list = [
            (
                'tapir', 'Status Konservasi IUCN & Reproduksi',
                'Traeholt, C., Novarino, W., bin Saaban, S., Shwe, N. M., Lynam, A., Zainuddin, Z., Simpson, B., & bin Mohd, S.', 2016,
                'Tapirus indicus',
                'The IUCN Red List of Threatened Species',
                '2016', None, 'e.T21472A45173636',
                '10.2305/IUCN.UK.2016-1.RLTS.T21472A45173636.en',
                'https://doi.org/10.2305/IUCN.UK.2016-1.RLTS.T21472A45173636.en',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'habitat_persebaran, pola_hidup, reproduksi_siklus, predator_ancaman, status_konservasi, ringkasan_status, peran_ekosistem',
                '2026-11-20'
            ),
            (
                'tapir', 'Perilaku Maternal & Kesejahteraan di Ragunan',
                'Sjahfirdi, L., & Ananda, S. D.', 2023,
                'Perilaku Maternal dan Kesejahteraan Tapir Asia (Tapirus indicus) di Taman Margasatwa Ragunan',
                'Jurnal Al-Azhar Indonesia Seri Sains dan Teknologi',
                '8', '2', None,
                '10.36722/sst.v8i2.1655',
                'https://doi.org/10.36722/sst.v8i2.1655',
                'Jurnal Ilmiah Peer-Reviewed',
                'perilaku_karakter, komunikasi_sosial, reproduksi_siklus, status_konservasi, fakta_unik, kesejahteraan_satwa',
                '2026-11-20'
            ),
            (
                'tapir', 'Perilaku Sosial, Reproduksi & Penangkaran',
                'Arumugam, K. A., Mohd Top, M., Wan Ibrahim, W. N., Buesching, C. D., & Annavi, G.', 2020,
                'Social and Reproductive Behavior of Captive Malayan Tapirs (Tapirus indicus): Interactions with Maternal Experience and Environmental Conditions',
                'Scientific Reports',
                '10', None, '4117',
                '10.1038/s41598-020-60429-0',
                'https://doi.org/10.1038/s41598-020-60429-0',
                'Jurnal Ilmiah Peer-Reviewed',
                'pola_hidup, perilaku_karakter, komunikasi_sosial, reproduksi_siklus, kesejahteraan_satwa',
                '2026-11-20'
            ),
            (
                'tapir', 'Pola Aktivitas Nokturnal (Way Kambas)',
                'Anggita, D., Master, J., Umar, S., Nurcahyani, N., & Ichan', 2025,
                'Analisis Kelimpahan dan Pola Aktivitas Tapir (Tapirus indicus) Berdasarkan Data Kamera Jebak di Taman Nasional Way Kambas',
                'Jurnal Biologi Indonesia',
                '21', '1', '65-70',
                '10.47349/jbi/21012025/65',
                'https://doi.org/10.47349/jbi/21012025/65',
                'Jurnal Ilmiah Peer-Reviewed',
                'habitat_persebaran, pola_hidup, perilaku_karakter, kemampuan_adaptasi, fakta_unik',
                '2026-11-20'
            ),
            (
                'tapir', 'Pakan & Strategi Mencari Makan',
                'Simpson, B. K., Shukor, M. N., & Magintan, D.', 2014,
                'Food Selection of the Malayan Tapir (Tapirus indicus) Under Semi-Wild Conditions',
                'AIP Conference Proceedings',
                '1571', None, '317-324',
                '10.1063/1.4858676',
                'https://doi.org/10.1063/1.4858676',
                'Prosiding Ilmiah Peer-Reviewed',
                'makanan_strategi, kemampuan_adaptasi, peran_ekosistem, fakta_unik',
                '2026-11-20'
            ),
            (
                'tapir', 'Observasi Papan Informasi Lapangan',
                'Taman Margasatwa Ragunan', 2026,
                'Papan Informasi Kandang Tapir Sumatera (Malayan Tapir)',
                'Dokumentasi Lapangan Taman Margasatwa Ragunan',
                None, None, None,
                None,
                None,
                'Institusi Konservasi Lokal (Observasi Lapangan)',
                'ciri_fisik, reproduksi_siklus',
                '2026-10-27'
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
        print("Data Tapir Sumatera (tapir) dan 6 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Tapir Sumatera: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_tapir()
