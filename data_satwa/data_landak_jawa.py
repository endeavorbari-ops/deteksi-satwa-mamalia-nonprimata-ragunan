# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_landak_jawa():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'landak_jawa',
            'Landak Jawa',
            'Sunda Porcupine',
            'Hystrix javanica',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Rodentia | Famili: Hystricidae | Genus: Hystrix | Spesies: Hystrix javanica',

            # 6-9: 4 Data ringkasan
            'Hutan dataran rendah hingga pegunungan, semak belukar, kebun, dan gua batu di Jawa, Bali, Lombok, Sumbawa, Flores, hingga Sulawesi selatan.',
            'Herbivora pemakan umbi-umbian, akar, kulit kayu, buah jatuh, dan berbagai tanaman kebun.',
            'Least Concern (LC) — Risiko Rendah (IUCN Red List)',
            'Hewan pengerat besar khas Indonesia yang seluruh punggung hingga ekornya dilapisi ribuan duri keras tajam bercorak gelang hitam-putih, tanpa jambul rambut panjang di kepala.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Landak Jawa atau Landak Sunda (Hystrix javanica) adalah mamalia pengerat berukuran besar endemik Indonesia. '
                'Panjang tubuhnya berkisar 45–65 cm dengan ekor pendek sekitar 6–17 cm dan berat dewasa antara 5–12 kg. '
                'Tubuh bagian punggung, pinggul, hingga ekornya ditutupi ribuan duri keras runcing (modifikasi rambut dari zat keratin) berwarna belang cokelat kehitaman dan putih. '
                'Berbeda dari landak Sumatera, Landak Jawa tidak memiliki jambul bulu panjang mencolok di bagian kepala dan tengkuknya.'
            ),
            # 11. habitat_persebaran
            (
                'Satwa endemik Indonesia ini tersebar di Pulau Jawa, Madura, Bali, Lombok, Sumbawa, Flores, Rinca, hingga bagian selatan Sulawesi. '
                'Mereka dapat hidup di hutan hujan dataran rendah, hutan musim, perbukitan batu kapur, semak belukar, hingga tepi ladang dan perkebunan yang memiliki tanah gembur untuk menggali liang.'
            ),
            # 12. pola_hidup
            (
                'Landak Jawa hidup di permukaan tanah (terestrial) dan aktif mencari makan pada malam hari (nokturnal). '
                'Pada siang hari mereka tidur di dalam sistem liang bawah tanah yang dalam hasil galiannya sendiri atau di celah gua batu, sering kali dihuni bersama pasangan dan anak-anaknya dalam kelompok keluarga kecil.'
            ),
            # 13. perilaku_karakter
            (
                "Landak Jawa tidak dapat 'menembakkan' durinya seperti mitos yang sering beredar. "
                'Ketika merasa terancam, landak mengembangkan seluruh durinya agar tampak jauh lebih besar, menggetarkan duri ekornya yang berongga hingga berbunyi gemerisik keras, mengentakkan kaki, lalu berjalan mundur dengan cepat ke arah penyerang agar duri tajam di punggungnya menancap ke tubuh lawan.'
            ),
            # 14. komunikasi_sosial
            (
                'Landak Jawa berkomunikasi melalui suara dengusan, geraman pelan, hentakan kaki, serta bunyi gemerisik khas dari getaran duri ekornya yang berongga sebagai sinyal peringatan bagi predator maupun pengganggu wilayah.'
            ),
            # 15. makanan_strategi
            (
                'Landak Jawa adalah herbivora pengerat yang menyukai umbi-umbian, akar tanaman, kulit kayu, tunas bambu, buah-buahan yang jatuh, serta tanaman budidaya seperti singkong, ubi jalar, dan jagung. '
                'Mereka juga kerap menggerogoti tulang kering atau batu mineral di hutan untuk mendapatkan tambahan kalsium bagi pertumbuhan gigi dan durinya.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Ribuan duri tajam yang mudah lepas begitu tertancap ke kulit musuh menjadi perisai pertahanan alami yang sangat efektif—duri yang lepas akan tumbuh kembali seperti rambut manusia. '
                'Cakar kaki depannya yang panjang dan kokoh sangat andal untuk menggali liang perlindungan dan mengorek umbi di dalam tanah.'
            ),
            # 17. reproduksi_siklus
            (
                'Landak Jawa umumnya hidup berpasangan dengan masa kehamilan sekitar 90–110 hari. '
                'Induk melahirkan 1 hingga 2 ekor anak (jarang 3) di dalam liang yang aman. '
                'Agar tidak melukai induk saat dilahirkan, duri bayi landak awalnya masih sangat lunak dan lentur, lalu baru mengeras dalam hitungan jam hingga hari setelah lahir.'
            ),
            # 18. predator_ancaman
            (
                'Berkat perisai durinya, hanya sedikit predator berani menyerangnya, seperti macan tutul Jawa atau ular sanca besar. '
                'Ancaman utama datang dari manusia berupa perburuan untuk konsumsi daging dan kepercayaan obat tradisional, konflik dengan petani karena dianggap hama kebun, serta kerusakan habitat.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List menetapkan Landak Jawa (Hystrix javanica) dalam kategori Risiko Rendah atau Least Concern (LC) karena sebarannya mencakup banyak pulau di Indonesia, namun di Indonesia Landak Jawa tetap termasuk satwa dilindungi berdasarkan Permen LHK No. P.106 Tahun 2018 dan perlu diawasi dari perburuan lokal yang berlebihan.'
            ),
            # 20. peran_ekosistem
            (
                'Aktivitas menggali tanah dan liang oleh Landak Jawa membantu menggemburkan tanah dan meningkatkan sirkulasi udara di lantai hutan, sekaligus membantu penyebaran biji tanaman melalui buah dan umbi yang dibawanya.'
            ),
            # 21. fakta_unik
            (
                '• Duri tidak bisa ditembakkan: Landak tidak melontarkan durinya dari jauh; duri hanya terlepas ketika menyentuh atau menabrak tubuh musuh saat landak berlari mundur.\n'
                '• Duri bayi lahir lunak: Bayi landak terlahir dengan duri empuk seperti rambut lembut agar aman bagi induknya saat persalinan, lalu cepat mengeras.\n'
                "• Punya 'lonceng' peringatan di ekor: Duri di ujung ekornya berbentuk tabung berongga sehingga berbunyi nyaring saat digetarkan.\n"
                '• Asli Indonesia: Landak Jawa tidak ditemukan secara alami di luar wilayah kepulauan Indonesia.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Di kebun binatang, Landak Jawa membutuhkan kandang bertanah atau berpasir yang aman untuk menggali, rumah perlindungan atau gua buatan yang gelap untuk beristirahat di siang hari, potongan kayu keras untuk mengasah gigi serinya, serta pakan umbi-umbian, sayuran, dan buah segar.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('landak_jawa',))

        riwayat_konservasi_list = [
            ('landak_jawa', 1, '1996', 'Lower Risk / Least Concern', 'Risiko Rendah'),
            ('landak_jawa', 2, '2008', 'Least Concern', 'Risiko Rendah'),
            ('landak_jawa', 3, '2016', 'Least Concern', 'Risiko Rendah'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('landak_jawa',))

        referensi_list = [
            (
                'landak_jawa', 'Status Konservasi IUCN',
                'IUCN Red List of Threatened Species', None,
                'Hystrix javanica (Sunda Porcupine)',
                'The IUCN Red List of Threatened Species',
                None, None, None,
                None,
                'https://www.iucnredlist.org/',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, habitat_persebaran, predator_ancaman, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'landak_jawa', 'Taksonomi Mamalia',
                'Mammal Diversity Database (ASM)', 2025,
                'Hystrix javanica (F. Cuvier, 1823)',
                'American Society of Mammalogists',
                None, None, None,
                None,
                'https://www.mammaldiversity.org/',
                'Basis Data Taksonomi Ilmiah',
                'klasifikasi_taksonomi, nama_ilmiah',
                '2026-11-20'
            ),
            (
                'landak_jawa', 'Daftar Koleksi Lokal',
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
        print("Data Landak Jawa (landak_jawa) dan 3 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Landak Jawa: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_landak_jawa()
