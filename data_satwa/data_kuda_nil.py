# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_kuda_nil():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'kuda_nil',
            'Kuda Nil',
            'Common Hippopotamus',
            'Hippopotamus amphibius',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Artiodactyla | Famili: Hippopotamidae | Genus: Hippopotamus | Spesies: Hippopotamus amphibius',

            # 6-9: 4 Data ringkasan
            'Sungai berarus tenang, danau, dan rawa berair dalam yang berdekatan dengan padang rumput di Afrika Sub-Sahara.',
            'Herbivora pemakan rumput darat yang merumput di malam hari.',
            'Vulnerable (VU) — Rentan (IUCN Red List)',
            'Mamalia darat terberat ketiga di dunia bertubuh besar berbentuk tong berkulit kelabu tebal nyaris tanpa bulu, rahang raksasa bertaring panjang, serta mata, telinga, dan hidung sejajar di atas kepala.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Kuda Nil (Hippopotamus amphibius) adalah salah satu mamalia darat terbesar dan terberat di dunia setelah gajah dan badak putih. '
                'Panjang tubuhnya berkisar 3,3–4,5 meter, tinggi bahu 1,4–1,6 meter, dan berat dewasa mencapai 1.300–1.800 kg (pejantan besar bahkan dapat melampaui 2.500 kg). '
                'Tubuhnya besar berbentuk seperti tong dengan kaki pendek kekar, kulit tebal berwarna abu-abu kecokelatan keunguan hampir tanpa rambut, serta mulut raksasa yang dapat terbuka sangat lebar memperlihatkan gigi taring bawah panjang seperti gading.'
            ),
            # 11. habitat_persebaran
            (
                'Kuda Nil berasal dari kawasan Afrika Sub-Sahara. '
                'Mereka adalah satwa semi-akuatik yang memerlukan dua jenis habitat sekaligus: sungai berarus lambat, danau, atau rawa berair cukup dalam untuk merendam seluruh tubuh pada siang hari, serta padang rumput terbuka di sekitarnya untuk merumput saat malam tiba.'
            ),
            # 12. pola_hidup
            (
                'Di siang hari, kuda nil menghabiskan hingga belasan jam berendam di air dalam kelompok sosial (pod) yang biasanya terdiri atas 10–30 ekor, dipimpin satu pejantan dominan yang menguasai bentangan sungai tertentu. '
                'Begitu matahari terbenam, mereka naik ke darat sendirian (nokturnal) dan bisa berjalan beberapa kilometer menyusuri jalur tetap untuk merumput hingga menjelang fajar.'
            ),
            # 13. perilaku_karakter
            (
                'Meski tampak tenang dan suka berendam, kuda nil adalah satwa yang sangat teritorial di dalam air dan termasuk salah satu mamalia paling kuat serta berbahaya di Afrika bila wilayahnya diganggu. '
                "Pejantan sering memamerkan kekuatan dengan membuka rahang lebar-lebar ('menguap') untuk memperlihatkan taringnya yang besar."
            ),
            # 14. komunikasi_sosial
            (
                "Kuda nil memiliki suara khas seperti dengusan berirama ('wheeze-honk') yang sangat nyaring hingga dapat terdengar lebih dari satu kilometer di atas permukaan air. "
                'Uniknya, mereka juga mampu berkomunikasi di bawah air sekaligus di udara pada saat bersamaan. '
                'Untuk menandai wilayah, pejantan mengibaskan ekornya cepat-cepat saat buang kotoran agar tersebar luas.'
            ),
            # 15. makanan_strategi
            (
                'Walaupun bertaring raksasa yang menakutkan, taring kuda nil hanya digunakan untuk bertarung, bukan untuk makan. '
                'Kuda nil murni herbivora pemakan rumput pendek yang dipetik menggunakan bibirnya yang sangat lebar, tebal, dan berotot—mampu menyantap sekitar 35–45 kg rumput dalam semalam.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Mata, telinga, dan lubang hidungnya terletak di puncak kepala sehingga ia dapat bernapas dan mengawasi sekitar sementara seluruh tubuhnya terendam air. '
                "Saat menyelam (hingga sekitar 5 menit), lubang hidung dan telinganya menutup otomatis, dan kulitnya mengeluarkan cairan alami kemerahan ('blood sweat' — bukan darah maupun keringat) yang berfungsi sebagai tabir surya pelindung sinar UV sekaligus antibakteri."
            ),
            # 17. reproduksi_siklus
            (
                'Kuda nil kawin dan umumnya juga melahirkan di dalam air dangkal. Masa kehamilan berlangsung sekitar 8 bulan (240 hari) dan induk melahirkan satu ekor anak seberat sekitar 30–50 kg. '
                'Bayi kuda nil sudah bisa langsung berenang dan bahkan menyusu di bawah air dengan menutup hidung dan telinganya rapat-rapat, lalu tetap sangat dekat dengan induknya yang amat protektif.'
            ),
            # 18. predator_ancaman
            (
                'Kuda nil dewasa hampir tidak memiliki predator alami—bahkan buaya Nil pun menghindarinya—meski anak kuda nil bisa diincar singa, hiena, atau buaya. '
                'Ancaman terbesar bagi populasinya berasal dari manusia: hilangnya lahan basah dan sungai akibat pertanian serta bendungan, konflik dengan warga sekitar sungai, serta perburuan liar untuk diambil daging dan gigi taring gadingnya.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List menetapkan Kuda Nil (Hippopotamus amphibius) dalam kategori Rentan atau Vulnerable (VU) akibat penyusutan habitat perairan dan perburuan ilegal untuk perdagangan gading taring di Afrika.'
            ),
            # 20. peran_ekosistem
            (
                "Kuda nil adalah 'insinyur sungai' di Afrika. "
                'Jalur jalan mereka di lumpur membentuk saluran air baru di rawa, sementara kotorannya yang dibuang ke sungai setiap hari menyuplai nutrisi penting bagi ikan, serangga air, dan seluruh ekosistem perairan.'
            ),
            # 21. fakta_unik
            (
                "• Mengeluarkan 'tabir surya' alami: Kulit kuda nil mengeluarkan cairan merah muda kecokelatan yang melindunginya dari sengatan matahari dan infeksi kuman.\n"
                '• Tidak benar-benar berenang, melainkan berjalan di dasar air: Karena tubuhnya sangat padat, kuda nil lebih banyak berlari memantul di dasar sungai sambil menahan napas.\n'
                '• Kerabat dekat paus dan lumba-lumba: Studi genetika membuktikan kerabat hidup terdekat kuda nil bukanlah babi, melainkan kelompok paus dan lumba-lumba (Cetacea).\n'
                '• Rahang super lebar: Mulut kuda nil mampu terbuka hingga hampir 150 derajat dengan kekuatan gigitan salah satu yang terkuat di dunia hewan.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Di kebun binatang, kuda nil wajib memiliki kolam air bersih yang cukup dalam dan luas agar seluruh tubuhnya dapat terendam penuh sepanjang siang, area daratan landai yang aman bagi persendian beratnya, tempat berteduh, serta pasokan rumput dan hijauan serat tinggi setiap hari.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('kuda_nil',))

        riwayat_konservasi_list = [
            ('kuda_nil', 1, '1996', 'Lower Risk / Least Concern', 'Risiko Rendah'),
            ('kuda_nil', 2, '2006', 'Vulnerable', 'Rentan'),
            ('kuda_nil', 3, '2008', 'Vulnerable', 'Rentan'),
            ('kuda_nil', 4, '2017', 'Vulnerable', 'Rentan'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('kuda_nil',))

        referensi_list = [
            (
                'kuda_nil', 'Status Konservasi IUCN',
                'IUCN Red List of Threatened Species', None,
                'Hippopotamus amphibius (Common Hippopotamus)',
                'The IUCN Red List of Threatened Species',
                None, None, None,
                None,
                'https://www.iucnredlist.org/',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, habitat_persebaran, predator_ancaman, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'kuda_nil', 'Taksonomi Mamalia',
                'Mammal Diversity Database (ASM)', 2025,
                'Hippopotamus amphibius Linnaeus, 1758',
                'American Society of Mammalogists',
                None, None, None,
                None,
                'https://www.mammaldiversity.org/',
                'Basis Data Taksonomi Ilmiah',
                'klasifikasi_taksonomi, nama_ilmiah',
                '2026-11-20'
            ),
            (
                'kuda_nil', 'Daftar Koleksi Lokal',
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
        print("Data Kuda Nil (kuda_nil) dan 3 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Kuda Nil: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_kuda_nil()
