# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_kangguru_tanah():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'kanguru_tanah',
            'Kanguru Tanah',
            'Agile Wallaby',
            'Notamacropus agilis',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Diprotodontia | Famili: Macropodidae | Genus: Notamacropus | Spesies: Notamacropus agilis (nama ilmiah sebelumnya: Macropus agilis)',

            # 6-9: 4 Data ringkasan
            'Padang rumput savana, hutan terbuka, dan tepi sungai di Papua bagian selatan (Indonesia dan Papua Nugini) serta Australia bagian utara.',
            'Herbivora pemakan rumput, daun muda, semak, umbi, akar, dan buah jatuh.',
            'Least Concern (LC) — Risiko Rendah (IUCN Red List)',
            'Kanguru darat bertubuh ramping elegan berwarna cokelat pasir keemasan dengan perut putih krem, telinga dan kaki belakang panjang, serta garis putih tegas pada pipi dan pinggul.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Kanguru Tanah atau Walabi Lincah (Notamacropus agilis, sebelumnya diklasifikasikan sebagai Macropus agilis) adalah spesies walabi terbesar sekaligus paling lincah di kawasan Australia utara dan Papua selatan. '
                'Panjang kepala dan tubuhnya berkisar 60–85 cm dengan ekor panjang ramping sekitar 60–85 cm; pejantan dewasa jauh lebih besar dengan berat 16–27 kg, sedangkan betina sekitar 9–15 kg. '
                'Bulunya berwarna cokelat pasir kekuningan cerah dengan bagian perut lebih pucat, dihiasi garis putih mencolok di pipi dan lengkungan garis putih pada paha—membedakannya dengan jelas dari Kanguru Papua (Thylogale brunii) yang bertubuh lebih pendek, gempal, dan berbulu cokelat gelap.'
            ),
            # 11. habitat_persebaran
            (
                'Spesies ini tersebar luas di Australia bagian utara serta bagian selatan Pulau Papua (termasuk kawasan Taman Nasional Wasur di Merauke, Papua Selatan, dan Papua Nugini). '
                'Mereka menyukai padang rumput savana terbuka, hutan eukaliptus ringan, dan dataran berpasir yang berdekatan dengan sungai atau rawa musiman.'
            ),
            # 12. pola_hidup
            (
                'Kanguru Tanah hidup di permukaan darat dan sering berkumpul dalam kelompok makan yang longgar (mob) berisi beberapa hingga puluhan ekor di padang rumput terbuka demi meningkatkan kewaspadaan terhadap predator. '
                'Mereka paling aktif merumput pada pagi hari, sore menjelang senja, hingga malam hari, lalu beristirahat di bawah keteduhan pohon saat siang terik.'
            ),
            # 13. perilaku_karakter
            (
                'Sesuai namanya (Agile Wallaby), satwa ini pelompat yang sangat gesit dan cepat. '
                'Saat berjalan santai sambil merumput, mereka menggunakan keempat kaki dibantu ujung ekornya, namun ketika berlari kencang, mereka melesat dengan lompatan panjang memakai kedua kaki belakang yang berotot. '
                'Pejantan sesekali beradu kekuatan dengan saling mendorong dan menendang untuk memperebutkan betina.'
            ),
            # 14. komunikasi_sosial
            (
                'Bila melihat predator, Kanguru Tanah mengentakkan kaki belakangnya dengan keras ke tanah dan mengeluarkan dengusan tajam agar anggota kelompok lain segera waspada. '
                'Induk dan anak berkomunikasi melalui suara decakan lembut.'
            ),
            # 15. makanan_strategi
            (
                'Kanguru Tanah adalah herbivora yang terutama memakan rumput hijau dan tumbuhan herba di padang savana. '
                'Saat musim kemarau panjang melanda dan rumput mengering, mereka cerdik menggali tanah menggunakan cakar depannya untuk mencari akar, umbi-umbian berair, serta memakan daun semak dan buah yang jatuh.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Kaki belakangnya yang sangat panjang memiliki tendon elastis seperti pegas yang menyimpan dan memantulkan energi di setiap lompatan, sehingga sangat hemat tenaga saat menempuh jarak jauh. '
                'Mereka juga menjilati bagian pergelangan lengan depan yang kaya pembuluh darah agar penguapan air liur membantu mendinginkan tubuh di cuaca savana yang panas.'
            ),
            # 17. reproduksi_siklus
            (
                'Kanguru Tanah dapat berkembang biak sepanjang tahun. '
                'Setelah kehamilan sangat singkat (sekitar 29–30 hari), bayi mungil (joey) lahir dan merangkak masuk ke kantung induk. '
                'Anak tinggal di dalam kantung selama sekitar 7–8 bulan sebelum mulai keluar belajar merumput, lalu disapih sekitar usia 10–12 bulan. '
                'Menariknya, betina mampu menunda perkembangan embrio berikutnya di dalam rahim sampai anak sebelumnya siap meninggalkan kantung.'
            ),
            # 18. predator_ancaman
            (
                'Di alam liar, predator alaminya adalah dingo, anjing liar, buaya air asin di tepi sungai, ular sanca besar, serta burung elang besar. '
                'Ancaman dari manusia meliputi perburuan untuk daging, konflik dengan lahan pertanian, serta kecelakaan tertabrak kendaraan di jalan.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List menetapkan Kanguru Tanah (Notamacropus agilis, yang pada asesmen sebelumnya tercatat dengan nama lama Macropus agilis) dalam kategori Risiko Rendah atau Least Concern (LC) karena populasinya secara global masih melimpah dan tersebar luas. '
                'Meskipun demikian, di wilayah Papua Indonesia spesies ini tetap termasuk satwa dilindungi berdasarkan Peraturan Menteri LHK No. P.106 Tahun 2018.'
            ),
            # 20. peran_ekosistem
            (
                'Sebagai herbivora pemakan rumput utama di ekosistem savana Papua Selatan dan Australia Utara, Kanguru Tanah menjaga dinamika padang rumput dan menjadi sumber mangsa alami bagi predator puncak setempat.'
            ),
            # 21. fakta_unik
            (
                "• Punya 'jeda kehamilan' alami: Induk bisa menunda pertumbuhan embrio baru di dalam rahim sampai anak di kantungnya cukup besar untuk keluar.\n"
                '• Pendingin tubuh lewat lengan: Di hari yang terik, Kanguru Tanah menjilati lengan depannya agar penguapan membantu menurunkan suhu tubuh.\n'
                '• Kaki berpegas hemat energi: Semakin cepat mereka melompat, semakin efisien energi elastis yang dipantulkan tendon kakinya.\n'
                '• Pembaruan taksonomi ilmiah (Macropus agilis → Notamacropus agilis): Meskipun di regulasi dan daftar koleksi lama masih tertulis Macropus agilis, revisi taksonomi Jackson & Groves (2015) serta analisis filogenetik molekuler dan morfometri oleh Celik et al. (2019) menaikkan subgenus Notamacropus menjadi genus tersendiri sehingga nama ilmiah resminya kini Notamacropus agilis dan diakui oleh Mammal Diversity Database (ASM).'
            ),
            # 22. kesejahteraan_satwa
            (
                'Sebagai kanguru padang terbuka yang lincah, Kanguru Tanah membutuhkan lahan luas bertanah atau berpasir yang tidak licin untuk melompat bebas, tempat teduh untuk beristirahat di siang hari, pemeliharaan berkelompok, serta pakan rumput segar, dedaunan, dan sayuran yang kaya serat.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('kanguru_tanah',))

        riwayat_konservasi_list = [
            ('kanguru_tanah', 1, '1996', 'Lower Risk / Least Concern', 'Risiko Rendah'),
            ('kanguru_tanah', 2, '2008', 'Least Concern', 'Risiko Rendah'),
            ('kanguru_tanah', 3, '2016', 'Least Concern', 'Risiko Rendah'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('kanguru_tanah',))

        referensi_list = [
            (
                'kanguru_tanah', 'Revisi Filogenetik Genus (Macropus → Notamacropus)',
                'Celik, M., Cascini, M., Haouchar, D., Van Der Burg, C., Dodt, W., Evans, A. R., Prentis, P., Bunce, M., Fruciano, C., & Phillips, M. J.', 2019,
                'A molecular and morphometric assessment of the systematics of the Macropus complex clarifies the tempo and mode of kangaroo evolution',
                'Zoological Journal of the Linnean Society',
                '186', '3', '793-812',
                '10.1093/zoolinnean/zlz005',
                'https://doi.org/10.1093/zoolinnean/zlz005',
                'Jurnal Ilmiah Internasional (Peer-Reviewed)',
                'klasifikasi_taksonomi, nama_ilmiah, fakta_unik',
                '2026-12-23'
            ),
            (
                'kanguru_tanah', 'Revisi Taksonomi Mamalia Australasia',
                'Jackson, S., & Groves, C.', 2015,
                'Taxonomy of Australian Mammals',
                'CSIRO Publishing',
                None, None, None,
                None,
                'https://www.publish.csiro.au/book/7228/',
                'Buku Referensi Taksonomi Ilmiah',
                'klasifikasi_taksonomi, nama_ilmiah, fakta_unik',
                '2026-12-23'
            ),
            (
                'kanguru_tanah', 'Taksonomi Mamalia Terkini',
                'Mammal Diversity Database (ASM)', 2025,
                'Notamacropus agilis (Gould, 1842)',
                'American Society of Mammalogists',
                None, None, None,
                None,
                'https://www.mammaldiversity.org/',
                'Basis Data Taksonomi Ilmiah',
                'klasifikasi_taksonomi, nama_ilmiah, fakta_unik',
                '2026-12-23'
            ),
            (
                'kanguru_tanah', 'Status Konservasi IUCN',
                'IUCN Red List of Threatened Species', 2016,
                'Notamacropus agilis / Macropus agilis (Agile Wallaby)',
                'The IUCN Red List of Threatened Species',
                None, None, None,
                None,
                'https://www.iucnredlist.org/',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, habitat_persebaran, riwayat_konservasi',
                '2026-12-23'
            ),
            (
                'kanguru_tanah', 'Daftar Koleksi & Verifikasi Visual',
                'Taman Margasatwa Ragunan', 2025,
                'Data Satwa Mamalia Non Primata per Desember 2025 (No. 21 Kanguru Tanah)',
                'Taman Margasatwa Ragunan',
                None, None, None,
                None,
                'https://ragunanzoo.jakarta.go.id/info-pengunjung/data-satwa/',
                'Institusi Konservasi Lokal',
                'identitas, nama_ilmiah, ciri_fisik',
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
        print("Data Kanguru Tanah (kanguru_tanah) dan 5 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Kanguru Tanah: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_kangguru_tanah()
