# -*- coding: utf-8 -*-
import os
import sqlite3


def get_db_path():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, 'database', 'satwa.db')


def tambah_data_rusa_sambar():
    db_path = get_db_path()
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")

        data_satwa = (
            # 1-5: Identitas dan taksonomi
            'rusa_sambar',
            'Rusa Sambar',
            'Sambar Deer',
            'Rusa unicolor equinus',
            'Kingdom: Animalia | Filum: Chordata | Kelas: Mammalia | Ordo: Artiodactyla | Famili: Cervidae | Genus: Rusa | Spesies: Rusa unicolor (Subspesies: Rusa unicolor equinus)',

            # 6-9: 4 Data ringkasan
            'Hutan hujan tropis, hutan gugur, rawa, dan padang semak dekat air di Asia Selatan hingga Asia Tenggara termasuk Sumatera dan Kalimantan.',
            'Herbivora pemakan beragam daun pohon, semak, tumbuhan merambat, rumput, dan buah hutan.',
            'Vulnerable (VU) — Rentan pada tingkat spesies Rusa unicolor (IUCN Red List, 2015)',
            'Rusa asli terbesar di Indonesia dengan bulu kasar cokelat gelap polos, telinga lebar, surai leher tebal pada jantan, dan ranggah besar bercabang tiga.',

            # 10-22: 13 Data ensiklopedia
            # 10. ciri_fisik
            (
                'Rusa Sambar adalah jenis rusa terbesar di Asia Tenggara dan Indonesia. Tinggi bahunya berkisar 1,0–1,5 meter dengan berat dewasa mencapai 150–300 kg (jantan jauh lebih besar dan kekar dibandingkan betina). '
                'Bulunya tebal, agak kasar, dan berwarna cokelat tua hingga abu-abu kecokelatan polos tanpa tutul. '
                'Telinganya besar dan lebar, ekornya berbulu lebat gelap, dan jantan dewasa memiliki rambut surai tebal di sekitar leher serta ranggah kokoh bercabang tiga yang dapat tumbuh sangat panjang.'
            ),
            # 11. habitat_persebaran
            (
                'Rusa Sambar tersebar luas dari India, Sri Lanka, Nepal, dan Tiongkok selatan hingga Asia Tenggara, termasuk Pulau Sumatera dan Kalimantan di Indonesia (subspesies Rusa unicolor equinus). '
                'Mereka sangat menyukai hutan bervegetasi rapat, hutan sekunder, dan semak di dekat sungai atau rawa karena gemar berendam di air.'
            ),
            # 12. pola_hidup
            (
                'Rusa Sambar paling aktif pada senja, malam hari, hingga fajar (krepuskular dan nokturnal), sedangkan siang hari digunakan untuk beristirahat di balik kerimbunan hutan. '
                'Mereka biasanya hidup dalam kelompok kecil yang terdiri atas betina dan anak-anaknya, sementara pejantan dewasa cenderung hidup menyendiri di luar musim kawin.'
            ),
            # 13. perilaku_karakter
            (
                'Rusa Sambar dikenal sangat waspada, pandai berenang, dan gemar berkubang di lumpur—terutama pejantan saat musim kawin untuk mendinginkan badan dan melapisi tubuh dengan aroma penanda. '
                'Saat terkejut, mereka dapat melompat lincah menjauhi bahaya sambil mengentakkan kaki ke tanah.'
            ),
            # 14. komunikasi_sosial
            (
                'Ketika melihat predator seperti harimau atau bahaya lain, Rusa Sambar mengeluarkan suara teriakan atau gonggongan keras bernada logam yang nyaring untuk memperingatkan satwa di sekitarnya. '
                'Pejantan juga aktif menandai pohon menggunakan kelenjar bau di bawah mata dan menggosokkan ranggahnya pada batang kayu.'
            ),
            # 15. makanan_strategi
            (
                'Rusa Sambar adalah herbivora pemamah biak dengan pilihan pakan sangat luas, mencakup lebih dari 50 jenis tumbuhan. '
                'Komposisi makannya berubah mengikuti musim: mereka memakan rumput hijau saat tersedia melimpah, lalu beralih lebih banyak ke daun pohon, semak, tanaman merambat, kulit kayu, hingga buah jatuh saat musim kering atau dingin.'
            ),
            # 16. kemampuan_adaptasi
            (
                'Daun telinganya yang sangat lebar membuat pendengaran Rusa Sambar amat tajam untuk mendeteksi langkah predator di hutan gelap. '
                'Kemampuannya berenang menyeberangi sungai lebar serta fleksibilitas pola makannya membantu spesies ini bertahan di beragam tipe hutan dari dataran rendah hingga pegunungan.'
            ),
            # 17. reproduksi_siklus
            (
                'Saat musim kawin, pejantan bersifat teritorial dan mempertahankan wilayahnya untuk menarik beberapa betina. '
                'Masa kehamilan berlangsung sekitar 8 bulan dan induk umumnya melahirkan satu ekor anak. '
                'Berbeda dari banyak rusa lain, anak Rusa Sambar biasanya lahir tanpa bintik putih yang mencolok dan tetap dekat dengan induknya hingga menjelang usia 1–2 tahun.'
            ),
            # 18. predator_ancaman
            (
                'Rusa Sambar merupakan mangsa utama bagi predator puncak seperti Harimau Sumatera, macan tutul, ajag, dan buaya. '
                'Ancaman terbesar dari manusia adalah perburuan liar intensif untuk diambil daging dan ranggahnya serta kerusakan hutan, yang menyebabkan penurunan populasi lebih dari 50% di banyak wilayah Asia Tenggara dalam tiga generasi terakhir.'
            ),
            # 19. status_konservasi
            (
                'Pada tingkat spesies (Rusa unicolor), IUCN Red List (2015) menetapkan status Rentan atau Vulnerable (VU) dengan tren populasi menurun tajam di kawasan Asia Tenggara termasuk Sumatera dan Kalimantan. '
                'Di Indonesia, Rusa Sambar merupakan satwa yang dilindungi undang-undang.'
            ),
            # 20. peran_ekosistem
            (
                'Rusa Sambar memegang dua peran vital: mengatur pertumbuhan semak dan anakan pohon lewat aktivitas makannya, sekaligus menjadi sumber pakan utama yang menopang kelangsungan hidup predator langka seperti Harimau Sumatera.'
            ),
            # 21. fakta_unik
            (
                '• Rusa terbesar di Indonesia: Ukurannya jauh melampaui Rusa Bawean maupun Rusa Tutul, dengan bobot pejantan bisa mendekati 300 kg.\n'
                '• Perenang andal: Rusa Sambar tidak takut air dan kerap berenang dengan tubuh hampir seluruhnya terendam, hanya menyisakan kepala dan ranggah di permukaan.\n'
                '• Alarm alami hutan: Gonggongan peringatan Rusa Sambar begitu nyaring hingga sering dimanfaatkan peneliti untuk mendeteksi keberadaan harimau di sekitar hutan.\n'
                '• Pemakan puluhan spesies tanaman: Penelitian lapangan mencatat satu populasi Rusa Sambar dapat mengonsumsi lebih dari 50 hingga 90 jenis tumbuhan berbeda.'
            ),
            # 22. kesejahteraan_satwa
            (
                'Di kebun binatang, Rusa Sambar membutuhkan kandang luas dengan pepohonan rindang, kubangan lumpur atau kolam dangkal untuk berendam, pasokan rumput dan dedaunan ranting segar, serta ruang yang memadai bagi pejantan terutama saat ranggahnya sedang tumbuh atau mengeras.'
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

        cursor.execute("DELETE FROM riwayat_konservasi WHERE label_ai = ?", ('rusa_sambar',))

        riwayat_konservasi_list = [
            ('rusa_sambar', 1, '1996', 'Lower Risk / Least Concern', 'Risiko Rendah (tingkat spesies)'),
            ('rusa_sambar', 2, '2008', 'Vulnerable', 'Rentan (tingkat spesies)'),
            ('rusa_sambar', 3, '2015', 'Vulnerable', 'Rentan (tingkat spesies)'),
        ]

        cursor.executemany('''
            INSERT INTO riwayat_konservasi (
                label_ai, urutan, tahun, status_iucn, keterangan
            ) VALUES (?, ?, ?, ?, ?)
        ''', riwayat_konservasi_list)

        cursor.execute("DELETE FROM referensi_satwa WHERE label_ai = ?", ('rusa_sambar',))

        referensi_list = [
            (
                'rusa_sambar', 'Status Konservasi IUCN & Taksonomi',
                'Timmins, R., Kawanishi, K., Giman, B., Lynam, A., Chan, B., Steinmetz, R., Sagar Baral, H., & Samba Kumar, N.', 2015,
                'Rusa unicolor (errata version published in 2015)',
                'The IUCN Red List of Threatened Species',
                '2015', None, 'e.T41790A85628124',
                '10.2305/IUCN.UK.2015-2.RLTS.T41790A22156247.en',
                'https://doi.org/10.2305/IUCN.UK.2015-2.RLTS.T41790A22156247.en',
                'Lembaga Konservasi Resmi (IUCN Red List)',
                'status_konservasi, ringkasan_status, habitat_persebaran, predator_ancaman, riwayat_konservasi',
                '2026-11-20'
            ),
            (
                'rusa_sambar', 'Pola Makan & Ekologi Hutan Tropis',
                'Haleem, A., & Ilyas, O.', 2022,
                'Status, abundance, and food habit of Sambar deer (Rusa unicolor) in tropical deciduous forest of Central India',
                'Mammalia',
                '86', '5', '422-433',
                '10.1515/mammalia-2021-0109',
                'https://doi.org/10.1515/mammalia-2021-0109',
                'Jurnal Ilmiah Peer-Reviewed',
                'makanan_strategi, kemampuan_adaptasi, fakta_unik',
                '2026-11-20'
            ),
            (
                'rusa_sambar', 'Keragaman Tumbuhan Pakan',
                'Zhang, Q., Yang, B., Fu, Q., Wang, L., Gong, X., & Zhang, Y.', 2020,
                'The winter diet of sambar (Rusa unicolor) in the Qionglai Mountains',
                'Biodiversity Science',
                '28', '10', '1192-1201',
                '10.17520/biods.2020063',
                'https://doi.org/10.17520/biods.2020063',
                'Jurnal Ilmiah Peer-Reviewed',
                'makanan_strategi, fakta_unik',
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
        print("Data Rusa Sambar (rusa_sambar) dan 3 referensi ilmiah berhasil disimpan!")

    except sqlite3.Error as e:
        if conn:
            conn.rollback()
        print(f"Gagal menyimpan data Rusa Sambar: {e}")
        raise
    finally:
        if conn:
            conn.close()


if __name__ == '__main__':
    tambah_data_rusa_sambar()