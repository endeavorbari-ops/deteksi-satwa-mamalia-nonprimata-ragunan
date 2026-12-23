# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_kambing_mini():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'kambing_mini',
            'Kambing Mini',
            'Pygmy Goat (West African Dwarf Goat)',
            'Capra hircus (ras domestik Pygmy / West African Dwarf)',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Artiodactyla | Famili: Bovidae | Genus: Capra | Spesies: Capra hircus (ras domestik Pygmy Goat)',

            # 6-9: 4 Data ringkasan
            'Berasal dari kawasan lembap dan padang semak Afrika Barat (terutama Kamerun dan Nigeria), kini dipelihara luas di peternakan serta taman satwa edukasi dunia.',
            'Herbivora pemamah biak pemakan rumput, jerami, dedaunan semak, pucuk ranting, serta pakan konsentrat hijauan.',
            'Not Evaluated (NE) — Satwa Domestik (Tidak dinilai dalam IUCN Red List)',
            'Ras kambing domestik berukuran mungil bertubuh gempal dan berkaki pendek dengan warna bulu beragam (putih, krem, cokelat, abu-abu agouti, hitam, atau belang), bertanduk pendek, serta pupil mata horizontal.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Kambing Mini (Pygmy Goat) adalah ras kambing domestik bertubuh pendek dan kompak yang diturunkan dari kelompok kambing kerdil Afrika Barat (West African Dwarf). '
                'Tinggi bahunya hanya berkisar 40–58 cm dengan berat dewasa sekitar 23–39 kg—jauh lebih kecil dibanding kambing ternak biasa, namun memiliki dada lebar dan proporsi tubuh yang padat. '
                'Warna bulunya sangat bervariasi mulai dari putih, cokelat muda, abu-abu agouti, hitam, hingga belang, dengan janggut khas pada jantan (terkadang betina), tanduk kecil melengkung ke belakang, serta pupil mata berbentuk persegi panjang horizontal.'
            ),
            # 11. habitat_persebaran
            (
                'Secara historis, galur Kambing Mini berkembang di kawasan Afrika Barat (terutama Lembah Kamerun dan sekitarnya) sebelum menyebar ke Eropa, Amerika, dan berbagai negara lain sejak pertengahan abad ke-20 sebagai satwa ternak tangguh dan satwa edukasi. '
                'Di Taman Margasatwa Ragunan, Kambing Mini dipelihara dalam kelompok di kandang terbuka berbatu dan berumput yang ramah bagi pengunjung keluarga.'
            ),
            # 12. pola_hidup
            (
                'Kambing Mini merupakan satwa diurnal (aktif pada siang hari) yang sangat sosial dan hidup berkelompok dalam kawanan. '
                'Sebagian besar waktunya dihabiskan untuk merumput, menjelajahi struktur batu atau kayu panjat, berinteraksi dengan sesama anggota kawanan, serta beristirahat sambil memamah biak di tempat teduh.'
            ),
            # 13. perilaku_karakter
            (
                'Satwa ini dikenal cerdas, ramah, lincah, dan memiliki rasa ingin tahu tinggi terhadap objek baru di sekitarnya. '
                'Penelitian perilaku kognitif pada kambing kerdil (dwarf goat) menunjukkan kemampuan belajar dan fleksibilitas perilaku yang baik dalam memecahkan tugas pencarian pakan. '
                'Anakan kambing mini sangat gemar bermain dengan melompat-lompat kecil di atas gundukan batu atau saling menanduk ringan.'
            ),
            # 14. komunikasi_sosial
            (
                'Kambing Mini berkomunikasi melalui suara embikan dengan intonasi yang berbeda untuk memanggil kelompok, meminta perhatian, atau menjaga kontak antara induk dan anak. '
                'Mereka juga memanfaatkan bahasa tubuh seperti posisi telinga, kibasan ekor pendek, serta adu dorong kepala ringan untuk menetapkan hierarki sosial di dalam kawanan.'
            ),
            # 15. makanan_strategi
            (
                'Sebagai herbivora ruminansia berlambung empat (rumen, retikulum, omasum, dan abomasum), Kambing Mini tergolong browser selektif yang gemar memilih pucuk daun, ranting muda, rumput segar, dan jerami kering berkualitas. '
                'Makanan yang telah ditelan akan dikembalikan ke mulut untuk dikunyah ulang (memamah biak) saat beristirahat agar serat tumbuhan tercerna maksimal.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Ras kambing kerdil Afrika Barat terkenal sangat tangguh terhadap iklim tropis panas-lembap dan mampu beradaptasi pada beragam kondisi lingkungan. '
                'Kukunya yang terbelah dua dengan bagian tengah sedikit lentur memberi cengkeraman kuat saat memanjat permukaan batu curam, sementara pupil mata horizontal memberi sudut pandang lebar hampir 320 derajat untuk mengawasi lingkungan sekitar.'
            ),
            # 17. reproduksi_siklus
            (
                'Kambing Mini mencapai dewasa kelamin relatif cepat (sering mulai 4–7 bulan pada betina, meski idealnya dikawinkan setelah pertumbuhan tubuh matang) dan dapat berkembang biak sepanjang tahun. '
                'Masa kehamilan berlangsung sekitar 150 hari (5 bulan) dengan jumlah anak umumnya 1–3 ekor (sering kembar dua). '
                'Anak kambing (cempe) lahir dalam kondisi mata terbuka dan sudah mampu berdiri serta menyusu hanya dalam hitungan menit.'
            ),
            # 18. predator_ancaman
            (
                'Karena berstatus hewan domestik dalam pemeliharaan manusia, Kambing Mini tidak menghadapi ancaman kepunahan satwa liar. '
                'Tantangan utama di lingkungan pemeliharaan adalah gangguan pencernaan akibat pemberian makanan sembarangan oleh pengunjung, infeksi parasit internal, serta radang kuku apabila lantai kandang terus-menerus becek.'
            ),
            # 19. status_konservasi
            (
                'Sebagai hewan domestikasi (Capra hircus), Kambing Mini berstatus Not Evaluated (NE) atau tidak masuk daftar evaluasi keterancaman satwa liar IUCN Red List karena populasinya melimpah dan dikelola manusia di seluruh dunia. '
                'Sebagai catatan konservasi, leluhur liarnya yaitu Kambing Liar Bezoar (Capra aegagrus) berstatus Hampir Terancam (Near Threatened) di habitat aslinya di Asia Barat.'
            ),
            # 20. peran_ekosistem
            (
                'Di kawasan taman satwa dan edukasi, Kambing Mini berperan penting sebagai satwa duta pendidikan yang mengenalkan anatomi herbivora ruminansia serta etika kesejahteraan hewan kepada pengunjung anak-anak dan pelajar, sekaligus membantu pengendalian pertumbuhan rumput di lahan terbuka.'
            ),
            # 21. fakta_unik
            (
                '• Pupil mata berbentuk persegi panjang: Bentuk pupil horizontal membuat kambing mampu melihat hampir ke segala arah tanpa perlu sering menoleh.\n'
                '• Jago memanjat meski berkaki pendek: Kambing Mini sangat menyukai bebatuan, batang kayu, dan panggung tinggi untuk bertengger dan mengawasi sekitar.\n'
                '• Cerdas dan adaptif: Penelitian membuktikan kambing kerdil mampu mengingat pola pemecahan masalah dan membedakan isyarat lingkungan.\n'
                '• Sangat membutuhkan teman: Sebagai hewan kawanan sejati, Kambing Mini mudah stres jika dipelihara sendirian.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Di kebun binatang, Kambing Mini membutuhkan area kering dengan struktur batu atau panggung kayu untuk memanjat, tempat berteduh dari hujan, pemotongan kuku berkala, pakan hijauan dan jerami bersih bebas makanan luar dari pengunjung, blok mineral, serta kehidupan berkelompok.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('kambing_mini',))

        riwayat_konservasi_list = [
            ('kambing_mini', 1, 'Saat ini', 'Not Evaluated (NE)', 'Satwa Domestik (Tidak Dinilai IUCN)'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('kambing_mini',))

        referensi_list = [
            (
                'kambing_mini', 'Perilaku & Kognisi Kambing Kerdil',
                'Nawroth, C., Rosenberger, K., Keil, N. M., & Langbein, J.', 2022,
                'Goats (Capra hircus) From Different Selection Lines Differ in Their Behavioural Flexibility',
                'Frontiers in Psychology',
                '12', None, '796464',
                '10.3389/fpsyg.2021.796464',
                'https://doi.org/10.3389/fpsyg.2021.796464',
                'Jurnal Ilmiah Internasional (Peer-Reviewed)',
                'perilaku_karakter, kesejahteraan_satwa, fakta_unik',
                '2026-12-23'
            ),
            (
                'kambing_mini', 'Biologi & Reproduksi Kambing Kerdil Afrika Barat',
                'Abiaezute, C. N., & Nwaogu, I. C.', 2015,
                'Postnatal development of the vagina in West African dwarf goat (Capra hircus)',
                'Journal of Cell and Animal Biology',
                '9', '5', '42-48',
                '10.5897/JCAB2015.0439',
                'https://doi.org/10.5897/JCAB2015.0439',
                'Jurnal Ilmiah Internasional (Peer-Reviewed)',
                'reproduksi_siklus, habitat_persebaran',
                '2026-12-23'
            ),
            (
                'kambing_mini', 'Kesehatan Veteriner Pygmy Goat',
                'Laus, F., Copponi, I., Cerquetella, M., & Fruganti, A.', 2011,
                'Congenital cardiac defect in a pygmy goat (Capra hircus)',
                'Turkish Journal of Veterinary & Animal Sciences',
                '35', '6', '471-475',
                '10.3906/vet-1005-312',
                'https://doi.org/10.3906/vet-1005-312',
                'Jurnal Ilmiah Internasional (Peer-Reviewed)',
                'ciri_fisik, kesejahteraan_satwa',
                '2026-12-23'
            ),
            (
                'kambing_mini', 'Status Taksonomi Domestik IUCN',
                'IUCN Red List of Threatened Species', None,
                'Status Domestik Capra hircus / ras Pygmy Goat (Not Evaluated)',
                'The IUCN Red List of Threatened Species',
                None, None, None,
                None,
                'https://www.iucnredlist.org/',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, riwayat_konservasi',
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
        print("Data Kambing Mini (kambing_mini) dan 4 referensi berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Kambing Mini: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_kambing_mini()
