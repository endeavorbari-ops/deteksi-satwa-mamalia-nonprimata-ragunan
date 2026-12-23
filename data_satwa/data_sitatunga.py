# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_sitatunga():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'sitatunga',
            'Sitatunga',
            'Sitatunga (Marshbuck)',
            'Tragelaphus spekii',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Artiodactyla | Famili: Bovidae | Genus: Tragelaphus | Spesies: Tragelaphus spekii',

            # 6-9: 4 Data ringkasan
            'Rawa papirus, lahan basah berair dalam, dan tepi sungai bervegetasi rimbun di Afrika Tengah, Timur, dan Barat.',
            'Herbivora semi-akuatik pemakan tumbuhan rawa, papirus muda, alang-alang, rumput air, dan daun semak tepi rawa.',
            'Least Concern (LC) — Risiko Rendah (IUCN Red List)',
            'Antelop penghuni rawa dengan kuku kaki sangat panjang melebar anti-tenggelam, bulu agak panjang tahan air; jantan cokelat gelap keabu-abuan bertanduk spiral panjang, betina cokelat kemerahan tanpa tanduk.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Sitatunga adalah spesies antelop paling semi-akuatik di Afrika yang secara khusus beradaptasi hidup di dalam rawa. '
                'Tinggi bahunya berkisar 80–125 cm dengan berat pejantan dewasa 70–125 kg dan betina 40–60 kg. '
                'Pejantan berwarna cokelat keabu-abuan gelap dengan surai leher ringan dan sepasang tanduk spiral panjang melengkung hingga hampir 90 cm, sedangkan betina berwarna cokelat kemerahan hangat dan tidak bertanduk. '
                'Keduanya memiliki garis dan bintik putih samar di tubuh, bercak putih di tenggorokan dan wajah, bulu berminyak agak panjang tahan air, serta kuku kaki yang luar biasa panjang dan dapat melebar.'
            ),
            # 11. habitat_persebaran
            (
                'Sitatunga tersebar di kawasan rawa permanen dan lembah sungai Afrika Tengah, Afrika Timur (seperti Uganda, Tanzania, Kenya, dan Delta Okavango di Botswana), serta sebagian Afrika Barat. '
                'Mereka hampir selalu berada di tengah hamparan alang-alang tinggi, rawa papirus, dan genangan air berlumpur.'
            ),
            # 12. pola_hidup
            (
                'Sitatunga hidup menyendiri (soliter) atau dalam kelompok betina kecil di lorong-lorong alami yang mereka buat menembus rimbunnya tanaman papirus. '
                "Mereka dapat aktif mencari makan pada pagi, sore, hingga malam hari (krepuskular dan nokturnal), serta menggunakan tumpukan rumput rawa yang diinjak rata sebagai 'pulau kecil' tempat beristirahat di atas air."
            ),
            # 13. perilaku_karakter
            (
                'Meski langkahnya agak canggung di tanah keras karena kukunya sangat panjang, Sitatunga sangat lincah di rawa dan merupakan perenang yang hebat. '
                'Ketika terancam predator, Sitatunga memiliki taktik sembunyi yang luar biasa: mereka masuk ke air dalam dan menenggelamkan seluruh tubuhnya hingga hanya menyisakan lubang hidung serta sedikit mata di atas permukaan air.'
            ),
            # 14. komunikasi_sosial
            (
                'Bila merasakan bahaya di malam hari atau di balik alang-alang tinggi, Sitatunga (terutama jantan) mengeluarkan suara gonggongan pendek yang keras dan dalam. '
                'Induk dan anak berkomunikasi melalui suara cicitan lembut.'
            ),
            # 15. makanan_strategi
            (
                'Sitatunga adalah herbivora pemakan tumbuhan rawa seperti tunas papirus, alang-alang muda, rumput air, daun semak tepi sungai, dan buah jatuh. '
                'Mereka sering berdiri merendam kaki di air setinggi perut atau bahkan berdiri dengan kaki belakang untuk meraih pucuk daun segar di atas rawa.'
            ),
            # 16. kemampuan_adaptasi
            (
                "Kuku kakinya yang memanjang hingga sekitar 10 cm dan mampu mengembang lebar berfungsi persis seperti 'sepatu salju' untuk membagi berat tubuh agar tidak terbenam di lumpur rawa yang sangat lunak. "
                'Bulu panjang yang sedikit berminyak mencegah tubuhnya cepat basah kuyup dan kedinginan saat lama berendam.'
            ),
            # 17. reproduksi_siklus
            (
                'Sitatunga dapat berkembang biak sepanjang tahun. '
                "Masa kehamilan berlangsung sekitar 7,5–8 bulan (sekitar 220–245 hari) dan induk melahirkan satu ekor anak di atas 'pulau' rumput kering di tengah rawa yang aman dari predator darat. "
                'Anak Sitatunga disembunyikan di antara alang-alang rapat hingga cukup kuat berenang mengikuti induknya.'
            ),
            # 18. predator_ancaman
            (
                'Predator alaminya meliputi singa, macan tutul, anjing liar Afrika, buaya Nil, dan ular sanca besar. '
                'Ancaman terbesar dari manusia adalah pengeringan lahan basah dan rawa untuk pertanian, pembakaran alang-alang, serta perburuan liar menggunakan jerat di lorong-lorong rawa.'
            ),
            # 19. status_konservasi
            (
                'IUCN Red List menetapkan Sitatunga (Tragelaphus spekii) dalam kategori Risiko Rendah atau Least Concern (LC) karena sebarannya masih luas di berbagai kawasan rawa Afrika, meski tren populasinya menurun di wilayah yang mengalami kerusakan lahan basah dan perburuan tinggi.'
            ),
            # 20. peran_ekosistem
            (
                'Di ekosistem lahan basah Afrika, Sitatunga membantu membuka saluran alami di rawa papirus yang rapat, menjaga pertumbuhan vegetasi rawa, serta menjadi bagian rantai makanan predator perairan dan tepi rawa.'
            ),
            # 21. fakta_unik
            (
                "• Antelop ber-'sepatu lumpur': Kuku kakinya super panjang dan melebar agar bisa berjalan mulus di atas lumpur rawa tanpa tenggelam.\n"
                '• Ahli berkamuflase di bawah air: Saat dikejar pemangsa, Sitatunga bersembunyi sambil merendam hampir seluruh tubuhnya di air, hanya menyisakan ujung hidung untuk bernapas.\n'
                '• Membuat tempat tidur terapung: Mereka menginjak-injak batang papirus dan alang-alang sampai membentuk alas kering untuk tidur dan melahirkan di tengah rawa.\n'
                '• Berbulu anti-air: Rambutnya lebih panjang dan berminyak dibanding antelop savana agar tahan dinginnya air rawa.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Di kebun binatang, Sitatunga membutuhkan kandang yang tenang dengan alas tanah lunak yang aman bagi kuku panjangnya, kolam air dangkal atau area lembap untuk berendam, banyak vegetasi semak tempat berlindung, serta pakan rumput hijau dan dedaunan segar.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('sitatunga',))

        riwayat_konservasi_list = [
            ('sitatunga', 1, '1996', 'Lower Risk / Near Threatened', 'Hampir Terancam'),
            ('sitatunga', 2, '2008', 'Least Concern', 'Risiko Rendah'),
            ('sitatunga', 3, '2016', 'Least Concern', 'Risiko Rendah'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('sitatunga',))

        referensi_list = [
            (
                'sitatunga', 'Status Konservasi IUCN',
                'IUCN Red List of Threatened Species', None,
                'Tragelaphus spekii (Sitatunga)',
                'The IUCN Red List of Threatened Species',
                None, None, None,
                None,
                'https://www.iucnredlist.org/',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, habitat_persebaran, predator_ancaman, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'sitatunga', 'Taksonomi Mamalia',
                'Mammal Diversity Database (ASM)', 2025,
                'Tragelaphus spekii Speke, 1863',
                'American Society of Mammalogists',
                None, None, None,
                None,
                'https://www.mammaldiversity.org/',
                'Basis Data Taksonomi Ilmiah',
                'klasifikasi_taksonomi, nama_ilmiah',
                '2026-11-20'
            ),
            (
                'sitatunga', 'Daftar Koleksi Lokal',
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
        print("Data Sitatunga (sitatunga) dan 3 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Sitatunga: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_sitatunga()
